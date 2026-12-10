---
name: montar-contestacao-medicamentos
description: Montar ou corrigir a contestação autorizada no mesmo Google Docs, preservando tópicos, formatação, recortes institucionais e tarjas cumulativas.
---

> **Regra permanente de 09/12/2026 — NATJus e documentos dos autos: transcrever.** Aprovada pelo usuário; prevalece sobre qualquer orientação anterior em conflito. Trechos do NATJus (e do laudo e demais documentos dos autos) entram na peça **transcritos, em texto preto e sem grifo** (sem amarelo ou outra cor de destaque), **nunca como recorte, print ou imagem**. Onde estas instruções disserem recorte, captura, print, imagem ou grifo de documento dos autos, leia: transcrição em texto preto, sem grifo. Identificar o documento, ID e página; transcrever pergunta, resposta e continuação, mantendo as ressalvas que alterem o sentido; marcar supressões com [...]. A lista síntese "Percebe-se, pois, que o NatJus reforça…" deve corresponder às respostas transcritas. Não alcança as imagens que já integram o modelo e os tópicos institucionais, o bloco reservado ao humano nem o destaque do checklist interno.

Consulte o [guia de uso no Claude](../contestacao-medicamentos/references/USO_NO_CLAUDE.md) para verificar o acesso às fontes e ferramentas necessárias.


## Orientações permanentes de 18/11/2026

Aplicar [as orientações de revisão dos tópicos e do NATJus](../contestacao-medicamentos/references/REVISAO_TOPICOS_E_NATJUS.md) nas etapas pertinentes. Elas prevalecem sobre instruções anteriores incompatíveis dentro deste plugin.


Na montagem de uma ação com dois ou mais medicamentos, aplicar [montagem institucional para múltiplos medicamentos](../contestacao-medicamentos/references/MULTIPLOS_MEDICAMENTOS_MONTAGEM.md), inclusive ordem dos blocos e cópia dos estilos efetivos.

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

# Montagem controlada
Entrada obrigatória: dossiê com plano versionado (aprovação humana dispensada desde 02/12/2026), modelo/tópicos lidos, fontes e mapa de variáveis, transcrições e imagens institucionais ou externas. Ler `../contestacao-medicamentos/references/MONTAGEM_E_IMAGENS.md` e `../contestacao-medicamentos/references/CONTRATO_DE_ETAPAS.md`.

## Bloqueios anteriores a qualquer montagem
Desde 02/12/2026 não exigir aprovação humana prévia do modelo e do plano: concluída a análise, montar diretamente, seguindo à risca esta habilidade. Confirmar a versão do plano registrada no dossiê. Se houver pendência essencial, apresentar e parar. Conferir ausência de pendência determinante de modelo, identidade, posologia, fundamento ou pedido. Modelo encontrado agora diferente do aprovado exige retorno à seleção; não substituir por iniciativa própria. Não usar conhecimento geral para completar texto institucional inacessível.

## Produção
1. Registrar hash/versão do original e criar a minuta nativa no Google Docs. Na primeira montagem, criar cópia nativa no Drive; nunca editar o modelo-mestre. Nas correções, editar a mesma minuta do usuário em lugar, com controle de revisão e histórico.
2. Inventariar corpo, tabelas, notas, cabeçalhos/rodapés, caixas de texto, imagens, hyperlinks e propriedades relevantes. Aplicar somente mapa aprovado M/A/E/S/N e mapa de variáveis, com fonte por preenchimento. Manter um histórico de alterações.
3. Substituir variáveis preservando estilos/runs; não reconstruir parágrafos inteiros só para trocar campo. Substituição global cega é vedada: um medicamento pode estar em citação fixa, exemplo técnico e descrição do caso com funções diferentes. Diferenciar título variável de título fixo.
4. Verificar todos os locais de uso de nome, CNJ, medicamento, princípio ativo, indicação, CID, data, quantidade, valor e ID, inclusive tabelas/cabeçalhos/rodapés. Atualizar repercussões nos cálculos e pedidos apenas conforme plano. Campo sem prova bloqueia conclusão; versão de trabalho, se autorizada, deve ficar claramente incompleta e nunca como versão final.
5. Inserir tópicos institucionais selecionados no local aprovado, preservando texto, ordem e formatação. Não resumir fundamentação, atualizar direito ou acrescentar pedido sem autorização específica. Conferir campos condicionais, alternativas mutuamente excludentes e coerência subsidiária.
6. Transcrever literalmente a prova dos autos no ponto indicado, com ID e página, seguindo as [correções aprovadas](../contestacao-medicamentos/references/CORRECOES_APROVADAS.md#transcrição-dos-documentos-dos-autos--26112026). Preservar os recortes incorporados aos modelos e tópicos institucionais. Conferir a origem e a ação aprovada para as imagens de fontes externas.
7. Tarjas e danos morais conforme material lido/plano, sem inventar cores/textos/posição. Preservar fonte, tamanhos, negritos, sublinhados, margens, espaçamentos, recuos, estilos, numeração, seções, cabeçalhos, rodapés, logos, tabelas, imagens e citações.
8. Conferir alterações textuais e integridade do arquivo. Renderizar todas as páginas e comparar com original, distinguindo repaginação esperada de perda de identidade visual; examinar cortes, tabelas, imagens, títulos órfãos e numeração. Sem ferramenta de renderização, declarar revisão visual pendente, sem certificar fidelidade completa.
9. Confirmar hash/versão do original inalterado. Salvar registro de diferenças e fontes. Encaminhar versão exata à auditoria; não afirmar pronta para protocolo.
10. Ao final, antes do encaminhamento à auditoria previsto no item 9, executar a habilidade [Checklist](../checklist-contestacao-medicamentos/SKILL.md) para inserir na primeira página o checklist de conferência (tópicos inseridos e excluídos, por medicamento). Atualizá-lo também após cada correção posterior.

## Correções posteriores
Receber relatório de auditoria e autorização específica. Registrar nova revisão na mesma minuta do Google Docs e aplicar somente achados autorizados e registrar antes/depois/justificativa. Se correção exigir nova estratégia, voltar ao plano humano. Reauditar alterações e dependências, mantendo versões anteriores.


## Orientações consolidadas do usuário
Aplicar as [orientações de 19/10/2026](../contestacao-medicamentos/references/ORIENTACOES_CONSOLIDADAS.md), especialmente nome original da petição no SPA, distinção idade/prioridade/Juizado, isolamento por processo, preservação reservada ao humano e verificação visual e de persistência. Não transportar fatos de casos anteriores.

## Aprendizados da peça corrigida — 04/11/2026
Montar NAT e eventual tópico de marca na estrutura institucional, com transcrições probatórias nos pontos indicados; preservar a abertura e a identidade visual, evitando narrativa própria e imagens integrais sem função. Aplicar [NAT, marca e montagem](../contestacao-medicamentos/references/APRENDIZADOS_NAT_MARCA_MONTAGEM.md). Não alterar a capacidade financeira. Não transferir fatos ou alterações específicas de pedidos do exemplo para novos casos.

