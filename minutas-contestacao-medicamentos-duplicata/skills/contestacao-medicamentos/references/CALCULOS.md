# Memória de cálculo para medicamentos oncológicos

## Ordem das fontes de valor

1. Valor informado na nota individual do NATJus dos autos, transcrito com ID e página e com a apresentação e a data-base que ela indicar.
2. Somente se a nota não trouxer o valor, painel BI da CMED (PMVG, ICMS 17%, como no modelo).

Diferença relevante entre o valor do NATJus e a apresentação prescrita é pendência a registrar. Não há cálculo de 210 salários mínimos para competência neste plugin. Separe consumo, valor da causa, Juizado e custo de execução.

## Consulta de preços no BI da CMED

Quando a nota do NATJus não trouxer o valor, consulte diretamente o [Painel BI da CMED](https://app.powerbi.com/view?r=eyJrIjoiYjZkZjEyM2YtNzNjYS00ZmQyLTliYTEtNDE2MDc4ZmE1NDEyIiwidCI6ImI2N2FmMjNmLWMzZjMtNGQzNS04MGM3LWI3MDg1ZjVlZGQ4MSJ9&pageName=ReportSection20c576fb69cd2edaea29), na página **Consulta de Preço Máximo ao Governo (PMVG)**. Filtre pelo princípio ativo, produto ou registro e confirme concentração, forma farmacêutica, embalagem e ICMS 17%. Registre data da consulta, data-base, vigência, apresentação, registro, preço e filtros. Insira o recorte legível do resultado no campo previsto. Se a linha não puder ser confirmada, indique a pendência.

## Memória de consumo e custo

1. Transcreva a prescrição, vinculada ao documento e à página. Registre dose, via, concentração, apresentações, volume, unidade comercial, início, periodicidade, fase de ataque/manutenção, ciclos, pausas, combinações e duração comprovada. Para dose por peso ou superfície corporal, registre a medida documentada e a fórmula autorizada. Sem dado material, indique pendência ou cenários com pressupostos identificados.
2. Enumere administrações reais dentro do horizonte adotado. Para doze meses, registre início inclusivo e fim exclusivo, com dias corridos efetivos. Use cronograma mensal quando a prescrição for mensal. Explicite a convenção de 365 dias quando necessária. Não arredonde ciclos de forma a incluir doses fora do horizonte.
3. Converta a dose em unidade farmacêutica. Para recipientes de uso único, arredonde para recipientes inteiros por administração antes de converter para embalagem comercial. Só agrupe sobras se houver fundamento para aproveitamento e estabilidade, considerado o modo de fornecimento. Identifique perdas e aplicações por apresentação.
4. Multiplique embalagens adquiríveis pelo preço comprovado da mesma apresentação. Registre fonte, data-base, linha, coluna, alíquota, fórmula e arredondamento. Para apresentações alternativas, compare o custo de esquemas tecnicamente compatíveis conforme a regra aplicável. Use decimais para dinheiro e arredonde centavos ao final.
5. Identifique parcelas abrangidas, respectivo marco legal, salário mínimo, limite e comparador. Mostre resultado bruto, total e diferença para o limite. Revise o cálculo contra a receita, a embalagem e a fonte de preço antes de inserir a memória na minuta.

O [auxiliar aritmético](../scripts/calcular_tratamento.py) recebe JSON e atende calendários de uso/pausa e intervalos fixos com dose já convertida e preço PMVG identificado. Use memória específica para dose variável, ataque/manutenção, cálculo por superfície corporal, combinações, calendários mensais, apresentações múltiplas ou outras hipóteses fora do script. O resultado do auxiliar não determina o enquadramento jurídico.
