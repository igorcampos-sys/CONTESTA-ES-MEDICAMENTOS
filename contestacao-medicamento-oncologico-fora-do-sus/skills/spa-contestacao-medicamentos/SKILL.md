---
name: spa-contestacao-medicamentos
description: Localiza na caixa do SPA PGE-MT processos designados com manifestação sugerida Contestação, consulta seus autos pelo MCP PJe CDSP e trabalha no modelo institucional de medicamentos no SPA conforme o fluxo ensinado pelo usuário.
---

> **Regra permanente de 09/12/2026 — NATJus e documentos dos autos: transcrever.** Aprovada pelo usuário; prevalece sobre qualquer orientação anterior em conflito. Trechos do NATJus (e do laudo e demais documentos dos autos) entram na peça **transcritos, em texto preto e sem grifo** (sem amarelo ou outra cor de destaque), **nunca como recorte, print ou imagem**. Onde estas instruções disserem recorte, captura, print, imagem ou grifo de documento dos autos, leia: transcrição em texto preto, sem grifo. Identificar o documento, ID e página; transcrever pergunta, resposta e continuação, mantendo as ressalvas que alterem o sentido; marcar supressões com [...]. A lista síntese "Percebe-se, pois, que o NatJus reforça…" deve corresponder às respostas transcritas. Não alcança as imagens que já integram o modelo e os tópicos institucionais, o bloco reservado ao humano nem o destaque do checklist interno.

# Contestação de medicamentos no SPA PGE-MT

Fluxo ensinado pelo usuário em 21/10/2026 para `https://pge.mt.spa.coreplan.com.br`. Complementa o plugin **Contestação - Medicamento Fora do SUS**, sem substituir suas habilidades e referências institucionais.

## Localizar os processos

1. Seguir **Todos os fluxos → Processo Judicial - CDSP → Fases → Designados**. A interface observada apresentava **Fases padrão** na seção Fases; conferir o estado atual antes de clicar.
2. Trabalhar somente com cartões cujo campo **Manifestação Sugerida** seja **Contestação**. O rótulo pode aparecer com o erro de grafia **Manisfestação Sugerida**.
3. Esse é um critério de elegibilidade: **não marcar as caixas de seleção**, nem iniciar ações em massa para identificar os casos.
4. Copiar o CNJ do campo **Número do Processo**. Não confundir com o ID do expediente ou o ID interno do SPA.
5. Respeitar o processo indicado pelo usuário. A demonstração com um exemplo não autoriza executar automaticamente toda a caixa.

## Consultar e analisar

- Consultar os autos pelo CNJ no **MCP PJe CDSP**. Confirmar instância, processo e expediente; para TJMT de primeiro grau usar `pje1`.
- Aplicar `minutas-contestacao-medicamentos-copia:triar-medicamentos`, `minutas-contestacao-medicamentos-copia:analisar-documentos-medicamentos` e `minutas-contestacao-medicamentos-copia:analisar-natjus-medicamentos` do plugin **Contestação - Medicamento Fora do SUS**. Para o fluxo completo, usar `contestacao-medicamentos` e as demais habilidades necessárias.
- Ler inicial, decisões, comunicação processual, prescrições, laudos e NATJus, mantendo IDs e páginas. Distinguir leitura direta, relato da decisão, alegação de parte e documento não acessível. Contestação municipal não substitui a defesa do Estado.
- Retorno com apenas marcadores de páginas não comprova leitura de documento. Tentar alternativa de leitura quando disponível e registrar limitações reais.
- Ler integralmente o NATJus. Conferir coerência entre paciente, diagnóstico, produto, concentração, alternativas, evidências e respostas aos quesitos. Não esconder contradições nem tratar “não avaliado pela CONITEC” como “rejeitado pela CONITEC”.
- Se o usuário pedir relatório ou parada antes do modelo, entregar a análise e parar na etapa solicitada.

## Abrir o editor e localizar o modelo

1. No cartão correto, abrir **Próximo passo**, que também pode aparecer como **Carregar próximo passo** ou **Abrir próximos passos**, com ícone de seta.
2. Escolher **Elaborar petição - TJ 1º Grau**, conferindo CNJ e expediente no painel. Não usar a ação em massa de nome semelhante.
3. Selecionar **Contestação** em **Tipo de petição**.
4. Abrir **Modelos de documentos → Favoritos → Medicamento → Contestação**. O usuário diz “medicamentos”, mas a pasta observada está no singular: **Medicamento**.
5. Escolher o modelo compatível com o objeto e o enquadramento analisados. Para canabidiol, foi identificado **CNT - Canabidiol - CDSP MED**. Esse modelo não se aplica automaticamente a outras demandas de medicamentos.
6. Aplicar quando autorizado e confirmar que o nome aparece em **Nome da petição** e que o editor terminou de carregar. O clique isolado não comprova aplicação.

## Correções para peças sem tópico objetivo pronto

Antes de analisar preliminares ou montar/revisar uma peça sem tópico objetivo específico, ler [as seis correções aprovadas pelo usuário](references/sem-topico-objetivo.md). Elas prevalecem sobre orientações anteriores conflitantes desta habilidade e do plugin: sem esclarecimento inicial; conferir a idade do beneficiário mesmo com MP substituto; consultar a RENAME 2024.pdf e inserir recortes se o medicamento constar; se não constar, preservar o trecho original para preenchimento humano; alterar apenas o cabeçalho do bloco institucional reservado; NAT com recortes e síntese, sem preâmbulo; corpo TNR 14, entrelinhas 1,15, primeira linha 1,25 cm e citações TNR 12, recuo esquerdo 2,5 cm, sem recuo especial. A reserva expressa do bloco prevalece sobre instruções gerais para preencher variáveis/remover marcadores, e deve ser sinalizada como pendente de revisão humana.

## Redigir e revisar

- Trabalhar no documento vinculado ao processo no SPA. Preservar a estrutura, fundamentos fixos, imagens e tarjas institucionais; adequar campos e tópicos casuísticos conforme o plugin e a autorização do usuário.
- Conferir fontes oficiais atuais. Se um fundamento fixo estiver materialmente desatualizado, apresentar a divergência concretamente, sem atualizar silenciosamente o texto institucional.
- Neste treinamento, o usuário escolheu **manter o fundamento de competência do modelo e deixá-lo pendente de revisão**. Essa decisão foi específica daquela peça; não é regra para manter teses desatualizadas em processos futuros.
- Não preencher a área de análise financeira reservada ao usuário. Não inventar pesquisas patrimoniais nem tratar exemplos do modelo como fatos. Sinalizar a área ainda não validada enquanto ela permanecer na minuta.
- Não alegar ausência de requerimento, laudo, consentimento ou tratamento anterior só porque o arquivo não pôde ser lido.
- Respeitar a vedação do plugin ao capítulo **IMPROCEDÊNCIA IMEDIATA OU PRODUÇÃO DE PROVA PERICIAL**, sem excluir automaticamente outros pedidos institucionais de prova.
- Distinguir salvamento automático no Google Docs de **Salvar passo** e de tramitação processual. Não assinar, protocolar, enviar para revisão nem avançar o fluxo sem instrução específica.
- Verificar o salvamento e informar as pendências sem declarar pronta para protocolo uma minuta incompleta.

## Formatação e seleção

- Na peça de treinamento, as páginas 1 a 26 foram a referência visual aprovada. Em outro processo, seguir o padrão do próprio modelo aprovado; não transformar esses números de página em regra geral.
- Títulos principais de seção: Times New Roman 16, azul `#000080`, negrito, centralizados e fundo branco. Títulos de tópicos: Times New Roman 14, azul `#000080`, negrito, justificados, fundo cinza `#F2F2F2` e bordas superior/inferior pretas de 0,75 pt; complementos jurídicos em itálico conforme o modelo. Corpo e pedidos pretos e justificados, preservando recuos e espaçamento. Subtítulos financeiros mantêm o padrão institucional próprio.
- **Não deixar o corpo dentro da célula cinza da caixa de título.** Conferir o fechamento de tabelas ao substituir trechos. O fundo cinza deve terminar no título; o corpo segue em fundo branco.
- Conferir recuos, largura e quebra de títulos longos para evitar texto cortado. Preservar cabeçalhos, imagens e tarjas.
- Em mudanças exclusivamente visuais, comparar texto e imagens antes/depois e inspecionar páginas representativas do trecho alterado.
- **Desmarcar a seleção integral ao terminar uma conferência ou cópia.** O destaque azul ou verde da seleção pode parecer fundo aplicado ao documento, inclusive no editor incorporado.
- Se o usuário disser que resolveu ou pedir para parar de localizar, interromper a interação.

## Correções permanentes aprovadas em 22/10/2026

Aplicar estas orientações do usuário nesta minuta e nos próximos processos, inclusive quando o modelo institucional trouxer cores ou instruções de edição diferentes.

1. **Texto objetivo e pedidos:** retirar a cor vermelha de edição e usar a formatação padrão da peça: corpo e pedidos em preto; títulos no padrão institucional. Preservar conteúdo, negritos, itálicos e sublinhados jurídicos pertinentes. Não alterar cores de logos, tarjas ou imagens probatórias.
2. **Laudo da parte autora:** consultar diretamente o laudo acostado à inicial, identificar diagnóstico, indicação e medicamento e inserir imagem/recorte legível no ponto do tópico objetivo que demonstra a indicação clínica e permite confrontá-la com a bula oficial. Registrar ID e página. Não deixar o marcador “[imagem]” nem substituir a prova por relato do NATJus ou de decisão. Comprovar o uso diverso da bula por confronto documental; não presumir que todo uso para a doença seja off label. Se o original não estiver legível, buscar alternativa de acesso e registrar a pendência antes de concluir.
3. **Título subjetivo:** sempre retirar o destaque amarelo de edição e adequar o título variável ao medicamento e à patologia, com a formatação institucional padrão, sem vermelho residual.
4. **LME e tópico da Ouvidoria:** no modelo **CNT - Medicamento Fora do SUS - CDSP MED**, conferir os documentos acostados à inicial e procurar o **LME — Laudo de Solicitação, Avaliação e Autorização de Medicamento(s)** do Componente Especializado da Assistência Farmacêutica. A referência visual tem cabeçalho SUS/Secretaria de Saúde, campos do paciente e médico, medicamento, quantidade mensal, CID, diagnóstico, anamnese e assinaturas. Se houver LME pertinente ao paciente, medicamento e solicitação em discussão, **retirar integralmente** o tópico “SOLICITAÇÃO POR E-MAIL À OUVIDORIA DA SECRETARIA ESTADUAL: FORMA EQUIVOCADA. AUSÊNCIA DE REQUERIMENTO ADMINISTRATIVO PELA FORMA CORRETA. NEGATIVA DE FORNECIMENTO: INEXISTÊNCIA. Art. 373, inciso I, do CPC.” Se não houver após conferência completa e legível dos anexos, **manter o tópico**, conforme orientação expressa do usuário. Arquivo inacessível não equivale a ausência; identificar a pendência. Modelo vazio ilustrativo não comprova requerimento concreto. Na adaptação, não afirmar envio por e-mail ou fatos procedimentais que os documentos não demonstrem; registrar eventual incompatibilidade factual para revisão, sem inventar fatos.
5. **NATJus individual:** ler integralmente a nota e inserir na minuta os recortes fiéis dos trechos relevantes para a defesa, com destaques pertinentes e identificação da nota, ID e página. Não substituir os recortes por resumo, promessa de inserção ou imagens de outro processo. Preservar contexto e registrar contradições relevantes.
6. **Conferência antes de salvar:** procurar vermelho residual no texto objetivo e nos pedidos, amarelo residual no título subjetivo, marcadores de imagem não substituídos e ausência de recortes do laudo/NAT. Conferir visualmente os trechos alterados. Salvar a mesma minuta vinculada ao SPA e, se o SPA armazenar PDF próprio, atualizar a versão armazenada pelo fluxo de edição e verificar persistência. Não considerar o salvamento do Google Docs suficiente para atualizar um PDF anteriormente gerado.



### Correspondência entre recortes do NATJus e síntese final — 22/10/2026
Após “Percebe-se, pois, que o NatJus reforça os seguintes pontos já tratados acima”, conferir todos os recortes inseridos e selecionar os itens correspondentes do modelo institucional. Não inserir prova e esquecer seu fundamento correspondente na síntese. Usar uma matriz de conferência: recorte/ID/página → conteúdo efetivo → item institucional pertinente → incluído/excluído e motivo. Conferir também o sentido inverso: cada item final deve ter suporte documental ou fundamentação já desenvolvida; não copiar toda a lista automaticamente.
No caso de treinamento, o usuário determinou acrescentar o item “Não foi demonstrada nenhuma ilegalidade da CONITEC:”, que havia sido omitido. A nota registra “Não avaliada”; isso não prova, por si só, ausência de ilegalidade, decisão de rejeição, procedimento em curso dentro do prazo, ausência de pedido de incorporação ou comportamento da indústria. Manter o item principal indicado pelo usuário como tese vinculada à fundamentação e conferir seu suporte no conjunto dos autos; não selecionar automaticamente seus subitens. Separar o que a nota afirma da inferência jurídica da defesa. Não transformar “o autor não comprovou evidência por ECR/revisão” em inexistência absoluta de estudos, nem ignorar respostas afirmativas sobre requerimento administrativo e laudo. A formatação final segue o padrão da peça, sem laranja/vermelho de edição.

## Aprendizados consolidados do fluxo

- **Escolha independente:** buscar o modelo e os tópicos diretamente no acervo institucional do plugin. Não transportar texto, seleção de teses ou fatos da contestação já protocolada. Quando o usuário autorizar comparação com defesa existente, usá-la apenas no alcance solicitado; referência de apresentação não a transforma em fonte de conteúdo.
- **Existência de defesa anterior:** registrar o fato na triagem. Ela não impede uma minuta de teste expressamente solicitada; não protocolar outra defesa por iniciativa própria.
- **Nome no SPA:** manter exatamente o nome original do modelo em “Nome da petição”. Não acrescentar “teste”, CNJ, medicamento, nome da parte ou outros sufixos sem instrução do usuário. O tipo deve permanecer Contestação.
- **Objetivo e casuístico:** selecionar o tópico específico pela indicação e faixa etária efetivamente comprovadas; não usar automaticamente o tópico do caso anterior. Manter os fundamentos institucionais selecionados e preencher apenas variáveis, provas e adaptações casuísticas autorizadas. Distinguir recortes de estudos/notas institucionais gerais dos recortes da nota individual do processo.
- **Corrigir a mesma versão:** quando já existir minuta, abrir “Andamentos → Minuta elaborada → Ações → Visualizar e editar minuta” (ou a opção equivalente na interface atual). Conferir o processo e a cópia Google Docs vinculada. Salvar a edição existente e verificar o novo PDF no andamento; não criar outra minuta nem escolher “Salvar modelo”. Não confundir “Salvar modelo” com “Salvar passo”.
- **Verificação persistida:** conferir no próprio SPA a conclusão de Salvar passo e o documento vinculado, além do indicador de salvamento do Docs. Verificar recortes, síntese correspondente, cores, título variável, tipo e nome da petição. Não baixar/exportar PDF ao final, salvo pedido expresso. Registrar a revisão e limitações reais no dossiê do caso, sem transportar dados pessoais ou conclusões desse caso para as regras gerais.

Consultar [a referência operacional](references/operacao-local.md) somente para configuração, diagnóstico da ponte ou dificuldades com o editor.




## Ensinamentos permanentes de 23/10/2026

- **Tópico objetivo pronto é texto institucional fixo:** preservar integralmente título, subtítulos, fundamentação, conclusões, citações, tabelas, imagens e destaques. Não renomear nem reescrever o tópico para adequá-lo à interpretação do caso ou do NATJus. A autorização genérica para revisar/corrigir não autoriza reformulação do bloco pronto. Alterar apenas variáveis e inserções expressamente previstas ou trechos especificamente autorizados pelo usuário. Eventual divergência material deve ser apontada separadamente; a análise individual fica no espaço casuístico, sem substituir a fundamentação objetiva.
- **Restauração:** se um tópico pronto tiver sido indevidamente modificado, restaurar também os parágrafos e subtítulos alterados, não apenas o título; comparar com o original institucional lido e preservar os recortes do caso nos locais autorizados.
- **Espaçamento:** manter o padrão aprovado do modelo, com entrelinhas 1,15 no corpo. Corrigir entrelinhas ampliadas sem alterar indiscriminadamente fontes, recuos, margens, espaços antes/depois, títulos, citações ou imagens. Comparar conteúdo e conferir visualmente o editor após a correção; ajuste de espaçamento não autoriza alteração textual.
- **Conclusão no SPA, sem download:** editar a mesma minuta vinculada, executar **Salvar passo** e verificar a conclusão do salvamento no SPA e o documento vinculado. Não baixar nem exportar PDF ao final da reestruturação, inclusive para uma conferência automática, salvo pedido posterior expresso do usuário. A geração/atualização interna pelo SPA pode integrar o salvamento, mas não exige download local. Conferir no próprio editor/SPA e registrar eventual limitação real de visualização, sem transformar o PDF local em requisito para concluir. Não assinar, protocolar ou tramitar sem ordem específica.



## Correções vinculantes — preservação, laudo e NATJus (06/11/2026)
Antes desta etapa, ler e aplicar [as correções expressas do usuário](../contestacao-medicamentos/references/CORRECOES_PRESERVACAO_LAUDO_NAT.md). Elas prevalecem em conflito: análise pelo MCP PJe; bloco humano integral; seleção das bolinhas do laudo; correspondência entre recortes e lista do NAT, inclusive não avaliação CONITEC; formatação efetiva e salvamento verificado na mesma minuta do SPA. Não transportar dados de casos anteriores.


## Prevalência de 18/11/2026
Aplicar as [correções permanentes de 18/11/2026](../contestacao-medicamentos/references/CORRECOES_APROVADAS.md#correções-permanentes-de-18112026), inclusive cópia Drive para Drive, retirada do tópico da Ouvidoria condicionada ao LME efetivo, distinção entre resposta municipal e requerimento estadual, e conferência do vínculo pelo andamento e pelo documento exato.
