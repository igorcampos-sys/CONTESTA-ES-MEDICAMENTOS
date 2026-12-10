from copy import deepcopy
from calcular_tratamento import calculate

def base():
 return {'caso':'TESTE_FICTICIO','objeto':'O01','finalidade':'consumo','fonte_receita':'receita sintética de teste',
 'fonte_preco':'preço fictício sem valor probatório','data_preco':'2026-10-14','coluna_preco':'PMVG','icms_percentual':0,
 'unidade':'unidades fictícias','horizonte':{'tipo':'365_dias_convencao','justificativa':'cenário sintético'},
 'esquema':{'tipo':'ciclo_diario','unidades_por_administracao':'1','dias_uso':21,'dias_pausa':7,'administracoes_dia':1,'fase_inicial_dias':0},
 'embalagem':{'modo':'agrupavel','unidades_por_embalagem':'30','justificativa_reaproveitamento':'unidades independentes no teste'},'preco_embalagem':'10'}

def run():
 tests=[]
 d=base(); r=calculate(d); assert r['consumo_unidades']=='274' and r['embalagens']==10; tests.append('21 uso + 7 pausa: 274 unidades/365 dias')
 d=base(); d['horizonte']={'tipo':'12_meses','inicio':'2023-03-01'}; d['esquema']['dias_pausa']=0; r=calculate(d); assert r['administracoes']==366; tests.append('12 meses atravessando fevereiro bissexto: 366 dias')
 d=base(); d['esquema']={'tipo':'intervalo_dias','unidades_por_administracao':'1','intervalo':21,'primeira_dose_dia':0}; r=calculate(d); assert r['administracoes']==18 and r['cronograma'][-1]['dia_offset']==357; tests.append('a cada 21 dias: 18 doses, nenhuma posterior ao horizonte')
 d=base(); d['esquema']={'tipo':'intervalo_dias','unidades_por_administracao':'130','intervalo':21,'primeira_dose_dia':0}; d['embalagem']={'modo':'recipiente_uso_unico','unidades_por_embalagem':'100','unidades_por_recipiente':'100','recipientes_por_embalagem':1}; r=calculate(d); assert r['embalagens']==36; tests.append('uso único: arredondamento por administração, 36 frascos')
 d=base(); d['finalidade']='competencia_1234'; d['salario_minimo']='1'; d['fonte_salario']='salário fictício'; d['marco_salario']='teste'; d['preco_embalagem']='21'; r=calculate(d); assert r['atinge_210'] is True and r['margem_210']=='0'; tests.append('igualdade a 210: inclui limite')
 d['icms_percentual']=17
 try: calculate(d)
 except ValueError: tests.append('rejeita ICMS 17 no cálculo de competência')
 else: raise AssertionError('aceitou ICMS incorreto')
 d=base(); del d['fonte_receita']
 try: calculate(d)
 except ValueError: tests.append('rejeita ausência de referência da receita')
 else: raise AssertionError('aceitou fonte ausente')
 d=base(); d['esquema']['unidades_por_administracao']='-1'
 try: calculate(d)
 except ValueError: tests.append('rejeita dose negativa')
 else: raise AssertionError('aceitou dose negativa')
 return tests

if __name__=='__main__':
 import json
 print(json.dumps({'resultado':'PASSOU','testes':run(),'limite':'Aritmética sintética, não validação clínica/jurídica'},ensure_ascii=False,indent=2))
