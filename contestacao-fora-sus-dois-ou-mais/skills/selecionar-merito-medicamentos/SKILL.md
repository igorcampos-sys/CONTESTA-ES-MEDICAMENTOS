---
name: selecionar-merito-medicamentos
description: Selecionar teses e tópicos de mérito para defesa do Estado em medicamentos, preservando textos fixos e provas do caso.
---

> **Regra permanente de 09/12/2026 — NATJus e documentos dos autos: transcrever.** Aprovada pelo usuário; prevalece sobre qualquer orientação anterior em conflito. Trechos do NATJus (e do laudo e demais documentos dos autos) entram na peça **transcritos, em texto preto e sem grifo** (sem amarelo ou outra cor de destaque), **nunca como recorte, print ou imagem**. Onde estas instruções disserem recorte, captura, print, imagem ou grifo de documento dos autos, leia: transcrição em texto preto, sem grifo. Identificar o documento, ID e página; transcrever pergunta, resposta e continuação, mantendo as ressalvas que alterem o sentido; marcar supressões com [...]. A lista síntese "Percebe-se, pois, que o NatJus reforça…" deve corresponder às respostas transcritas. Não alcança as imagens que já integram o modelo e os tópicos institucionais, o bloco reservado ao humano nem o destaque do checklist interno.

Consulte o [guia de uso no Claude](../contestacao-medicamentos/references/USO_NO_CLAUDE.md) para verificar o acesso às fontes e ferramentas necessárias.


## Orientações permanentes de 18/11/2026

Aplicar [as orientações de revisão dos tópicos e do NATJus](../contestacao-medicamentos/references/REVISAO_TOPICOS_E_NATJUS.md) nas etapas pertinentes. Elas prevalecem sobre instruções anteriores incompatíveis dentro deste plugin.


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

# Mérito e tópicos
Entrada: base factual, NAT, classificação, cálculos e preliminares. Saída: seção 11 do dossiê, mapa de tópicos/pedidos e riscos; não montar texto de contestação.

## Mérito objetivo
1. Procurar tópico pronto por medicamento + indicação/doença + população/linha. Abrir planilha e documento vinculado; confirmar versão e conteúdo, sem usar apenas título. Ler instruções e blocos condicionais.
2. Na ausência, consultar rascunho institucional de PCDT como apoio: rascunho não é protocolo oficial nem automaticamente tópico aprovado. Confirmar status/autorização antes de usar sua redação.
3. Conferir as informações de PCDT/CONITEC/ANVISA nos autos, NAT, listas e acervo previstos no manual. Não exigir pesquisa independente em sites quando já houver tópico ou documentação pertinente.
4. Sem tópico específico, localizar o bloco institucional residual de medicamento fora do SUS previsto no manual P0704–P0721; preencher campos somente na montagem aprovada. Sem esse bloco acessível, registrar MODELO NÃO LOCALIZADO, não improvisar defesa nova.
5. Para não recomendação CONITEC, verificar indicação/população, relatório completo, decisão e vigência. Manual P0752 prevê tópico próprio quando não houver objetivo específico; se o tópico existente já cobre o ponto, evitar duplicação. Não confundir não incorporação com ineficácia absoluta ou contraindicação clínica.
6. Regime fora do SUS com registro: confrontar todos os requisitos pertinentes do Tema 6 em matriz — requerimento/negativa; situação do ato de não incorporação (incluindo alternativas da tese); impossibilidade de substituição; evidência qualificada; imprescindibilidade/laudo/histórico; incapacidade financeira. Conferir redação atual e não inventar requisito cumulativo adicional.
7. Ausência de registro/autorização/importação, oncologia e incorporados exigem regime específico verificado; não aplicar Tema 6 indiscriminadamente. Para 1B/2 com enquadramento confirmado, observar defesa essencialmente processual do manual P0405, sem alegar inexistência de dever estadual demonstrado.

## Mérito individualizado
8. Reutilizar fatos e NAT do dossiê. Distinguir inexistência, insuficiência, desatualização e indisponibilidade de laudo/exame/receita. Laudo genérico pode fragilizar prova, não provar que a doença inexiste. Não criar validade universal de receita.
9. Requerimento: identificar canal competente, conteúdo, indicação, destinatário e resposta. Pedido municipal não é automaticamente pedido à SES, mas também não é inexistente. Ouvidoria: a regra antiga “localizou solicitação de laudo, retirar tópico” só se aplica se o tópico exato e o contexto institucional confirmarem; existência isolada de ofício não resolve mérito.
10. Não confundir incapacidade para tratamento com justiça gratuita. Comparar renda/patrimônio, liquidez, despesas e custo; pesquisas autorizadas por CPF correto, inclusive representante quando pertinente a menor, sem presumir capacidade pela profissão, endereço ou consulta particular. Preservar dados sensíveis fora de relatórios desnecessários.
11. Se tutela deferida sem nota, encaminhar questão processual a preliminares; se indeferida, avaliar tópico de ausência técnica no mérito conforme P0699–P0701. Conferir outros especialistas e regime aplicável; não alegar nulidade universal.
12. Mapear cada pedido inicial para resposta, fundamento, prova e pedido final; danos morais/ressarcimento/pedidos não medicamentosos não podem desaparecer. Separar ilegitimidade relativa ao dano da defesa de mérito indenizatória. Multa: examinar destinatário, valor, prazo, cumprimento e pertinência; não inserir ataque automático.
13. Tarjas, dano moral após análise financeira e outras regras herdadas: localizar material e verificar compatibilidade com modelo-base. Preservar regra quando confirmada; conflito de posição exige escolha no plano, não reordenação automática.
14. Provas: não inserir o capítulo “IMPROCEDÊNCIA IMEDIATA OU PRODUÇÃO DE PROVA PERICIAL”, conforme orientação expressa. Não acionar o antigo gatilho de custo para esse capítulo. Preservar os demais pedidos institucionais selecionados, sem criar requerimentos acessórios automaticamente.

Entregar teses principais/subsidiárias/a evitar, tópicos lidos, blocos M/A/E/S/N, fatos que podem preencher variáveis, prova adversa, riscos e pedidos correspondentes. Tópico novo só mediante decisão expressa posterior, justificado pela lacuna institucional real.


## Orientações consolidadas do usuário
Aplicar as [orientações de 19/10/2026](../contestacao-medicamentos/references/ORIENTACOES_CONSOLIDADAS.md), especialmente nome original da petição no SPA, distinção idade/prioridade/Juizado, isolamento por processo, preservação reservada ao humano e verificação visual e de persistência. Não transportar fatos de casos anteriores.

## Aprendizados da peça corrigida — 04/11/2026
Avaliar expressamente Escolha de marca ou modelo quando houver referência comercial; conferir pedido, restrição, justificativa e DCB/DCI. Não presumir intercambialidade, existência de genérico ou exclusividade indevida. Aplicar [NAT, marca e montagem](../contestacao-medicamentos/references/APRENDIZADOS_NAT_MARCA_MONTAGEM.md). Não alterar a capacidade financeira. Não transferir fatos ou alterações específicas de pedidos do exemplo para novos casos.

