> Fontes: aplicar [FONTES_DE_TRABALHO.md](FONTES_DE_TRABALHO.md). Conferir os documentos disponíveis, sem pesquisa externa automática em sites.

Aplicar SKILL.md e references/REGRAS_GERAIS.md. Resolver caminhos de recursos em relação à raiz desta habilidade. Atualizar o Dossiê Mestre do caso, nunca os recursos da habilidade.

# Cálculos
Entrada: prescrição conferida, apresentações/preços, finalidade, marco temporal e fontes. Saída: seção 9 do dossiê, memória e arquivo de entradas/resultado; sem escolher tese só pelo número. Ler `references/CALCULOS.md`.

1. Separar cálculo A — competência federal/Tema 1234; B — valor da causa; C — valor processual para Juizado; eventual D — execução. Mesmo com consumo comum, preço/base jurídica/parcelas podem mudar. Não chamar automaticamente B de “cálculo Tema 1033”.
2. Transcrever posologia documental e identificar variáveis faltantes. Conferir dose × concentração × forma × via × conteúdo útil. Peso, superfície corporal, titulação, dose de ataque, duração, intervalo e fator de gotas exigem fonte. Não inferir permanência de dose inicial.
3. Definir horizonte de 12 meses corridos e ponto inicial. Usar calendário quando houver data; se projetar 365 dias, declarar convenção e incerteza de início. Incluir pausas no ciclo e apenas administrações dentro do horizonte. Prescrição mensal fixa: 12 fornecimentos documentados; tratamento finito: custo do período prescrito e projeção anual, se juridicamente necessária, em colunas separadas, sem inventar repetição.
4. Apurar unidades farmacêuticas e embalagens: comprimidos utilizáveis ao longo do horizonte podem ser agrupados; frascos de uso único exigem arredondamento por administração e consideração de perdas; multidose requer estabilidade e reaproveitamento comprovados. Não compartilhar sobras entre pacientes. Diferenciar embalagem vendida e unidade de dose.
5. Registrar candidatos CMED compatíveis; menor preço pertinente ao princípio ativo, apresentação e regime aplicável, sem escolher caixa menor por preço bruto ou apresentação não substituível. Guardar linha, edição/data, PMVG e ICMS; distinguir PF/PMC. Conferir isenção vigente quando pertinente.
6. A: PMVG alíquota zero, verificar regime e soma dos medicamentos não incorporados elegíveis; comparar **custo >= 210 × salário mínimo de referência**. Igualdade integra o limite. Não dispensar exame pelo valor declarado na inicial ou corte arbitrário de R$ 50 mil. Modulação, incorporação e registro são análises jurídicas próprias.
7. B: manual P0344–P0347 adota PMVG 17% para impugnação, com exceção de aproveitamento do cálculo a zero no contexto de competência federal descrito. Verificar regra vigente e aplicabilidade tributária, declarar a exceção quando usada. Não converter automaticamente ICMS ou copiar coluna do cálculo A. Se não houver redução, registrar resultado sem inserir tópico de redução indevido.
8. C: comparar valor processual pertinente (todos os pedidos cumulados, vencidas e vincendas quando aplicáveis) com **até 60 × salário mínimo**. Não reutilizar a soma restrita do Tema 1234. Cabimento final pertence a preliminares, não ao cálculo.
9. Ausência de preço CMED: não inventar zero nem declarar incompetência matemática. Examinar mecanismo jurídico de informação/consulta à CMED e orçamento previsto na tese vigente; registrar base alternativa, limitações e aprovação. Preço enviado sem data pode servir apenas como cálculo condicionado explicitamente rotulado.
10. Mostrar fórmulas, unidades, valores sem arredondamento oculto, arredondamentos de embalagens, resultado monetário e margem. Recalcular com método independente antes de uso. Para cronogramas simples usar `scripts/calcular_tratamento.py`; casos fora de seu escopo exigem memória específica conferível. Ferramenta calcula, não valida clinicamente nem juridicamente as entradas.

Sem dado essencial: PENDENTE; oferecer cenários somente se documentalmente fundamentados e claramente condicionais, nunca um valor final artificialmente preciso.

