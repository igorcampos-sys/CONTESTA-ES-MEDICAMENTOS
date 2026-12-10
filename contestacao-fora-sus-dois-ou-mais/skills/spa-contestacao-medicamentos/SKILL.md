---
name: spa-contestacao-medicamentos
description: Localiza na caixa do SPA PGE-MT processos designados com manifestação sugerida Contestação, consulta seus autos pelo MCP PJe CDSP e trabalha no modelo institucional de medicamentos no SPA conforme o fluxo ensinado pelo usuário.
---

> **Regra permanente de 09/12/2026 — NATJus e documentos dos autos: transcrever.** Aprovada pelo usuário; prevalece sobre qualquer orientação anterior em conflito. Trechos do NATJus (e do laudo e demais documentos dos autos) entram na peça **transcritos, em texto preto e sem grifo** (sem amarelo ou outra cor de destaque), **nunca como recorte, print ou imagem**. Onde estas instruções disserem recorte, captura, print, imagem ou grifo de documento dos autos, leia: transcrição em texto preto, sem grifo. Identificar o documento, ID e página; transcrever pergunta, resposta e continuação, mantendo as ressalvas que alterem o sentido; marcar supressões com [...]. A lista síntese "Percebe-se, pois, que o NatJus reforça…" deve corresponder às respostas transcritas. Não alcança as imagens que já integram o modelo e os tópicos institucionais, o bloco reservado ao humano nem o destaque do checklist interno.

Consulte o [guia de uso no Claude](../contestacao-medicamentos/references/USO_NO_CLAUDE.md) para verificar o acesso às fontes e ferramentas necessárias.


## Uso no ChatGPT pelo navegador

Esta edição inclui as habilidades e referências. A ponte local de triagem do SPA e o editor vinculado ao Windows dependem do ambiente original. Execute etapas integradas somente se o conector institucional já autorizado para a etapa estiver disponível no chat e fornecer as operações exigidas pelo fluxo. Para o PJe, mantenha a exigência do conector pje-cdsp indicado nesta habilidade. Se uma integração estiver indisponível, indique a etapa afetada no chat e prossiga com a análise documental que a habilidade permite a partir dos arquivos fornecidos. Preserve as aprovações e os limites de execução do fluxo original.


## Orientações permanentes de 18/11/2026

Aplicar [as orientações de revisão dos tópicos e do NATJus](../contestacao-medicamentos/references/REVISAO_TOPICOS_E_NATJUS.md) nas etapas pertinentes. Elas prevalecem sobre instruções anteriores incompatíveis dentro deste plugin.


## Prioridade expressa da usuária — automação e modelo original (09/11/2026)

Executar um processo indicado por vez. Preservar a formatação do modelo e dos tópicos originais: fonte, tamanho, espaçamento, recuos, alinhamentos e estilos. Não aplicar padronização numérica própria, mesmo se uma referência antiga indicar medidas gerais. Adaptar campos mantendo os runs e estilos nativos; tópicos prontos conservam os estilos da origem. Não inserir notas editoriais, justificativas ou pendências no corpo; informá-las no chat e no dossiê. Essas orientações expressas prevalecem sobre instruções antigas conflitantes. Financeiro continua reservado ao humano; não assinar, protocolar ou tramitar.

## Execução automatizada de um processo

Para elaborar e salvar com um comando, seguir [a rotina por processo](references/FLUXO_AUTOMATICO.md). Coordenar as ferramentas existentes, preservar aprovações válidas, registrar estado e retomar sem duplicar a minuta. A rotina inclui busca dos tópicos objetivos, preservação dos estilos originais e verificação do PDF armazenado no SPA. O verificador determinístico está em `scripts/verificar_pdf_spa.py`; requer Python com `pypdf`. Não confundir rotina assistida com agendamento ou serviço de execução contínua.

## Conexão PJe — orientação da usuária em 09/11/2026
Sempre que a elaboração, triagem, análise, revisão ou auditoria de uma contestação exigir acesso a um processo judicial ou aos seus autos, usar o MCP PJe CDSP (pje-cdsp) como fonte processual, inclusive para localizar documentos e ler páginas em imagem. Esta é uma regra das habilidades do plugin de contestações; não exige nem autoriza alterar o servidor MCP PJe. Antes de solicitar documentos ou IDs à usuária, usar as ferramentas pertinentes de consulta, listagem e leitura desse MCP, reaproveitando os resultados já obtidos. Persistindo uma falha, registrar a limitação concreta e continuar as tarefas independentes, sem presumir ausência de prova.

Para qualquer consulta ou leitura do PJe, utilizar exclusivamente o MCP configurado como pje-cdsp, no endpoint https://pje-mcp-worker-tjmt.joaooliveira.workers.dev/mcp/individual .
Esta regra prevalece sobre referências históricas a outros conectores PJe/MNI. Se as ferramentas desse servidor não estiverem disponíveis ou o acesso falhar, registrar a pendência; não recorrer automaticamente a outro MCP, navegador ou autos do SPA como substituto de consulta ao PJe.
A conexão triagem permanece destinada ao SPA; Google Drive permanece destinado ao acervo. Não ampliar autorizações de edição, assinatura, protocolo ou envio.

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
- Aplicar `spa-mcp-med-thaina:triar-medicamentos`, `spa-mcp-med-thaina:analisar-documentos-medicamentos` e `spa-mcp-med-thaina:analisar-natjus-medicamentos` do plugin **Contestação - Medicamento Fora do SUS**. Para o fluxo completo, usar `contestacao-medicamentos` e as demais habilidades necessárias.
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

Antes de analisar preliminares ou montar/revisar uma peça sem tópico objetivo específico, ler [as seis correções aprovadas pelo usuário](references/sem-topico-objetivo.md). Elas prevalecem sobre orientações anteriores conflitantes desta habilidade e do plugin: sem esclarecimento inicial; conferir a idade do beneficiário mesmo com MP substituto; consultar a RENAME 2024.pdf e inserir recortes se o medicamento constar; se não constar, preservar o trecho original para preenchimento humano; alterar apenas o cabeçalho do bloco institucional reservado; NAT com transcrições e síntese, sem preâmbulo; corpo TNR 14, entrelinhas 1,15, primeira linha 1,25 cm e citações TNR 12, recuo esquerdo 2,5 cm, sem recuo especial. A reserva expressa do bloco prevalece sobre instruções gerais para preencher variáveis/remover marcadores, e deve ser sinalizada como pendente de revisão humana.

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
2. **Laudo da parte autora:** consultar diretamente o laudo acostado à inicial, identificar diagnóstico, indicação e medicamento e transcrever literalmente o trecho legível no ponto do tópico objetivo que demonstra a indicação clínica e permite confrontá-la com a bula oficial. Registrar ID e página. Não deixar o marcador “[imagem]” nem substituir a prova por relato do NATJus ou de decisão. Comprovar o uso diverso da bula por confronto documental; não presumir que todo uso para a doença seja off label. Se o original não estiver legível, buscar alternativa de acesso e registrar a pendência antes de concluir.
3. **Título subjetivo:** sempre retirar o destaque amarelo de edição e adequar o título variável ao medicamento e à patologia, com a formatação institucional padrão, sem vermelho residual.
4. **LME e tópico da Ouvidoria:** no modelo **CNT - Medicamento Fora do SUS - CDSP MED**, conferir os documentos acostados à inicial e procurar o **LME — Laudo de Solicitação, Avaliação e Autorização de Medicamento(s)** do Componente Especializado da Assistência Farmacêutica. A referência visual tem cabeçalho SUS/Secretaria de Saúde, campos do paciente e médico, medicamento, quantidade mensal, CID, diagnóstico, anamnese e assinaturas. Se houver LME pertinente ao paciente, medicamento e solicitação em discussão, **retirar integralmente** o tópico “SOLICITAÇÃO POR E-MAIL À OUVIDORIA DA SECRETARIA ESTADUAL: FORMA EQUIVOCADA. AUSÊNCIA DE REQUERIMENTO ADMINISTRATIVO PELA FORMA CORRETA. NEGATIVA DE FORNECIMENTO: INEXISTÊNCIA. Art. 373, inciso I, do CPC.” Se não houver após conferência completa e legível dos anexos, **manter o tópico**, conforme orientação expressa do usuário. Arquivo inacessível não equivale a ausência; identificar a pendência. Modelo vazio ilustrativo não comprova requerimento concreto. Na adaptação, não afirmar envio por e-mail ou fatos procedimentais que os documentos não demonstrem; registrar eventual incompatibilidade factual para revisão, sem inventar fatos.
5. **NATJus individual:** ler integralmente a nota e transcrever na minuta os trechos pertinentes, com identificação da nota, ID e página. Preservar o contexto e as ressalvas. Registrar contradições relevantes no dossiê.
6. **Conferência antes de salvar:** ao fim da montagem, executar a habilidade [Checklist](../checklist-contestacao-medicamentos/SKILL.md), se ainda não executada na versão atual; procurar vermelho residual no texto objetivo e nos pedidos, amarelo residual no título subjetivo, marcadores de imagem não substituídos e ausência das transcrições do laudo/NAT e dos recortes institucionais previstos. Conferir visualmente os trechos alterados. Salvar a mesma minuta vinculada ao SPA e, se o SPA armazenar PDF próprio, atualizar a versão armazenada pelo fluxo de edição e verificar persistência. Não considerar o salvamento do Google Docs suficiente para atualizar um PDF anteriormente gerado.



### Correspondência entre transcrições do NATJus e síntese final — 22/10/2026
Após “Percebe-se, pois, que o NatJus reforça os seguintes pontos já tratados acima”, conferir todos os trechos transcritos e selecionar os itens correspondentes do modelo institucional. Não inserir prova e esquecer seu fundamento correspondente na síntese. Usar uma matriz de conferência: transcrição/ID/página → conteúdo efetivo → item institucional pertinente → incluído/excluído e motivo. Conferir também o sentido inverso: cada item final deve ter suporte documental ou fundamentação já desenvolvida; não copiar toda a lista automaticamente.
No caso de treinamento, o usuário determinou acrescentar o item “Não foi demonstrada nenhuma ilegalidade da CONITEC:”, que havia sido omitido. A nota registra “Não avaliada”; isso não prova, por si só, ausência de ilegalidade, decisão de rejeição, procedimento em curso dentro do prazo, ausência de pedido de incorporação ou comportamento da indústria. Manter o item principal indicado pelo usuário como tese vinculada à fundamentação e conferir seu suporte no conjunto dos autos; não selecionar automaticamente seus subitens. Separar o que a nota afirma da inferência jurídica da defesa. Não transformar “o autor não comprovou evidência por ECR/revisão” em inexistência absoluta de estudos, nem ignorar respostas afirmativas sobre requerimento administrativo e laudo. A formatação final segue o padrão da peça, sem laranja/vermelho de edição.

## Aprendizados consolidados do fluxo

- **Escolha independente:** buscar o modelo e os tópicos diretamente no acervo institucional do plugin. Não transportar texto, seleção de teses ou fatos da contestação já protocolada. Quando o usuário autorizar comparação com defesa existente, usá-la apenas no alcance solicitado; referência de apresentação não a transforma em fonte de conteúdo.
- **Existência de defesa anterior:** registrar o fato na triagem. Ela não impede uma minuta de teste expressamente solicitada; não protocolar outra defesa por iniciativa própria.
- **Nome no SPA:** manter exatamente o nome original do modelo em “Nome da petição”. Não acrescentar “teste”, CNJ, medicamento, nome da parte ou outros sufixos sem instrução do usuário. O tipo deve permanecer Contestação.
- **Objetivo e casuístico:** selecionar o tópico específico pela indicação e faixa etária efetivamente comprovadas; não usar automaticamente o tópico do caso anterior. Manter os fundamentos institucionais selecionados e preencher apenas variáveis, provas e adaptações casuísticas autorizadas. Distinguir recortes de estudos/notas institucionais gerais das transcrições da nota individual do processo.
- **Corrigir a mesma versão:** quando já existir minuta, abrir “Andamentos → Minuta elaborada → Ações → Visualizar e editar minuta” (ou a opção equivalente na interface atual). Conferir o processo e a cópia Google Docs vinculada. Salvar a edição existente e verificar o novo PDF no andamento; não criar outra minuta nem escolher “Salvar modelo”. Não confundir “Salvar modelo” com “Salvar passo”.
- **Verificação persistida:** conferir o conteúdo no PDF efetivamente aberto a partir do SPA, além do indicador de salvamento do Docs. Verificar recortes institucionais, transcrições e síntese correspondente, cores, título variável, tipo e nome da petição. Registrar a revisão e as pendências no dossiê do caso, sem transportar dados pessoais ou conclusões desse caso para as regras gerais.

Consultar [a referência operacional](references/operacao-local.md) somente para configuração, diagnóstico da ponte ou dificuldades com o editor.




## Integração no SPA MCP MED — 05/11/2026

As habilidades e referências de contestação de medicamentos estão reunidas neste mesmo plugin. As referências locais às habilidades irmãs são suficientes; não exigir instalação separada do plugin de origem. Esta integração preserva a conexão e as ferramentas existentes, sem adicionar capacidades de servidor que não estejam implementadas.

Elaborar na mesma minuta vinculada ao processo no SPA, no editor que o sistema abre. Preservar tipo e nome original da petição. Usar o acesso já autorizado do usuário; não exigir liberação do e-mail saude@pge.mt.gov.br nem mudar o compartilhamento. Se o conector não puder acessar a cópia, usar o navegador autenticado quando disponível. Não contornar bloqueios de uma ferramenta: seguir uma alternativa autorizada e conferir o resultado.

Em falhas de inserção volumosa no navegador, preservar a versão atual e tentar alterações menores, verificadas a cada etapa. Não repetir colagem integral sem verificar o estado persistido.

Quando o usuário solicitar elaborar e salvar no SPA, conferir salvamento do editor e concluir o salvamento da mesma minuta pelo passo nativo, verificando a versão armazenada no SPA. Isso não autoriza assinar, protocolar, encaminhar para revisão, avocar ou avançar outras tarefas. Se houver interrupção, registrar o que foi efetivamente persistido e as pendências; não anunciar conclusão sem evidência.

Estas são regras operacionais gerais. Não incorporar dados pessoais, diagnósticos ou conclusões de um processo específico às instruções permanentes. As reservas de revisão humana, inclusive financeiro e pedidos, continuam aplicáveis.

