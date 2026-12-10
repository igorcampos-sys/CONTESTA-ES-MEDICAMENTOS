---
name: analisar-preliminares-medicamentos
description: Avaliar preliminares de contestações de medicamentos, inclusive competência, Juizado e valor da causa, com tópicos institucionais.
---

Consulte o [guia de uso no Claude](../contestacao-medicamentos/references/USO_NO_CLAUDE.md) para verificar o acesso às fontes e ferramentas necessárias.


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

# Preliminares e questões processuais
Entrada: documentos, enquadramento e cálculos pertinentes. Ler `../contestacao-medicamentos/references/PRELIMINARES.md`, manual e catálogo. Saída: seção 10 do dossiê; uma linha por hipótese, inclusive descartadas.

Estados: CABÍVEL (fato e direito conferidos), NÃO CABÍVEL (razão registrada) e PENDENTE (lacuna especificada). Acrescentar natureza: preliminar, mérito, prova, adequação do pedido ou providência acessória. Checklist não transforma tudo em preliminar.

Colunas: hipótese | objeto | estado | fato/ID/página | pressuposto jurídico/fonte atual | exceção | diligência | título/link do tópico lido e versão | consequência/pedido. Modelo indisponível não muda cabimento para não cabível; bloqueia sua inserção.

Verificar todas as 13 hipóteses de origem: litispendência/coisa julgada; 210 salários mínimos; 1A/estratégico/compra centralizada; plano; idade/Juizado; domicílio; requerimento/negativa; laudo/documentos indispensáveis; tutela sem nota técnica; justiça gratuita; indenização; pedido genérico; possível óbito. Acrescentar sigilo, pessoa indígena/fluxo específico, inclusão/direcionamento municipal, ressarcimento privado e adequação territorial/local quando pertinentes. Detalhes e ressalvas no roteiro compartilhado.

## Juizado
Verificar valor processual, salário mínimo no marco adequado, limite inclusivo de 60 SM, parcelas e cumulação, idade, MP, natureza individual/coletiva, órgão/rito e atos locais. Manual P0179–P0187 traz exclusão operacional de menores e MP, mas admite tópico específico para MP em defesa individual: registrar a distinção, conferir fonte atual e submeter divergência concreta à revisão, sem automatizar remessa pelo valor.

Idoso não é menor/incapaz por ser idoso. Competência territorial, infância e fazendária são perguntas distintas. Conferir NJDSP e 1ª Vara de Várzea Grande com ato vigente. No mesmo órgão, pode ser necessária adequação do rito, não remessa física.

Abrir documento institucional de comarcas e copiar apenas trecho exato pertinente; preservar os recortes institucionais previstos e transcrever apenas os trechos comprobatórios que vierem dos autos. Se impugnação ainda não decidida, pedido de adequação do rito deve ser condicional, nunca declarar valor judicialmente reduzido. Não fixar salários mínimos de 2025/2026 permanentemente na skill.

## Integração
Reutilizar memória numérica da skill de cálculos e classificação da seleção; se detectar erro, devolver ao responsável. Não recalcular com outra alíquota silenciosamente. Conferir modulação e marcos de ajuizamento dos precedentes nas fontes documentais autorizadas antes da conclusão. Agrupar argumentos de competência sem pedidos contraditórios; eventual pedido subsidiário exige ordem explícita.
Não redigir ou inserir tópico nesta etapa. Entregar plano à coordenadora, que o integra ao plano final e segue à montagem sem aprovação prévia (02/12/2026).

## Pessoa idosa no Juizado
Verificar idade da parte e competência pelo valor. Sendo pertinente, incluir o tópico específico de possibilidade da pessoa idosa no Juizado da Fazenda Pública, além do tópico geral do limite de 60 salários-mínimos. Ler a fonte exata indicada no PADRAO_DE_MONTAGEM; não duplicar se a versão revisada pelo usuário já o contém.


## Orientações consolidadas do usuário
Aplicar as [orientações de 19/10/2026](../contestacao-medicamentos/references/ORIENTACOES_CONSOLIDADAS.md), especialmente nome original da petição no SPA, distinção idade/prioridade/Juizado, isolamento por processo, preservação reservada ao humano e verificação visual e de persistência. Não transportar fatos de casos anteriores.

