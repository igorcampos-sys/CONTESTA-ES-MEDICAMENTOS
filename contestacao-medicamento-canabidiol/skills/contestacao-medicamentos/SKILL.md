---
name: contestacao-medicamentos
description: Analisa autos e auxilia a elaboração e auditoria de contestações de medicamentos da CDSP/PGE-MT. Use para contestação de medicamentos, triagem, análise documental ou NATJus, enquadramento PCDT/SUS, seleção de modelo institucional, cálculos, preliminares, mérito, montagem autorizada e conferência final. Prioriza escolha fundamentada do modelo, aprovação humana e fidelidade aos tópicos institucionais.
---

> **Regra permanente de 09/12/2026 — NATJus e documentos dos autos: transcrever.** Aprovada pelo usuário; prevalece sobre qualquer orientação anterior em conflito. Trechos do NATJus (e do laudo e demais documentos dos autos) entram na peça **transcritos, em texto preto e sem grifo** (sem amarelo ou outra cor de destaque), **nunca como recorte, print ou imagem**. Onde estas instruções disserem recorte, captura, print, imagem ou grifo de documento dos autos, leia: transcrição em texto preto, sem grifo. Identificar o documento, ID e página; transcrever pergunta, resposta e continuação, mantendo as ressalvas que alterem o sentido; marcar supressões com [...]. A lista síntese "Percebe-se, pois, que o NatJus reforça…" deve corresponder às respostas transcritas. Não alcança as imagens que já integram o modelo e os tópicos institucionais, o bloco reservado ao humano nem o destaque do checklist interno.

Consulte o [guia de uso no Claude](references/USO_NO_CLAUDE.md) para verificar o acesso às fontes e ferramentas necessárias.

## Checklist do Minutador — atualização de 19/10/2026
Aplicar o [roteiro obrigatório](references/CHECKLIST_MINUTADOR.md) e os itens da fonte correspondentes a esta etapa. Registrar CONFERIDO, NÃO APLICÁVEL ou PENDENTE com evidência no dossiê. O roteiro concilia os novos acessos e o destino expresso com os controles institucionais existentes.


# Contestação Medicamentos

Apoiar a defesa do Estado de Mato Grosso com autos como fonte de fatos e modelos institucionais como fonte de texto e aparência. Não inventar dados, provas, consultas, modelos ou aprovação. Coordenar as doze habilidades deste plugin. Acionar seus roteiros sequencialmente conforme a etapa; não iniciar subagentes automaticamente.

## Fontes autorizadas
Aplicar [Fontes de trabalho](references/FONTES_DE_TRABALHO.md). Usar os documentos fornecidos, as ferramentas institucionais autorizadas e os sites oficiais indicados na skill para as conferências previstas, inclusive CMED, Anvisa, Conitec e PCDT quando pertinentes. É vedada a busca externa de jurisprudência ou outros fundamentos para criar teses, acrescentar argumentos ou modificar a estratégia institucional. Na contestação de canabidiol, preservar a preliminar de competência federal e os pedidos correlatos do modelo, conforme as correções aprovadas.

## Correções aprovadas
Ler e aplicar [correções aprovadas](references/CORRECOES_APROVADAS.md) em todas as etapas. Elas prevalecem sobre instruções antigas conflitantes. Aplicar a seção de 26/11/2026 sempre que houver inserção de prova documental dos autos ou de tópico institucional com imagens.

## Entrada única e ordem de leitura
1. Ler [regras gerais](references/REGRAS_GERAIS.md) e [padrão de montagem](references/PADRAO_DE_MONTAGEM.md).
2. Seguir o [fluxo operacional](references/FLUXO_OPERACIONAL.md) e o [contrato das etapas](references/CONTRATO_DE_ETAPAS.md); aproveitar autorização válida já dada.
3. Abrir somente os módulos pertinentes à etapa, conforme o mapa abaixo. Não repetir análises já válidas nem apresentar a execução rotineira ao usuário.

## Habilidades disponíveis
Esta habilidade realiza a coordenação e organiza o plano completo. Para pedidos pontuais, usar somente a habilidade correspondente e suas dependências. Não duplicar a execução de módulos já concluídos.

- [Triagem](../triar-medicamentos/SKILL.md): Identificar a demanda, o ato cabível, pedidos e prazos em processos de medicamentos, antes da análise ou montagem.
- [Análise documental](../analisar-documentos-medicamentos/SKILL.md): Examinar autos de medicamentos, inventariar provas e extrair fatos, receitas, laudos, IDs, páginas e lacunas documentais.
- [NATJus](../analisar-natjus-medicamentos/SKILL.md): Analisar integralmente a nota técnica individual e selecionar fundamentos e trechos para transcrição úteis à defesa do Estado.
- [Seleção de modelo](../selecionar-modelo-medicamentos/SKILL.md): Confrontar indicação e critérios SUS/PCDT e selecionar modelos e tópicos institucionais de contestação de medicamentos.
- [Cálculos](../calcular-custo-medicamentos/SKILL.md): Calcular consumo e custo anual de medicamentos com receita e CMED, separando competência, valor da causa e Juizado.
- [Preliminares](../analisar-preliminares-medicamentos/SKILL.md): Avaliar preliminares de contestações de medicamentos, inclusive competência, Juizado e valor da causa, com tópicos institucionais.
- [Mérito](../selecionar-merito-medicamentos/SKILL.md): Selecionar teses e tópicos de mérito para defesa do Estado em medicamentos, preservando textos fixos e provas do caso.
- [Montagem](../montar-contestacao-medicamentos/SKILL.md): Montar ou corrigir a contestação autorizada no mesmo Google Docs, preservando tópicos, formatação, recortes institucionais e tarjas cumulativas.
- [Checklist](../checklist-contestacao-medicamentos/SKILL.md): Inserir na primeira página da minuta montada o checklist de conferência dos tópicos inseridos e excluídos; retirar antes do protocolo.
- [Auditoria](../auditar-contestacao-medicamentos/SKILL.md): Conferir a contestação de medicamentos contra autos, modelos, cálculos e padrão visual, sem editar durante a auditoria.

## Mapa dos módulos
| Etapa | Roteiro | Apoio |
|---|---|---|
| Coordenação | [cdsp-coordenar](references/cdsp-coordenar.md) | [Dossiê Mestre](references/DOSSIE_MESTRE.md) |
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
- Entregar em Google Docs; preservar modelo-mestre e editar a mesma minuta nas correções. Não inserir relatório na contestação, salvo o checklist de conferência da primeira página, de uso interno e retirado antes do protocolo.
- Manter integralmente texto fixo, tópicos preservados, regras específicas e campos humanos autorizados. Não transformar exemplos em prova atual.
- Nas divergências, aplicar as orientações expressas do usuário e registrar limitações materiais separadamente, sem alterar silenciosamente a estratégia ou distorcer fatos.
- Regras específicas por assunto prevalecem sobre instruções gerais dos módulos. Não inferir autorização para protocolar, assinar ou enviar mensagens.
- Conferir texto e aparência; não declarar testes, acesso, salvamento ou prontidão para protocolo não comprovados.

## Coordenação do fluxo
Ler [roteiro de coordenação](references/cdsp-coordenar.md) para executar o fluxo completo; integrar resultados das habilidades, e, concluída a análise, encaminhar o plano diretamente à montagem, sem pedir aprovação prévia (02/12/2026).


## Orientações consolidadas do usuário
Aplicar as [orientações de 19/10/2026](references/ORIENTACOES_CONSOLIDADAS.md), especialmente nome original da petição no SPA, distinção idade/prioridade/Juizado, isolamento por processo, preservação reservada ao humano e verificação visual e de persistência. Não transportar fatos de casos anteriores.


## Correções específicas de canabidiol — 22/10/2026
Ler e aplicar obrigatoriamente as [correções aprovadas pelo usuário](references/CORRECOES_CANABIDIOL.md) antes de executar esta etapa em canabidiol. Elas prevalecem sobre instruções anteriores conflitantes, inclusive preservação dos tópicos de importação/TCLE, defesa cumulativa de fora do SUS, preliminares, entrelinhas 1,15 e aparência do modelo.

## Configuração da minuta — consolidação de 06/11/2026
Ler e aplicar a [configuração consolidada da minuta](references/CONFIGURACAO_MINUTA_CONSOLIDADA.md) nesta etapa. Preservar tópico objetivo e estilos efetivos da fonte; transcrever os trechos pertinentes do laudo, do NATJus e dos demais documentos dos autos nos pontos indicados, com ID, página e contexto, preservando os recortes institucionais; conferir a renderização e salvar na mesma minuta vinculada ao SPA. Registrar limitações de leitura no dossiê e confirmar a conferência efetivamente realizada. Dados do caso permanecem no dossiê.



## Correção vinculante — montagem sem aprovação prévia (02/12/2026)
Concluída a análise dos autos (triagem, documentos, NATJus, modelo, cálculos, preliminares e mérito), **não pedir aprovação para começar a minutar**: emitir a contestação diretamente, seguindo sempre à risca a habilidade de [Montagem](../montar-contestacao-medicamentos/SKILL.md) e suas referências, depois o [Checklist](../checklist-contestacao-medicamentos/SKILL.md) e a [Auditoria](../auditar-contestacao-medicamentos/SKILL.md). Prevalece sobre qualquer exigência anterior de "STATUS: AGUARDANDO APROVAÇÃO HUMANA". Permanecem: modelo efetivamente lido, bloqueio por pendência essencial, vedação de protocolar, assinar ou enviar, e revisão profissional.

## Lições de formatação e montagem — 09/12/2026
Ler e aplicar as [lições de formatação e montagem no Google Docs](references/LICOES_FORMATACAO_GOOGLE_DOCS_2026-12-09.md): ordem das operações da API (estilo de parágrafo antes do de texto), títulos em negrito explícito, cópia de tópicos do Drive com diff de estilos, parágrafos em branco antes de tabelas, conferência de idade/Juizado/valor da causa e verificação estrutural da formatação na auditoria. Prevalecem sobre orientações anteriores em conflito.
