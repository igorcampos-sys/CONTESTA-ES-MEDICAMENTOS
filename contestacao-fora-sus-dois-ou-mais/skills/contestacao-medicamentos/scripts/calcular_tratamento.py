#!/usr/bin/env python3
"""Aritmética auxiliar: não valida prescrição, preços, competência ou direito."""
import calendar
from datetime import date, timedelta
from decimal import Decimal, InvalidOperation, ROUND_CEILING, ROUND_HALF_UP
import json
from pathlib import Path
import sys

def positive(x, name):
    if isinstance(x, bool):
        raise ValueError(name + ': número inválido')
    try:
        n = Decimal(str(x))
    except InvalidOperation as exc:
        raise ValueError(name + ': número inválido') from exc
    if not n.is_finite() or n <= 0:
        raise ValueError(name + ': deve ser positivo e finito')
    return n

def integer(x, name, minimum=1):
    if type(x) is not int or x < minimum:
        raise ValueError(name + ': inteiro inválido')
    return x

def ceiling(x):
    return int(x.to_integral_value(rounding=ROUND_CEILING))

def calculate(d):
    required = ['caso', 'objeto', 'finalidade', 'fonte_receita', 'fonte_preco',
                'data_preco', 'coluna_preco', 'icms_percentual', 'unidade',
                'horizonte', 'esquema', 'embalagem', 'preco_embalagem']
    for k in required:
        if k not in d or d[k] is None or d[k] == '':
            raise ValueError('Campo obrigatório ausente: ' + k)
    date.fromisoformat(d['data_preco'])
    if d['coluna_preco'] != 'PMVG':
        raise ValueError('Este auxiliar aceita somente PMVG identificado')
    rate = Decimal(str(d['icms_percentual']))
    if not rate.is_finite() or not 0 <= rate <= 100:
        raise ValueError('ICMS inválido')
    h = d['horizonte']
    if h['tipo'] == '12_meses':
        start = date.fromisoformat(h['inicio'])
        lastday = calendar.monthrange(start.year + 1, start.month)[1]
        end = date(start.year + 1, start.month, min(start.day, lastday))
        days = (end - start).days
        horizon = {'inicio_inclusivo': start.isoformat(), 'fim_exclusivo': end.isoformat(), 'dias': days}
    elif h['tipo'] == '365_dias_convencao' and h.get('justificativa'):
        start = None
        days = 365
        horizon = {'dias': 365, 'convencao': h['justificativa']}
    else:
        raise ValueError('Definir 12 meses com início ou convenção explícita de 365 dias')
    s = d['esquema']
    dose = positive(s['unidades_por_administracao'], 'dose')
    if s['tipo'] == 'ciclo_diario':
        use = integer(s['dias_uso'], 'dias_uso')
        pause = integer(s['dias_pausa'], 'dias_pausa', 0)
        daily = integer(s['administracoes_dia'], 'administracoes_dia')
        phase = integer(s['fase_inicial_dias'], 'fase_inicial_dias', 0)
        if phase >= use + pause:
            raise ValueError('fase fora do ciclo')
        offsets = [i for i in range(days) if (i + phase) % (use + pause) < use]
        events = [(i, daily) for i in offsets]
    elif s['tipo'] == 'intervalo_dias':
        interval = integer(s['intervalo'], 'intervalo')
        first = integer(s['primeira_dose_dia'], 'primeira_dose_dia', 0)
        if first >= days:
            raise ValueError('primeira administração fora do horizonte')
        events = [(i, 1) for i in range(first, days, interval)]
    else:
        raise ValueError('Esquema não suportado: usar memória específica')
    administrations = sum(n for _, n in events)
    consumption = dose * administrations
    b = d['embalagem']
    units = positive(b['unidades_por_embalagem'], 'conteúdo embalagem')
    if b['modo'] == 'agrupavel':
        if not b.get('justificativa_reaproveitamento'):
            raise ValueError('Justificar aproveitamento das unidades ao longo do horizonte')
        packs = ceiling(consumption / units)
        detail = 'teto(consumo total / unidades por embalagem)'
    elif b['modo'] == 'recipiente_uso_unico':
        per_container = positive(b['unidades_por_recipiente'], 'conteúdo recipiente')
        containers_pack = integer(b['recipientes_por_embalagem'], 'recipientes_por_embalagem')
        if per_container * containers_pack != units:
            raise ValueError('Conteúdo da embalagem não corresponde aos recipientes')
        containers_dose = ceiling(dose / per_container)
        containers = containers_dose * administrations
        packs = ceiling(Decimal(containers) / containers_pack)
        detail = {'recipientes_por_administracao': containers_dose, 'recipientes_total': containers,
                  'descarte_total_unidades': str(per_container * containers - consumption)}
    else:
        raise ValueError('Modo de embalagem não suportado')
    price = positive(d['preco_embalagem'], 'preço')
    raw_cost = price * packs
    cost = raw_cost.quantize(Decimal('.01'), rounding=ROUND_HALF_UP)
    result = {'caso': d['caso'], 'objeto': d['objeto'], 'finalidade': d['finalidade'],
              'horizonte': horizon, 'unidade': d['unidade'], 'administracoes': administrations,
              'consumo_unidades': str(consumption), 'embalagens': packs, 'arredondamento': detail,
              'preco_embalagem': str(price), 'custo_sem_arredondamento': str(raw_cost),
              'custo_centavos': str(cost), 'icms_percentual': str(rate),
              'fontes': {k: d[k] for k in ['fonte_receita', 'fonte_preco', 'data_preco', 'coluna_preco']},
              'cronograma': [{'dia_offset': i, 'data': (start + timedelta(days=i)).isoformat() if start else None,
                             'administracoes': n, 'unidades': str(dose*n)} for i,n in events],
              'aviso': 'Resultado aritmético; classificação e competência dependem de análise própria.'}
    if d['finalidade'] == 'competencia_1234':
        if rate != 0:
            raise ValueError('Competência 1234 exige entrada PMVG ICMS zero')
        if not d.get('fonte_salario') or not d.get('marco_salario'):
            raise ValueError('Fonte e marco salarial obrigatórios')
        salary = positive(d['salario_minimo'], 'salário mínimo')
        threshold = salary * 210
        result.update(limite_210=str(threshold), atinge_210=raw_cost >= threshold,
                      margem_210=str(raw_cost-threshold), fonte_salario=d['fonte_salario'], marco_salario=d['marco_salario'])
    elif d['finalidade'] not in ['valor_causa', 'execucao', 'consumo']:
        raise ValueError('Finalidade não suportada; Juizado usa base processual própria')
    return result

if __name__ == '__main__':
    try:
        if len(sys.argv) != 2:
            raise ValueError('Uso: python scripts/calcular_tratamento.py entrada.json')
        data = json.loads(Path(sys.argv[1]).read_text(encoding='utf-8'))
        print(json.dumps(calculate(data), ensure_ascii=False, indent=2))
    except (ValueError, KeyError, TypeError, OSError) as exc:
        print('CÁLCULO PENDENTE: ' + str(exc), file=sys.stderr)
        sys.exit(2)

