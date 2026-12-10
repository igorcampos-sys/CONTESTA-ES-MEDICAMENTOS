---
name: checklist-contestacao-medicamentos
description: Inserir na primeira página da contestação de um ou mais medicamentos, depois de montada, um checklist de conferência, em lista com marcadores, com as preliminares e os tópicos de mérito inseridos e os tópicos do modelo excluídos, com o motivo, identificados por medicamento quando houver mais de um. Executar automaticamente ao fim da montagem e quando o usuário pedir "checklist da peça", "lista do que foi inserido" ou "atualize o checklist".
---

> **Regra permanente de 09/12/2026 — NATJus e documentos dos autos: transcrever.** Aprovada pelo usuário; prevalece sobre qualquer orientação anterior em conflito. Trechos do NATJus (e do laudo e demais documentos dos autos) entram na peça **transcritos, em texto preto e sem grifo** (sem amarelo ou outra cor de destaque), **nunca como recorte, print ou imagem**. Onde estas instruções disserem recorte, captura, print, imagem ou grifo de documento dos autos, leia: transcrição em texto preto, sem grifo. Identificar o documento, ID e página; transcrever pergunta, resposta e continuação, mantendo as ressalvas que alterem o sentido; marcar supressões com [...]. A lista síntese "Percebe-se, pois, que o NatJus reforça…" deve corresponder às respostas transcritas. Não alcança as imagens que já integram o modelo e os tópicos institucionais, o bloco reservado ao humano nem o destaque do checklist interno.

Consulte o [guia de uso no Claude](../contestacao-medicamentos/references/USO_NO_CLAUDE.md) para verificar o acesso às fontes e ferramentas necessárias.

## Regras compartilhadas obrigatórias
Ler [correções aprovadas](../contestacao-medicamentos/references/CORRECOES_APROVADAS.md), [regras gerais](../contestacao-medicamentos/references/REGRAS_GERAIS.md), [entrega e continuidade](../contestacao-medicamentos/references/ENTREGA_E_CONTINUIDADE.md) e [orientações de revisão dos tópicos e do NATJus](../contestacao-medicamentos/references/REVISAO_TOPICOS_E_NATJUS.md). Nas ações com dois ou mais medicamentos, ler também [montagem institucional para múltiplos medicamentos](../contestacao-medicamentos/references/MULTIPLOS_MEDICAMENTOS_MONTAGEM.md). Os recursos compartilhados ficam na habilidade irmã contestacao-medicamentos, dentro deste mesmo plugin.
Executar somente esta etapa. Não iniciar subagentes automaticamente, não inventar fatos e não protocolar. Atualizar apenas a minuta do caso e o dossiê, nunca os recursos do plugin.

# Checklist de conferência na primeira página

Determinação expressa do usuário em 30/11/2026. Ao finalizar a montagem, inserir na primeira página da minuta um checklist de tudo o que foi inserido e argumentado na peça. É **exceção autorizada** às regras que vedam relatório, notas editoriais, justificativas e pendências na contestação. A exceção alcança somente o bloco da primeira página; não altera as regras aplicáveis ao restante da peça. O checklist serve **somente para conferência humana** e deve ser retirado antes do protocolo. Não se confunde com o Checklist do Minutador, que é o roteiro de trabalho.

## Quando executar
- Automaticamente, como último passo da [Montagem](../montar-contestacao-medicamentos/SKILL.md), depois de inserir todos os tópicos e conferir o texto, e antes de encaminhar a versão à auditoria.
- Após cada correção posterior na mesma minuta: atualizar o checklist existente em vez de criar outro.
- Quando o usuário pedir diretamente, sobre uma minuta já montada.

## Fonte do conteúdo
Montar o checklist **a partir da minuta efetivamente salva**, lida de novo depois da montagem, e confrontá-la com o plano aprovado e o mapa M/A/E/S/N do dossiê. Não listar o que está apenas no plano e não entrou na peça. Divergência entre plano e minuta não se resolve no checklist: registrar como pendência e informar o usuário. Sem plano ou modelo acessível, listar o que a minuta contém e marcar os excluídos como “PENDENTE — conferir”, sem presumir o que foi retirado.

## Conteúdo
Usar os títulos dos tópicos exatamente como estão na peça (ou no modelo, para os excluídos), na ordem em que aparecem.

1. **Preliminares inseridas**: cada preliminar presente na peça.
2. **Mérito inserido**: cada tópico e subtópico de mérito presente na peça, incluindo tópicos objetivos, defesa de medicamento fora do SUS, requisitos subjetivos, laudo, NATJus, bloco financeiro e pedidos subsidiários efetivamente inseridos.
3. **Tópicos do modelo excluídos**: cada tópico ou alternativa do modelo retirado, com o motivo em uma linha (ex.: “não cabível — autor não é idoso”, “medicamento ausente da RENAME”, “alternativa excludente de X”).

### Ação com dois ou mais medicamentos
- Manter um único checklist e as mesmas três seções, sem criar uma seção por medicamento.
- Acrescentar ao item o medicamento e a indicação entre colchetes quando o tópico se aplicar só a parte deles, por exemplo “[Medicamento A — indicação]”. Tópico comum a todos recebe “[todos]”.
- Tópico inserido para um medicamento e excluído para outro aparece nas duas seções, cada vez com o medicamento correspondente e, na exclusão, o motivo. O mesmo vale para as alternativas e os subitens do NATJus e da CONITEC.
- Conferir se cada medicamento pleiteado tem tópico objetivo ou consta da defesa genérica fora do SUS, ou se tem outro enquadramento registrado no plano. Se não tiver, registrar ☐ “[Medicamento] — sem tópico localizado na peça — PENDENTE — conferir”.

Não incluir outros dados do caso além do CNJ e do nome e da indicação do medicamento, nem cálculos, recortes, transcrições ou narrativa dos fatos. Não acrescentar fundamentação, avaliação de mérito nem recomendação. Item em situação incerta recebe a marca ☐ e a observação “PENDENTE — conferir”, sem afirmar que foi inserido. Bloco reservado ao preenchimento humano, inclusive o financeiro, recebe ☑ com “campos reservados ao preenchimento humano” quando estiver na peça. O checklist não autoriza incluir ou excluir tópico.

## Formato na minuta
- Posição: início do corpo do documento, antes do endereçamento, seguido de quebra de página. O conteúdo original da peça começa em nova página, sem nenhuma alteração.
- Primeira linha, em negrito e destacada: **“CHECKLIST DE CONFERÊNCIA — USO INTERNO — RETIRAR ANTES DE PROTOCOLAR”**.
- Logo abaixo: CNJ, medicamentos pleiteados e data/versão da montagem.
- Três subtítulos em negrito (Preliminares inseridas; Mérito inserido; Tópicos do modelo excluídos), cada um seguido de **lista com marcadores**: ☑ para inserido, ☒ para excluído, ☐ para pendente. Seção sem itens recebe “Nenhum”.
- Usar a fonte do corpo da peça, sem alterar estilos, cabeçalhos, rodapés, numeração ou seções do restante do documento. Não usar tabela. Se a lista não couber em uma página, deixá-la continuar na seguinte, sem reduzir a fonte nem omitir itens.

## Execução e conferência
1. Ler a versão atual da minuta no Google Docs. Se já houver checklist, substituí-lo integralmente pelo atualizado.
2. Inserir o bloco e a quebra de página sem tocar no restante do documento, com controle de revisão.
3. Reler a minuta salva e confirmar: checklist no início da primeira página; cada item corresponde a um título presente (ou ausente, para os excluídos); todos os medicamentos pleiteados foram considerados; o endereçamento começa no topo da página seguinte ao checklist; nada mais foi alterado.
4. Trabalhar na mesma minuta vinculada ao SPA. Não executar “Salvar passo” por causa do checklist sem autorização. Se houver PDF persistido, informar que ele pode conter o checklist e que precisa ser atualizado depois da retirada, antes do protocolo.
5. Registrar no dossiê a versão e a inserção do checklist. Na resposta ao usuário, lembrar em uma linha que o checklist deve ser retirado antes do protocolo.
