---
name: contestacao-medicamentos
description: Analisa autos e auxilia a elaboração e auditoria de contestações de medicamentos da CDSP/PGE-MT. Use para contestação de medicamentos, triagem, análise documental ou NATJus, enquadramento PCDT/SUS, seleção de modelo institucional, cálculos, preliminares, mérito, montagem autorizada e conferência final. Prioriza escolha fundamentada do modelo, aprovação humana e fidelidade aos tópicos institucionais.
---

> **Regra permanente de 09/12/2026 — NATJus e documentos dos autos: transcrever.** Aprovada pelo usuário; prevalece sobre qualquer orientação anterior em conflito. Trechos do NATJus (e do laudo e demais documentos dos autos) entram na peça **transcritos, em texto preto e sem grifo** (sem amarelo ou outra cor de destaque), **nunca como recorte, print ou imagem**. Onde estas instruções disserem recorte, captura, print, imagem ou grifo de documento dos autos, leia: transcrição em texto preto, sem grifo. Identificar o documento, ID e página; transcrever pergunta, resposta e continuação, mantendo as ressalvas que alterem o sentido; marcar supressões com [...]. A lista síntese "Percebe-se, pois, que o NatJus reforça…" deve corresponder às respostas transcritas. Não alcança as imagens que já integram o modelo e os tópicos institucionais, o bloco reservado ao humano nem o destaque do checklist interno.

Consulte o [guia de uso no Claude](references/USO_NO_CLAUDE.md) para verificar o acesso às fontes e ferramentas necessárias.


## Uso no ChatGPT pelo navegador

Esta edição inclui as habilidades e referências. A ponte local de triagem do SPA e o editor vinculado ao Windows dependem do ambiente original. Execute etapas integradas somente se o conector institucional já autorizado para a etapa estiver disponível no chat e fornecer as operações exigidas pelo fluxo. Para o PJe, mantenha a exigência do conector pje-cdsp indicado nesta habilidade. Se uma integração estiver indisponível, indique a etapa afetada no chat e prossiga com a análise documental que a habilidade permite a partir dos arquivos fornecidos. Preserve as aprovações e os limites de execução do fluxo original.


## Orientações permanentes de 18/11/2026

Aplicar [as orientações de revisão dos tópicos e do NATJus](references/REVISAO_TOPICOS_E_NATJUS.md) nas etapas pertinentes. Elas prevalecem sobre instruções anteriores incompatíveis dentro deste plugin.


Nas ações com dois ou mais medicamentos, aplicar [montagem institucional para múltiplos medicamentos](references/MULTIPLOS_MEDICAMENTOS_MONTAGEM.md) na seleção, montagem e auditoria.

## Prioridade expressa da usuária — automação e modelo original (09/11/2026)

Executar um processo indicado por vez. Preservar a formatação do modelo e dos tópicos originais: fonte, tamanho, espaçamento, recuos, alinhamentos e estilos. Não aplicar padronização numérica própria, mesmo se uma referência antiga indicar medidas gerais. Adaptar campos mantendo os runs e estilos nativos; tópicos prontos conservam os estilos da origem. Não inserir notas editoriais, justificativas ou pendências no corpo; informá-las no chat e no dossiê. Essas orientações expressas prevalecem sobre instruções antigas conflitantes. Financeiro continua reservado ao humano; não assinar, protocolar ou tramitar.

## Automação solicitada pela usuária

Quando o pedido for automatizar a elaboração e o salvamento de um processo indicado, usar [a rotina automatizada do SPA](../spa-contestacao-medicamentos/references/FLUXO_AUTOMATICO.md). Executar as etapas rotineiras sem pedir cliques manuais, preservando a aprovação do plano jurídico exigida neste fluxo e reaproveitando a que já for válida. Não iniciar processamento da caixa inteira nem agendamento. Solicitação de configurar a rotina não é ordem para alterar um processo.

## Conexão PJe — orientação da usuária em 09/11/2026
Sempre que a elaboração, triagem, análise, revisão ou auditoria de uma contestação exigir acesso a um processo judicial ou aos seus autos, usar o MCP PJe CDSP (pje-cdsp) como fonte processual, inclusive para localizar documentos e ler páginas em imagem. Esta é uma regra das habilidades do plugin de contestações; não exige nem autoriza alterar o servidor MCP PJe. Antes de solicitar documentos ou IDs à usuária, usar as ferramentas pertinentes de consulta, listagem e leitura desse MCP, reaproveitando os resultados já obtidos. Persistindo uma falha, registrar a limitação concreta e continuar as tarefas independentes, sem presumir ausência de prova.

Para qualquer consulta ou leitura do PJe, utilizar exclusivamente o MCP configurado como pje-cdsp, no endpoint https://pje-mcp-worker-tjmt.joaooliveira.workers.dev/mcp/individual .
Esta regra prevalece sobre referências históricas a outros conectores PJe/MNI. Se as ferramentas desse servidor não estiverem disponíveis ou o acesso falhar, registrar a pendência; não recorrer automaticamente a outro MCP, navegador ou autos do SPA como substituto de consulta ao PJe.
A conexão triagem permanece destinada ao SPA; Google Drive permanece destinado ao acervo. Não ampliar autorizações de edição, assinatura, protocolo ou envio.
## Checklist do Minutador — atualização de 19/10/2026
Aplicar o [roteiro obrigatório](references/CHECKLIST_MINUTADOR.md) e os itens da fonte correspondentes a esta etapa. Registrar CONFERIDO, NÃO APLICÁVEL ou PENDENTE com evidência no dossiê. O roteiro concilia os novos acessos e o destino expresso com os controles institucionais existentes.


# Contestação Medicamentos

Apoiar a defesa do Estado de Mato Grosso com autos como fonte de fatos e modelos institucionais como fonte de texto e aparência. Não inventar dados, provas, consultas, modelos ou aprovação. Coordenar as habilidades deste plugin. Acionar seus roteiros sequencialmente conforme a etapa; não iniciar subagentes automaticamente.

## Fontes autorizadas
Aplicar obrigatoriamente [Fontes de trabalho](references/FONTES_DE_TRABALHO.md): usar autos, NAT do processo, RENAME, REMUME, RESME, modelos, manual e referências nele previstas. Consultar sites oficiais pertinentes previstos nas skills, inclusive CMED, conforme a orientação atualizada. Evitar portais alheios e pesquisas desnecessárias como Jusbrasil. Manter consultas documentais ao PJe e ao acervo Drive/SPA.

## Correções aprovadas
Ler e aplicar [correções aprovadas](references/CORRECOES_APROVADAS.md) em todas as etapas. Elas prevalecem sobre instruções antigas conflitantes. Aplicar a seção de 26/11/2026 sempre que houver inserção de prova documental dos autos ou de tópico institucional com imagens.

## Entrada única e ordem de leitura
1. Ler [regras gerais](references/REGRAS_GERAIS.md) e [padrão de montagem](references/PADRAO_DE_MONTAGEM.md).
2. Seguir o [fluxo operacional](references/FLUXO_OPERACIONAL.md) e o [contrato das etapas](references/CONTRATO_DE_ETAPAS.md); aproveitar autorização válida já dada.
3. Abrir somente os módulos pertinentes à etapa, conforme o mapa abaixo. Não repetir análises já válidas nem apresentar a execução rotineira ao usuário.

## Primeiro passo — acesso à caixa do SPA
No fluxo completo iniciado pela caixa do SPA, começar pela habilidade [SPA Contestação Medicamentos](../spa-contestacao-medicamentos/SKILL.md), antes da Triagem. Usá-la para acessar a caixa, localizar o cartão elegível e confirmar CNJ e expediente no escopo solicitado. Depois, seguir Triagem e os módulos abaixo, sem reiniciar a Coordenação nem repetir etapas já concluídas. A abertura do editor, a aplicação do modelo e a montagem previstas no roteiro SPA pertencem às etapas posteriores correspondentes, respeitando a aprovação válida do modelo e do plano. Se o pedido pontual já trouxer os autos ou o processo identificado e não exigir a caixa, não impor navegação desnecessária no SPA.

## Habilidades disponíveis
Esta habilidade realiza a coordenação e organiza o plano completo. Para pedidos pontuais, usar somente a habilidade correspondente e suas dependências. Não duplicar a execução de módulos já concluídos.

- [SPA Contestação Medicamentos](../spa-contestacao-medicamentos/SKILL.md): Primeiro passo do fluxo pela caixa do SPA PGE-MT; acessar a caixa, localizar processos designados com manifestação sugerida Contestação e confirmar o processo e expediente antes da Triagem.
- [Triagem](../triar-medicamentos/SKILL.md): Identificar a demanda, o ato cabível, pedidos e prazos em processos de medicamentos, antes da análise ou montagem.
- [Análise documental](../analisar-documentos-medicamentos/SKILL.md): Examinar autos de medicamentos, inventariar provas e extrair fatos, receitas, laudos, IDs, páginas e lacunas documentais.
- [NATJus](../analisar-natjus-medicamentos/SKILL.md): Analisar integralmente a nota técnica individual e selecionar fundamentos e trechos para transcrição úteis à defesa do Estado.
- [Seleção de modelo](../selecionar-modelo-medicamentos/SKILL.md): Confrontar indicação e critérios SUS/PCDT e selecionar modelos e tópicos institucionais de contestação de medicamentos.
- [Cálculos](../calcular-custo-medicamentos/SKILL.md): Calcular consumo e custo anual de medicamentos com receita e CMED, separando competência, valor da causa e Juizado.
- [Preliminares](../analisar-preliminares-medicamentos/SKILL.md): Avaliar preliminares de contestações de medicamentos, inclusive competência, Juizado e valor da causa, com tópicos institucionais.
- [Mérito](../selecionar-merito-medicamentos/SKILL.md): Selecionar teses e tópicos de mérito para defesa do Estado em medicamentos, preservando textos fixos e provas do caso.
- [Montagem](../montar-contestacao-medicamentos/SKILL.md): Montar ou corrigir a contestação autorizada no mesmo Google Docs, preservando tópicos, formatação, recortes institucionais e tarjas cumulativas.
- [Checklist](../checklist-contestacao-medicamentos/SKILL.md): Inserir na primeira página da minuta montada o checklist de conferência dos tópicos inseridos e excluídos, por medicamento quando houver mais de um; retirar antes do protocolo.
- [Auditoria](../auditar-contestacao-medicamentos/SKILL.md): Conferir a contestação de medicamentos contra autos, modelos, cálculos e padrão visual, sem editar durante a auditoria.

## Mapa dos módulos
| Etapa | Roteiro | Apoio |
|---|---|---|
| Coordenação | [cdsp-coordenar](references/cdsp-coordenar.md) | [Dossiê Mestre](references/DOSSIE_MESTRE.md) |
| Acesso ao SPA — primeiro passo operacional | [SPA Contestação Medicamentos](../spa-contestacao-medicamentos/SKILL.md) | Caixa SPA, cartão, CNJ e expediente |
| Triagem | [cdsp-triagem](references/cdsp-triagem.md) | Autos/PJe e expediente |
| Documentos | [cdsp-documentos](references/cdsp-documentos.md) | Inventário de provas por CNJ |
| NATJus | [cdsp-natjus](references/cdsp-natjus.md) | Nota efetiva integral |
| Modelo | [cdsp-selecionar-modelo](references/cdsp-selecionar-modelo.md) | [Enquadramento](references/ENQUADRAMENTO.md), [catálogo](references/CATALOGO_FONTES.md), [inventário](references/INVENTARIO_CONTESTACOES.md) |
| Cálculos | [cdsp-calculos](references/cdsp-calculos.md) | [Critérios](references/CALCULOS.md) e scripts existentes |
| Preliminares | [cdsp-preliminares](references/cdsp-preliminares.md) | [Checklist](references/PRELIMINARES.md), [Juizado 03](references/JUIZADO_MODELO_03.md) |
| Mérito | [cdsp-merito](references/cdsp-merito.md) | [Cannabis](references/CANNABIS.md), [subjetivos/financeiro](references/REQUISITOS_SUBJETIVOS.md) |
| Montagem | [cdsp-montar](references/cdsp-montar.md) | [Entrega](references/ENTREGA_E_CONTINUIDADE.md), [imagens](references/MONTAGEM_E_IMAGENS.md), [formatação](references/FORMATACAO_APROVADA.md) |
| Checklist | [Checklist](../checklist-contestacao-medicamentos/SKILL.md) | Minuta salva, plano e mapa M/A/E/S/N |
| Auditoria | [cdsp-auditar](references/cdsp-auditar.md) | [Checklist final](references/AUDITORIA.md) |

## Controles obrigatórios
- Sem modelo efetivamente lido, não montar peça genérica. Inventário e catálogo são localizadores, nunca prova de leitura.
- Usar [índice do manual](references/INDICE_MANUAL.md) e passagens pertinentes do manual; não carregar todo o acervo sem necessidade.
- Entregar em Google Docs; preservar modelo-mestre e editar a mesma minuta nas correções. Não inserir relatório na contestação, salvo o [checklist da primeira página](references/CORRECOES_APROVADAS.md#checklist-de-conferência-na-primeira-página--30112026).
- Manter integralmente texto fixo, tópicos preservados, regras específicas e campos humanos autorizados. Não transformar exemplos em prova atual.
- Nas divergências, aplicar as orientações expressas do usuário e registrar limitações materiais separadamente, sem alterar silenciosamente a estratégia ou distorcer fatos.
- Regras específicas por assunto prevalecem sobre instruções gerais dos módulos. Não inferir autorização para protocolar, assinar ou enviar mensagens.
- Conferir texto e aparência; não declarar testes, acesso, salvamento ou prontidão para protocolo não comprovados.

## Coordenação do fluxo
Ler [roteiro de coordenação](references/cdsp-coordenar.md) para executar o fluxo completo; integrar resultados das habilidades, e, concluída a análise, encaminhar o plano diretamente à montagem, sem pedir aprovação prévia (02/12/2026).


## Orientações consolidadas do usuário
Aplicar as [orientações de 19/10/2026](references/ORIENTACOES_CONSOLIDADAS.md), especialmente nome original da petição no SPA, distinção idade/prioridade/Juizado, isolamento por processo, preservação reservada ao humano e verificação visual e de persistência. Não transportar fatos de casos anteriores.



## Correção vinculante — montagem sem aprovação prévia (02/12/2026)
Concluída a análise dos autos (triagem, documentos, NATJus, modelo, cálculos, preliminares e mérito), **não pedir aprovação para começar a minutar**: emitir a contestação diretamente, seguindo sempre à risca a habilidade de [Montagem](../montar-contestacao-medicamentos/SKILL.md) e suas referências, depois o [Checklist](../checklist-contestacao-medicamentos/SKILL.md) e a [Auditoria](../auditar-contestacao-medicamentos/SKILL.md). Prevalece sobre qualquer exigência anterior de "STATUS: AGUARDANDO APROVAÇÃO HUMANA". Permanecem: modelo efetivamente lido, bloqueio por pendência essencial, vedação de protocolar, assinar ou enviar, e revisão profissional.
