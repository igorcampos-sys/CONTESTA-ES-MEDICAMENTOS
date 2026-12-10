---
name: calcular-custo-medicamentos
description: Calcular consumo e custo anual de medicamentos com receita e CMED, separando competência, valor da causa e Juizado.
---

Consulte o [guia de uso no Claude](../contestacao-medicamentos/references/USO_NO_CLAUDE.md) para verificar o acesso às fontes e ferramentas necessárias.


## Prioridade expressa da usuária — automação e modelo original (09/11/2026)

Executar um processo indicado por vez. Preservar a formatação do modelo e dos tópicos originais: fonte, tamanho, espaçamento, recuos, alinhamentos e estilos. Não aplicar padronização numérica própria, mesmo se uma referência antiga indicar medidas gerais. Adaptar campos mantendo os runs e estilos nativos; tópicos prontos conservam os estilos da origem. Não inserir notas editoriais, justificativas ou pendências no corpo; informá-las no chat e no dossiê. Essas orientações expressas prevalecem sobre instruções antigas conflitantes. Financeiro continua reservado ao humano; não assinar, protocolar ou tramitar.

## Conexão PJe — orientação da usuária em 09/11/2026
Sempre que a elaboração, triagem, análise, revisão ou auditoria de uma contestação exigir acesso a um processo judicial ou aos seus autos, usar o MCP PJe CDSP (pje-cdsp) como fonte processual, inclusive para localizar documentos e ler páginas em imagem. Esta é uma regra das habilidades do plugin de contestações; não exige nem autoriza alterar o servidor MCP PJe. Antes de solicitar documentos ou IDs à usuária, usar as ferramentas pertinentes de consulta, listagem e leitura desse MCP, reaproveitando os resultados já obtidos. Persistindo uma falha, registrar a limitação concreta e continuar as tarefas independentes, sem presumir ausência de prova.

Para qualquer consulta ou leitura do PJe, utilizar exclusivamente o MCP configurado como pje-cdsp, no endpoint https://pje-mcp-worker-tjmt.joaooliveira.workers.dev/mcp/individual .
Esta regra prevalece sobre referências históricas a outros conectores PJe/MNI. Se as ferramentas desse servidor não estiverem disponíveis ou o acesso falhar, registrar a pendência; não recorrer automaticamente a outro MCP, navegador ou autos do SPA como substituto de consulta ao PJe.
A conexão triagem permanece destinada ao SPA; Google Drive permanece destinado ao acervo. Não ampliar autorizações de edição, assinatura, protocolo ou envio.
## Checklist do Minutador — atualização de 19/10/2026
Aplicar o [roteiro obrigatório](../contestacao-medicamentos/references/CHECKLIST_MINUTADOR.md) e os itens da fonte correspondentes a esta etapa. Registrar CONFERIDO, NÃO APLICÁVEL ou PENDENTE com evidência no dossiê. O roteiro concilia os novos acessos e o destino expresso com os controles institucionais existentes.


## Regras compartilhadas obrigatórias
Ler [correções aprovadas](../contestacao-medicamentos/references/CORRECOES_APROVADAS.md), [fontes autorizadas](../contestacao-medicamentos/references/FONTES_DE_TRABALHO.md) e [regras gerais](../contestacao-medicamentos/references/REGRAS_GERAIS.md). As correções aprovadas prevalecem sobre orientações antigas conflitantes.
Os recursos compartilhados ficam na habilidade irmã contestacao-medicamentos, dentro deste mesmo plugin. Resolver as referências a PADRAO_DE_MONTAGEM e demais arquivos nessa pasta. Não exigir outra skill pessoal instalada.
Executar somente esta etapa e dependências necessárias; reutilizar fontes e autorizações válidas. Não iniciar subagentes automaticamente, não inventar fatos e não protocolar. Atualizar apenas o dossiê do caso, nunca os recursos do plugin.

> **Regra permanente de 10/12/2026 — PMVG 17% (cálculo B): consultar primeiro o NAT do processo.** Aprovada pelo usuário; prevalece sobre orientação anterior em conflito. Para o preço PMVG com ICMS 17% usado na impugnação do valor da causa, **antes de acessar o site/tabela da CMED**, ler a nota técnica do NATJus do processo (pelo MCP PJe). Em geral ela traz um quesito como "Qual é o Preço Médio de Venda ao Governo (PMVG) do medicamento?", com resposta que indica medicamento, apresentação, preço e a base "Tabela CMED (ICMS 17%)".
>
> Exemplo apenas demonstrativo do formato (não usar como dado de nenhum caso): *"IX – Qual é o Preço Médio de Venda ao Governo (PMVG) do medicamento? Resposta: O preço do medicamento Aripejo (Aripiprazol 20mg/ml) frasco 15 ml - R$ 742,23. Conforme Tabela Câmara de Regulação do Mercado de Medicamentos / CMED. (ICMS 17%)."*
>
> - **Usar o preço do NAT** quando: o medicamento e a apresentação coincidirem com os prescritos (princípio ativo, concentração, forma e conteúdo da embalagem) e a resposta indicar PMVG com ICMS 17%. Registrar no dossiê o ID e a página do NAT, transcrever a resposta e anotar que a fonte do preço é o NAT. O preço do NAT é o preço por embalagem: o consumo anual e o número de embalagens continuam sendo calculados pela prescrição (passos 2 a 4).
> - **Consultar a CMED** (passo 5) somente quando: não houver NAT nos autos; o NAT não trouxer o preço; não indicar ICMS 17% ou indicar outra alíquota/PF/PMC; a apresentação ou o medicamento divergirem da prescrição; ou houver mais de um medicamento e o NAT não trouxer o preço de todos (consultar só os que faltarem). Registrar o motivo da consulta.
> - Esta regra trata apenas do PMVG 17% do cálculo B. O cálculo A (PMVG alíquota zero) segue o passo 6.

# Cálculos
Entrada: prescrição conferida, apresentações/preços, finalidade, marco temporal e fontes. Saída: seção 9 do dossiê, memória e arquivo de entradas/resultado; sem escolher tese só pelo número. Ler `../contestacao-medicamentos/references/CALCULOS.md`.

1. Separar cálculo A — competência federal/Tema 1234; B — valor da causa; C — valor processual para Juizado; eventual D — execução. Mesmo com consumo comum, preço/base jurídica/parcelas podem mudar. Não chamar automaticamente B de “cálculo Tema 1033”.
2. Transcrever posologia documental e identificar variáveis faltantes. Conferir dose × concentração × forma × via × conteúdo útil. Peso, superfície corporal, titulação, dose de ataque, duração, intervalo e fator de gotas exigem fonte. Não inferir permanência de dose inicial.
3. Definir horizonte de 12 meses corridos e ponto inicial. Usar calendário quando houver data; se projetar 365 dias, declarar convenção e incerteza de início. Incluir pausas no ciclo e apenas administrações dentro do horizonte. Prescrição mensal fixa: 12 fornecimentos documentados; tratamento finito: custo do período prescrito e projeção anual, se juridicamente necessária, em colunas separadas, sem inventar repetição.
4. Apurar unidades farmacêuticas e embalagens: comprimidos utilizáveis ao longo do horizonte podem ser agrupados; frascos de uso único exigem arredondamento por administração e consideração de perdas; multidose requer estabilidade e reaproveitamento comprovados. Não compartilhar sobras entre pacientes. Diferenciar embalagem vendida e unidade de dose.
5. Registrar candidatos CMED compatíveis; menor preço pertinente ao princípio ativo, apresentação e regime aplicável, sem escolher caixa menor por preço bruto ou apresentação não substituível. Guardar linha, edição/data, PMVG e ICMS; distinguir PF/PMC. Conferir isenção vigente quando pertinente.
6. A: PMVG alíquota zero, verificar regime e soma dos medicamentos não incorporados elegíveis; comparar **custo >= 210 × salário mínimo de referência**. Igualdade integra o limite. Não dispensar exame pelo valor declarado na inicial ou corte arbitrário de R$ 50 mil. Modulação, incorporação e registro são análises jurídicas próprias.
7. B: obter o PMVG 17% primeiro no NAT do processo, conforme a regra de 10/12/2026 acima; só depois, se for o caso, na CMED. O manual P0344–P0347 adota PMVG 17% para impugnação, com exceção de aproveitamento do cálculo a zero no contexto de competência federal descrito. Verificar regra vigente e aplicabilidade tributária, declarar a exceção quando usada. Não converter automaticamente ICMS ou copiar coluna do cálculo A. Se não houver redução, registrar resultado sem inserir tópico de redução indevido.
8. C: comparar valor processual pertinente (todos os pedidos cumulados, vencidas e vincendas quando aplicáveis) com **até 60 × salário mínimo**. Não reutilizar a soma restrita do Tema 1234. Cabimento final pertence a preliminares, não ao cálculo.
9. Ausência de preço CMED: não inventar zero nem declarar incompetência matemática. Examinar mecanismo jurídico de informação/consulta à CMED e orçamento previsto na tese vigente; registrar base alternativa, limitações e aprovação. Preço enviado sem data pode servir apenas como cálculo condicionado explicitamente rotulado.
10. Mostrar fórmulas, unidades, valores sem arredondamento oculto, arredondamentos de embalagens, resultado monetário e margem. Recalcular com método independente antes de uso. Para cronogramas simples usar `../contestacao-medicamentos/scripts/calcular_tratamento.py`; casos fora de seu escopo exigem memória específica conferível. Ferramenta calcula, não valida clinicamente nem juridicamente as entradas.

Sem dado essencial: PENDENTE; oferecer cenários somente se documentalmente fundamentados e claramente condicionais, nunca um valor final artificialmente preciso.


## Orientações consolidadas do usuário
Aplicar as [orientações de 19/10/2026](../contestacao-medicamentos/references/ORIENTACOES_CONSOLIDADAS.md), especialmente nome original da petição no SPA, distinção idade/prioridade/Juizado, isolamento por processo, preservação reservada ao humano e verificação visual e de persistência. Não transportar fatos de casos anteriores.

