---
name: analisar-natjus-medicamentos
description: Analisar integralmente a nota técnica individual e selecionar fundamentos e trechos fiéis úteis à defesa do Estado.
---

> **Regra permanente de 09/12/2026 — NATJus e documentos dos autos: transcrever.** Aprovada pelo usuário; prevalece sobre qualquer orientação anterior em conflito. Trechos do NATJus (e do laudo e demais documentos dos autos) entram na peça **transcritos, em texto preto e sem grifo** (sem amarelo ou outra cor de destaque), **nunca como recorte, print ou imagem**. Onde estas instruções disserem recorte, captura, print, imagem ou grifo de documento dos autos, leia: transcrição em texto preto, sem grifo. Identificar o documento, ID e página; transcrever pergunta, resposta e continuação, mantendo as ressalvas que alterem o sentido; marcar supressões com [...]. A lista síntese "Percebe-se, pois, que o NatJus reforça…" deve corresponder às respostas transcritas. Não alcança as imagens que já integram o modelo e os tópicos institucionais, o bloco reservado ao humano nem o destaque do checklist interno.

Consulte o [guia de uso no Claude](../contestacao-medicamentos/references/USO_NO_CLAUDE.md) para verificar o acesso às fontes e ferramentas necessárias.

## Checklist do Minutador — atualização de 19/10/2026
Aplicar o [roteiro obrigatório](../contestacao-medicamentos/references/CHECKLIST_MINUTADOR.md) e os itens da fonte correspondentes a esta etapa. Registrar CONFERIDO, NÃO APLICÁVEL ou PENDENTE com evidência no dossiê. O roteiro concilia os novos acessos e o destino expresso com os controles institucionais existentes.


## Regras compartilhadas obrigatórias
Ler [correções aprovadas](../contestacao-medicamentos/references/CORRECOES_APROVADAS.md), [fontes autorizadas](../contestacao-medicamentos/references/FONTES_DE_TRABALHO.md) e [regras gerais](../contestacao-medicamentos/references/REGRAS_GERAIS.md). As correções aprovadas prevalecem sobre orientações antigas conflitantes.
Os recursos compartilhados ficam na habilidade irmã contestacao-medicamentos, dentro deste mesmo plugin. Resolver as referências a PADRAO_DE_MONTAGEM e demais arquivos nessa pasta. Não exigir outra skill pessoal instalada.
Executar somente esta etapa e dependências necessárias; reutilizar fontes e autorizações válidas. Não iniciar subagentes automaticamente, não inventar fatos e não protocolar. Atualizar apenas o dossiê do caso, nunca os recursos do plugin.

# NATJus
Entrada: notas efetivamente juntadas e mapa dos objetos. Saída: seção 6 do dossiê e mapa de trechos candidatos à transcrição; este módulo não insere texto na minuta.

1. Confirmar vínculo com processo/beneficiário, número, data, ID, autoria, páginas e objeto. Nota de outro caso é fonte externa, nunca nota individual atual. Havendo notas sucessivas, comparar mudanças e escopo; não apagar a anterior nem presumir superação integral.
2. Ler integralmente a nota e seus anexos pertinentes. Registrar por medicamento/indicação: diagnóstico e meios confirmatórios, apresentação/posologia, registro, indicação aprovada, previsão no PCDT, inclusão no SUS, oncologia, alternativas SUS e suplementares, requerimento/negativa, laudo/histórico terapêutico, evidências, CONITEC, urgência e conclusão.
3. Para cada achado separar: transcrição breve fiel/ID/página; interpretação técnica; utilidade defensiva; ressalva ou prova adversa; documento complementar necessário, se houver lacuna essencial. Registrar a conclusão geral favorável, desfavorável ou inconclusiva **e** seus fundamentos; não presumir que sempre existe achado favorável ao Estado.
4. Encaminhar “PCDT: não” para confronto com protocolo atual; não classificar automaticamente pelo checkbox. “Não avaliada” não é “não recomendada”, não prova ineficácia e não representa por si só ausência de requisito jurídico.
5. Alternativa listada não prova aptidão individual, equivalência, fracasso ou contraindicação. Diferenciar ausência de prova de evidência de ausência de eficácia. Informação favorável ao autor que limite o argumento selecionado deve acompanhar a análise e, quando necessária ao sentido, o trecho utilizado.
6. Selecionar trechos úteis à defesa entre os cinco campos tradicionais: PCDT, inserção SUS, CONITEC, alternativas e evidência científica. Ampliar para outros achados efetivos relevantes, sem forçar tese. Se nenhum sustentar a defesa, declarar isso e não usar título que afirme confirmação de requisitos não preenchidos.
7. Selecionar e conferir com a nota original as transcrições da pergunta, da resposta, da continuação e das ressalvas pertinentes, com ID e página. Registrar no dossiê os trechos necessários ilegíveis ou inacessíveis.
8. Preservar os recortes já incorporados aos modelos e tópicos institucionais. Identificar a nota individual efetiva como fonte das transcrições do processo.
9. Se nota ausente: registrar busca, avaliar diligência para nota individual; conforme manual P0247 e P0702, localizar notas externas e revisões pertinentes já disponibilizadas nos anexos ou no acervo institucional. Identificar nota externa, população, indicação, data, comparabilidade e limites; eventual proposta de prova emprestada depende de contraditório e aprovação. Ela não substitui informação clínica individual nem autoriza afirmar que foi juntada.

Usar o NAT do processo e confrontá-lo com as listas e documentos disponíveis no acervo autorizado. Fazer as conferências técnicas necessárias nos sites oficiais indicados na skill, conforme [Fontes de trabalho](../contestacao-medicamentos/references/FONTES_DE_TRABALHO.md). Evitar repetir verificação documental suficiente. Havendo lacuna essencial, indicar o documento faltante.

## Síntese e transcrições da nota individual
Aplicar a distinção obrigatória do PADRAO_DE_MONTAGEM: estudos objetivos fixos são preservados; a síntese da nota individual deve refletir exclusivamente a nota dos autos. Ler todas as páginas e selecionar todos os fundamentos defensivos distintos, mantendo contexto e ressalvas. Não confundir ausência de anexos com ausência de evidência, nem ausência de documentos de falha com ausência de tratamento relatado. A conclusão não favorável não torna verdadeiras todas as alternativas de uma lista-modelo. Conferir cores dos marcadores e captions ID/página.


## Orientações consolidadas do usuário
Aplicar as [orientações de 19/10/2026](../contestacao-medicamentos/references/ORIENTACOES_CONSOLIDADAS.md), especialmente nome original da petição no SPA, distinção idade/prioridade/Juizado, isolamento por processo, preservação reservada ao humano e verificação visual e de persistência. Não transportar fatos de casos anteriores.

## Configuração da minuta — consolidação de 06/11/2026
Ler e aplicar a [configuração consolidada da minuta](../contestacao-medicamentos/references/CONFIGURACAO_MINUTA_CONSOLIDADA.md) nesta etapa. Preservar tópico objetivo e estilos efetivos da fonte; transcrever os trechos pertinentes do laudo, do NATJus e dos demais documentos dos autos nos pontos indicados, com ID, página e contexto, preservando os recortes institucionais; conferir a renderização e salvar na mesma minuta vinculada ao SPA. Registrar limitações de leitura no dossiê e confirmar a conferência efetivamente realizada. Dados do caso permanecem no dossiê.

