---
name: "fila-producao-assessor"
description: "Percorre a Fila de produção (planilha Triagem MED) processo a processo: pega o primeiro Pendente, marca Em execução, minuta pelo plugin do modelo (coluna G), marca Concluído e passa ao próximo."
---

# Fila de produção

Pega, na planilha Triagem MED, o primeiro processo da Fila de produção com status "Pendente" (coluna K), sem identificar a caixa de um assessor específico. Marca o processo como "Em execução", informa o modelo de contestação (coluna G), aciona o plugin de contestação correspondente para analisar os autos e elaborar a peça e, ao finalizar a minuta, marca o processo como "Concluído". Em seguida passa automaticamente para o próximo pendente, sem novo acionamento, até a fila acabar ou o trabalho ser interrompido.

## Fonte

- Planilha Google "Triagem MED": https://docs.google.com/spreadsheets/d/1U2Cl5Bgw-zzePuEOSvXrfLqytwfF-zsiDmuOR-v1pGc
- ID: `1U2Cl5Bgw-zzePuEOSvXrfLqytwfF-zsiDmuOR-v1pGc`
- Aba: **Fila de produção** (a linha 1 é o cabeçalho)
- Colunas usadas:
  - **A**: Data de entrada
  - **C**: Número do processo
  - **F**: Assessor designado (apenas informativo; não é mais usado como filtro)
  - **G**: Modelo
  - **H**: Link da peça
  - **K**: Status da execução (lido para achar o pendente e atualizado ao iniciar e ao concluir)

Confirme as posições pelo cabeçalho da linha 1, não só pela letra da coluna, caso a planilha mude.

## Passo a passo (ciclo por processo)

1. **Não pergunte o assessor e não filtre pela coluna F.** A skill não identifica mais a caixa de um assessor específico. Se o usuário informar um nome, ignore-o, salvo pedido expresso de filtrar por assessor.
2. **Leia a aba ao vivo**, sem usar cópia ou memória, a cada ciclo. Use `mcp__Google_Sheets__get_values` com o intervalo `'Fila de produção'!A:S`. Se as ferramentas não estiverem carregadas, carregue-as com ToolSearch (`select:mcp__Google_Sheets__get_values,mcp__Google_Sheets__update_values`).
3. **Escolha o primeiro pendente.** Percorra as linhas de cima para baixo (a ordem da planilha é a ordem da fila) e escolha a primeira em que a coluna K (Status da execução) for "Pendente" (ignore caixa, acento e espaços), desconsiderando as linhas já puladas nesta execução (ver "Processos pulados"). Ignore as demais, como "Em execução", "Concluído", "Tramitado ao assessor" e "Erro". Anote o número da linha na planilha.
4. **Leia o modelo na coluna G** dessa linha. Remova quebras de linha e espaços no início e no fim, porque muitas células vêm com `\n` na frente. Mantenha o nome exato do modelo, sem abreviar nem reinterpretar.
5. **Não conclua nada além do que está na planilha.** O modelo vem só da coluna G. Não deduza o modelo a partir dos autos nem de outra coluna. Se a célula estiver vazia, escreva "modelo não preenchido".
6. **Marque "Em execução".** Antes de começar, releia a célula K da linha; se ainda for "Pendente", grave "Em execução" nela com `mcp__Google_Sheets__update_values` (somente a célula K da linha). Se já mudou (outra pessoa pegou o processo), volte ao passo 3 e escolha o próximo pendente. Se o modelo estiver vazio, não altere o status: registre o processo como pulado e volte ao passo 3.
7. **Acione o plugin** conforme a seção abaixo e elabore a minuta.
8. **Ao finalizar a minuta, marque "Concluído"** (seção "Atualização do status").
9. **Passe para o próximo:** volte ao passo 2 e repita o ciclo, sem esperar novo acionamento do usuário. A fila é relida a cada ciclo, para pegar mudanças feitas na planilha enquanto o trabalho corria.

## Quando parar

O ciclo termina quando:

- não houver mais processo pendente (exceto os pulados nesta execução);
- o trabalho for interrompido (PJe indisponível, planilha ou conector inacessível, erro no plugin que impeça seguir, pedido do usuário para parar). Nesse caso não avance para o próximo processo; trate o status do atual conforme "Atualização do status".

Ao terminar, dê um resumo curto: quantos processos foram concluídos (com número e modelo de cada um), quais foram pulados e por quê, e, se parou antes do fim, em qual processo e por quê.

## Resposta a cada processo

Uma linha com o processo escolhido, antes de acionar o plugin:

| Nº do processo | Modelo | Peça |
|---|---|---|
| 1008836-31.2026.8.11.0040 | CNT - Canabidiol - CDSP MED | link |

Avise numa linha que o status foi alterado para "Em execução". Ao concluir, avise numa linha que foi alterado para "Concluído" e que vai para o próximo (ou que a fila acabou).

Se não houver nenhum processo pendente na fila, diga isso e informe quantos há em cada outro status.

## Acionamento do plugin por modelo

Depois de informar o processo escolhido e marcá-lo como "Em execução", acione o plugin de contestação que corresponde ao modelo dele, conforme a coluna G. Use a ferramenta Skill para carregar a habilidade `contestacao-medicamentos` do plugin indicado, que analisa os autos e elabora a contestação.

| Modelo na coluna G | Plugin a acionar |
|---|---|
| CNT - Medicamento Fora do SUS - CDSP MED | **Contestação - Medicamento Fora do SUS** (processo com um medicamento) ou **Contestação - Medicamento Fora do SUS - Um medicamento ou mais** (processo com dois ou mais medicamentos) |
| CNT - Canabidiol - CDSP MED | **Contestação - Medicamento Canabidiol** |

Regras:

- Compare o modelo ignorando caixa, acento, espaços e quebras de linha.
- No modelo "Medicamento Fora do SUS", um medicamento usa "Contestação - Medicamento Fora do SUS"; dois ou mais usam "Contestação - Medicamento Fora do SUS - Um medicamento ou mais".
- **Não pergunte ao usuário quantos medicamentos o processo pede.** Defina isso você mesmo, analisando os autos antes de acionar o plugin:
  1. Consulte o processo no PJe pelo MCP PJe (`tjmt_mni_listar_documentos`) e localize a petição inicial.
  2. Leia a petição inicial (`tjmt_mni_obter_documento` ou `tjmt_mni_ler_documento_trecho`), em especial os pedidos, e conte os medicamentos pedidos. Se a inicial for ambígua, confira a receita ou o laudo médico juntados com ela.
  3. Um medicamento: acione "Contestação - Medicamento Fora do SUS". Dois ou mais: acione "Contestação - Medicamento Fora do SUS - Um medicamento ou mais".
  4. Informe numa linha a conclusão e a fonte (por exemplo: "Inicial (ID 123456) pede 2 medicamentos: X e Y. Plugin: Fora do SUS - Um medicamento ou mais.") e siga direto, sem pedir confirmação.
  5. Só pergunte se os autos não puderem ser lidos (PJe indisponível ou documento inacessível); nesse caso, diga o que faltou.
- **Modelo que não consta da tabela acima:** leia o nome exato do modelo na coluna G e procure, entre os plugins e habilidades instalados na sessão (lista de skills disponíveis; use ListPlugins, ListSkills ou SearchSkills se precisar), um plugin de contestação cujo nome ou descrição corresponda ao tema do modelo (por exemplo, "oncológico" para um modelo de medicamento oncológico). Se houver correspondência clara, acione a habilidade `contestacao-medicamentos` desse plugin e diga, numa linha, qual modelo foi casado com qual plugin. Se houver mais de um plugin plausível ou a correspondência for duvidosa, pergunte qual usar. Se não houver plugin instalado correspondente, diga que o modelo não tem plugin instalado, não acione nenhum, devolva a célula K a "Pendente", registre o processo como pulado e volte ao passo 3. Não improvise.
- **Modelo vazio** ("modelo não preenchido"): não acione plugin nem altere o status; registre o processo como pulado e avise que o modelo não foi preenchido na planilha.
- Siga o fluxo e as aprovações humanas do próprio plugin (inclusive a escolha do modelo institucional e a montagem autorizada). Não pule etapas de aprovação, auditoria nem checklist. Se o plugin parar para uma pergunta ou aprovação do usuário, aguarde a resposta antes de seguir; o processo continua "Em execução" e o próximo só começa depois que este for concluído.
- Trabalhe um processo por vez, nunca dois em paralelo.

## Processos pulados

Processo pulado é o que não pode ser minutado nesta execução por falta de modelo preenchido ou de plugin instalado. Ele fica com status "Pendente" na planilha, mas a skill o ignora pelo restante da execução para não ficar presa nele. Liste-os no resumo final para o usuário resolver.

## Atualização do status (coluna K)

- **Ao iniciar o processo:** "Em execução" (passo 6).
- **Ao finalizar a minuta:** grave "Concluído" na célula K da mesma linha, com `mcp__Google_Sheets__update_values`. Considera-se finalizada a minuta quando a contestação foi montada no Google Docs e o plugin deu a peça por concluída (conferência/auditoria e checklist feitos).
- **Se o trabalho for interrompido** (PJe indisponível, erro no plugin, pedido do usuário para parar, peça não finalizada): não marque "Concluído" e não passe ao próximo. Deixe "Em execução" e avise o usuário, ou devolva a "Pendente" se ele pedir.
- Se a coluna K tiver lista de opções (validação de dados), use exatamente o texto da opção equivalente; se não houver, use "Em execução" e "Concluído".
- Altere somente a célula K da linha em trabalho. Não mexa em outras colunas nem em outras linhas.

## Limites

- A skill grava na planilha somente a coluna K (Status da execução) da linha em trabalho, nas transições acima; não altera outras células nem tramita expediente. A análise dos autos no PJe e a elaboração da contestação acontecem apenas dentro do plugin acionado, conforme as regras dele.
- O filtro é sempre Status da execução = Pendente, na ordem da planilha. Não filtre por assessor, caixa nem manifestação, a menos que o usuário peça.
- Se a planilha não puder ser lida ou gravada (sem acesso ou conector indisponível), avise e não responda de memória nem prossiga sem marcar o status.