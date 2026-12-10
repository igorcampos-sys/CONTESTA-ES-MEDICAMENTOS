---
name: checklist-contestacao-medicamentos
description: Inserir na primeira página da contestação de canabidiol montada um checklist de conferência, em lista com marcadores, com as preliminares e os tópicos de mérito inseridos e os tópicos do modelo excluídos, com o motivo. Executar automaticamente ao fim da montagem e quando o usuário pedir "checklist da peça", "lista do que foi inserido" ou "atualize o checklist".
---

> **Regra permanente de 09/12/2026 — NATJus e documentos dos autos: transcrever.** Aprovada pelo usuário; prevalece sobre qualquer orientação anterior em conflito. Trechos do NATJus (e do laudo e demais documentos dos autos) entram na peça **transcritos, em texto preto e sem grifo** (sem amarelo ou outra cor de destaque), **nunca como recorte, print ou imagem**. Onde estas instruções disserem recorte, captura, print, imagem ou grifo de documento dos autos, leia: transcrição em texto preto, sem grifo. Identificar o documento, ID e página; transcrever pergunta, resposta e continuação, mantendo as ressalvas que alterem o sentido; marcar supressões com [...]. A lista síntese "Percebe-se, pois, que o NatJus reforça…" deve corresponder às respostas transcritas. Não alcança as imagens que já integram o modelo e os tópicos institucionais, o bloco reservado ao humano nem o destaque do checklist interno.
Consulte o [guia de uso no Claude](../contestacao-medicamentos/references/USO_NO_CLAUDE.md) para verificar o acesso às fontes e ferramentas necessárias.

## Regras compartilhadas obrigatórias
Ler [correções aprovadas](../contestacao-medicamentos/references/CORRECOES_APROVADAS.md), [regras gerais](../contestacao-medicamentos/references/REGRAS_GERAIS.md) e [entrega e continuidade](../contestacao-medicamentos/references/ENTREGA_E_CONTINUIDADE.md). Os recursos compartilhados ficam na habilidade irmã contestacao-medicamentos, dentro deste mesmo plugin.
Ler também as [atualizações de canabidiol](../contestacao-medicamentos/references/ATUALIZACOES_CANABIDIOL_2026-11-16.md), que prevalecem sobre as demais regras, e as [correções de canabidiol](../contestacao-medicamentos/references/CORRECOES_CANABIDIOL.md).
Executar somente esta etapa. Não iniciar subagentes automaticamente, não inventar fatos e não protocolar. Atualizar apenas a minuta do caso e o dossiê, nunca os recursos do plugin.

# Checklist de conferência na primeira página

Determinação expressa do usuário em 30/11/2026. Ao finalizar a montagem, inserir na primeira página da minuta um checklist de tudo o que foi inserido e argumentado na peça. É **exceção autorizada** à regra “não inserir relatório na contestação” e, neste plugin, às regras que vedam relatórios internos, instruções ao revisor e avisos de pendência na peça. A exceção alcança somente o bloco da primeira página; no restante da peça essas vedações continuam integrais. O checklist serve **somente para conferência humana** e deve ser retirado antes do protocolo.

## Quando executar
- Automaticamente, como último passo da [Montagem](../montar-contestacao-medicamentos/SKILL.md), depois de inserir todos os tópicos e conferir o texto, e antes de encaminhar a versão à auditoria.
- Após cada correção posterior na mesma minuta: atualizar o checklist existente em vez de criar outro.
- Quando o usuário pedir diretamente, sobre uma minuta já montada.

## Fonte do conteúdo
Montar o checklist **a partir da minuta efetivamente salva**, lida de novo depois da montagem, e confrontá-la com o plano aprovado e o mapa M/A/E/S/N do dossiê. Não listar o que está apenas no plano e não entrou na peça. Divergência entre plano e minuta não se resolve no checklist: registrar como pendência e informar o usuário.

## Conteúdo
Usar os títulos dos tópicos exatamente como estão na peça (ou no modelo, para os excluídos), na ordem em que aparecem.

1. **Preliminares inseridas**: cada preliminar presente na peça.
2. **Mérito inserido**: cada tópico e subtópico de mérito presente na peça, incluindo os blocos específicos de canabidiol, a defesa cumulativa de fora do SUS ou o tópico objetivo que a substituiu, os requisitos subjetivos, o NATJus, o bloco financeiro e os pedidos subsidiários efetivamente inseridos.
3. **Tópicos do modelo excluídos**: cada tópico ou alternativa do modelo retirado, com o motivo em uma linha (ex.: “não cabível — autor não é idoso”, “medicamento ausente da RENAME”, “alternativa excludente de X”).

Tópico mantido igual ao modelo porque um documento não pôde ser lido recebe ☐ e “mantido igual ao modelo — PENDENTE — conferir”. Tópico de manutenção obrigatória que não esteja na peça não vira “excluído” por conta própria: marcar ☐ “PENDENTE — conferir” e informar o usuário. O checklist não autoriza excluir tópico.

Não incluir dados do caso, cálculos, recortes, transcrições ou narrativa dos fatos. Não acrescentar fundamentação, avaliação de mérito nem recomendação. Item em situação incerta recebe a marca ☐ e a observação “PENDENTE — conferir”, sem afirmar que foi inserido.

## Formato na minuta
- Posição: início do corpo do documento, antes do endereçamento, seguido de quebra de página. O conteúdo original da peça começa na página seguinte, sem nenhuma alteração.
- Primeira linha, em negrito e destacada: **“CHECKLIST DE CONFERÊNCIA — USO INTERNO — RETIRAR ANTES DE PROTOCOLAR”**.
- Logo abaixo: CNJ e data/versão da montagem.
- Três subtítulos em negrito (Preliminares inseridas; Mérito inserido; Tópicos do modelo excluídos), cada um seguido de **lista com marcadores**: ☑ para inserido, ☒ para excluído, ☐ para pendente. Seção sem itens recebe “Nenhum”.
- Usar a fonte do corpo da peça e entrelinhas 1,15, sem alterar estilos, cabeçalhos, rodapés, numeração ou seções do restante do documento. Não usar tabela.

## Execução e conferência
1. Ler a versão atual da minuta no Google Docs. Se já houver checklist, substituí-lo integralmente pelo atualizado.
2. Inserir o bloco e a quebra de página sem tocar no restante do documento.
3. Reler a minuta salva e confirmar: checklist na primeira página; cada item corresponde a um título presente (ou ausente, para os excluídos); o endereçamento começa na página 2; nada mais foi alterado.
4. Trabalhar na mesma minuta vinculada ao SPA. Se houver PDF persistido, informar que ele pode conter o checklist e que precisa ser atualizado depois da retirada, antes do protocolo.
5. Registrar no dossiê a versão e a inserção do checklist. Na resposta ao usuário, lembrar em uma linha que o checklist deve ser retirado antes do protocolo.

## Lições de formatação e montagem — 09/12/2026
Ler e aplicar as [lições de formatação e montagem no Google Docs](../contestacao-medicamentos/references/LICOES_FORMATACAO_GOOGLE_DOCS_2026-12-09.md): ordem das operações da API (estilo de parágrafo antes do de texto), títulos em negrito explícito, cópia de tópicos do Drive com diff de estilos, parágrafos em branco antes de tabelas, conferência de idade/Juizado/valor da causa e verificação estrutural da formatação na auditoria. Prevalecem sobre orientações anteriores em conflito.
