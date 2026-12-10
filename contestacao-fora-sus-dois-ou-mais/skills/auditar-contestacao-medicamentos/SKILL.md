---
name: auditar-contestacao-medicamentos
description: Conferir a contestação de medicamentos contra autos, modelos, cálculos e padrão visual, sem editar durante a auditoria.
---

> **Regra permanente de 09/12/2026 — NATJus e documentos dos autos: transcrever.** Aprovada pelo usuário; prevalece sobre qualquer orientação anterior em conflito. Trechos do NATJus (e do laudo e demais documentos dos autos) entram na peça **transcritos, em texto preto e sem grifo** (sem amarelo ou outra cor de destaque), **nunca como recorte, print ou imagem**. Onde estas instruções disserem recorte, captura, print, imagem ou grifo de documento dos autos, leia: transcrição em texto preto, sem grifo. Identificar o documento, ID e página; transcrever pergunta, resposta e continuação, mantendo as ressalvas que alterem o sentido; marcar supressões com [...]. A lista síntese "Percebe-se, pois, que o NatJus reforça…" deve corresponder às respostas transcritas. Não alcança as imagens que já integram o modelo e os tópicos institucionais, o bloco reservado ao humano nem o destaque do checklist interno.

Consulte o [guia de uso no Claude](../contestacao-medicamentos/references/USO_NO_CLAUDE.md) para verificar o acesso às fontes e ferramentas necessárias.


## Orientações permanentes de 18/11/2026

Aplicar [as orientações de revisão dos tópicos e do NATJus](../contestacao-medicamentos/references/REVISAO_TOPICOS_E_NATJUS.md) nas etapas pertinentes. Elas prevalecem sobre instruções anteriores incompatíveis dentro deste plugin.


Na auditoria de uma ação com dois ou mais medicamentos, conferir [montagem institucional para múltiplos medicamentos](../contestacao-medicamentos/references/MULTIPLOS_MEDICAMENTOS_MONTAGEM.md) contra a versão reaberta e as páginas renderizadas.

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

# Auditoria independente
Entrada: versão exata da minuta, modelo-base e tópicos, dossiê/plano/aprovação, documentos e pesquisas. Saída: `06 Auditorias/<caso>/auditoria_vNNN.md` e seção 14 do dossiê. Ler `../contestacao-medicamentos/references/AUDITORIA.md`.

Executar em etapa separada e somente leitura da minuta/modelo. Independência significa reconstruir conclusões e cálculos a partir das fontes, não apenas conferir resumo do montador. Não declarar revisão por outro agente ou pessoa se não ocorreu. A falta de revisor separado não autoriza omitir a etapa.

1. Identificar versão/hash e cobertura de acesso. Conferir aprovação correspondente, decisões invalidadas e alterações não autorizadas.
2. Reabrir documentos decisivos e checar cada afirmação material da minuta: partes/CNJ/juízo, datas/IDs, medicamento, princípio ativo, apresentação, posologia, indicação/CID, requerimento, fornecimento, nota e conclusões.
3. Refazer confronto PCDT por objeto e testar adequação do modelo escolhido, inclusive cumulativos, canabidiol, oncologia e componente. Questionar o modelo-base se estiver errado; a aprovação humana anterior não elimina o erro.
4. Conferir fatos adversos e ressalvas do NAT. Comparar as transcrições com os documentos e páginas de origem. Conferir que a prova atribuída ao processo veio dos autos correspondentes e que os recortes institucionais foram preservados.
5. Recalcular com receita, cronograma, embalagens/perdas, preços e marco salarial, sem partir do total do montador. Verificar limites inclusivos, alíquotas e bases diferentes de competência, causa e Juizado.
6. Conferir atualidade/aplicabilidade/modulação das fontes jurídicas e técnicas decisivas. Não repetir consulta recente válida sem motivo, mas verificar sua rastreabilidade e escopo. Se fonte essencial ausente, não aprovar conclusão.
7. Conferir cabimento de cada preliminar/tópico e relação entre pedidos iniciais, fundamentos e pedidos finais. Procurar omissões, incompatibilidades, repetições e uso automático de gatilho.
8. Comparar texto fixo e estrutura com modelos; aceitar só diferenças autorizadas. Buscar placeholders e resíduos de outro caso inclusive em imagens, cabeçalhos, rodapés, tabelas, notas e caixas de texto. Diferenciar citações legítimas de contaminação factual.
9. Examinar páginas renderizadas e comparações visuais. Sem renderização, registrar limitação e não declarar formatação integralmente conferida.
10. Apresentar achados **antes de corrigir**: código, gravidade, trecho/local, fonte, problema, impacto, correção recomendada, decisão necessária. Não editar minuta nesta skill.

## Veredito
- APROVADA: nenhuma falha/pendência material e verificações essenciais concluídas; ainda sujeita à revisão profissional.
- APROVADA COM AJUSTES: apenas ajustes delimitados sem mudar modelo, estratégia, prova essencial ou resultado; não equivale a versão liberada. Exigir aplicação autorizada e conferência posterior.
- REJEITADA: modelo inadequado, fato inventado/contaminado, cálculo determinante incorreto, argumento distorcido, alteração fixa não autorizada, objeto omitido ou fonte essencial indisponível. Indicar quando a rejeição decorre de impossibilidade de validação, não de erro demonstrado.

Não ocultar erro grave sob “com ajustes”. Auditoria externa sem modelo acessível pode apontar erros factuais, mas não certificar fidelidade institucional. Resultado de auditoria não é aprovação humana de protocolo.


## Orientações consolidadas do usuário
Aplicar as [orientações de 19/10/2026](../contestacao-medicamentos/references/ORIENTACOES_CONSOLIDADAS.md), especialmente nome original da petição no SPA, distinção idade/prioridade/Juizado, isolamento por processo, preservação reservada ao humano e verificação visual e de persistência. Não transportar fatos de casos anteriores.

## Checklist da primeira página — 30/11/2026
Conferir o [checklist](../checklist-contestacao-medicamentos/SKILL.md) contra a peça salva: presença, correspondência de cada item (inserido e excluído), identificação por medicamento e aviso de retirada antes do protocolo. Apontar divergência como achado, sem corrigir nesta etapa e sem tratar o bloco como resíduo.

## Aprendizados da peça corrigida — 04/11/2026
Verificar seleção e contexto das transcrições do NAT, suporte de cada item da lista, avaliação do tópico de marca e ausência de equivalência presumida; conferir também abertura, assinatura e blocos reservados. Aplicar [NAT, marca e montagem](../contestacao-medicamentos/references/APRENDIZADOS_NAT_MARCA_MONTAGEM.md). Não alterar a capacidade financeira. Não transferir fatos ou alterações específicas de pedidos do exemplo para novos casos.


Na síntese da nota individual, aplicar a [regra de correspondência entre transcrições e itens da CONITEC](../contestacao-medicamentos/references/MULTIPLOS_MEDICAMENTOS_MONTAGEM.md#conferência-obrigatória-do-tópico-objetivo-e-do-natjus). Confirmar que cada decisão expressa ou indicação não avaliada relevante está refletida no item correspondente, com medicamento e escopo, sem extrapolar a nota.
