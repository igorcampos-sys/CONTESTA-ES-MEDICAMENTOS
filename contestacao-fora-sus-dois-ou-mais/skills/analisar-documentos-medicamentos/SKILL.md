---
name: analisar-documentos-medicamentos
description: Examinar autos de medicamentos, inventariar provas e extrair fatos, receitas, laudos, IDs, páginas e lacunas documentais.
---

> **Regra permanente de 09/12/2026 — NATJus e documentos dos autos: transcrever.** Aprovada pelo usuário; prevalece sobre qualquer orientação anterior em conflito. Trechos do NATJus (e do laudo e demais documentos dos autos) entram na peça **transcritos, em texto preto e sem grifo** (sem amarelo ou outra cor de destaque), **nunca como recorte, print ou imagem**. Onde estas instruções disserem recorte, captura, print, imagem ou grifo de documento dos autos, leia: transcrição em texto preto, sem grifo. Identificar o documento, ID e página; transcrever pergunta, resposta e continuação, mantendo as ressalvas que alterem o sentido; marcar supressões com [...]. A lista síntese "Percebe-se, pois, que o NatJus reforça…" deve corresponder às respostas transcritas. Não alcança as imagens que já integram o modelo e os tópicos institucionais, o bloco reservado ao humano nem o destaque do checklist interno.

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

# Análise documental
Entrada: identificação e inventário inicial. Saída: seções 2–5 do dossiê. Não concluir classificação técnica apenas com alegação da inicial.

## Cobertura da leitura
Inventariar peças, anexos, volumes e documentos relacionados; registrar arquivo, ID real, data, páginas e estado de leitura. Ler o conjunto disponível do processo, com aprofundamento das peças decisivas; se volume ou acesso impuser leitura parcial, identificar explicitamente o que falta e seus impactos. Não considerar autos completos pela quantidade de páginas. Buscar origem, recurso ou cumprimento relacionado quando trouxerem fato/ordem relevante.

Extrair inicial, emendas, defesa anterior, pedidos, decisões inteiras, intimações, receitas, laudos, exames, notas técnicas, documentos SES/Município, protocolos, fornecimento e cumprimento. Preservar arquivos originais. Texto convertido precisa de cotejo visual de tabelas, unidades e trechos ilegíveis; OCR não é fonte autônoma.

## Base factual
Usar estados CONFIRMADO, ALEGADO, NÃO COMPROVADO, CONTRADITÓRIO e NÃO LOCALIZADO; adicionar modo de acesso: lido, parcial, ilegível, não disponibilizado, indisponível. Fonte e status são obrigatórios para afirmação decisiva. “Não localizado” só após busca descrita. Ausência na documentação parcial não prova inexistência.

Para cada objeto, atribuir identificador estável O01, O02 etc. Registrar medicamento pedido e prescrito, princípio ativo, forma, concentração, conteúdo da embalagem, dose por tomada, frequência, ciclos/pausas, duração, indicação, diagnóstico/CID, idade, peso/superfície quando necessários, documentos e divergências. Não converter mg em mL sem concentração nem gotas em mL sem fator comprovado. Não fundir duas indicações do mesmo fármaco.

Construir cronologia e confrontar pedido × receita × laudo × exames × NAT × decisão × resposta administrativa. Distinguir prescrição anterior e atual; não escolher silenciosamente a mais conveniente. Identificar quais fatos cada documento realmente comprova.

## Consultas complementares
SISREG: verificar pedido não medicamentoso e dados pertinentes; ausência de registro não prova inexistência de requerimento de medicamento em outro canal. SIGADOC: consultar referências administrativas localizadas para fornecimento/status; disponibilidade não é prova de entrega. Registrar data e origem de consultas.

Renda/patrimônio/plano: usar provas e consultas autorizadas disponíveis, distinguir beneficiário e representante, homônimos e datas. Não inferir riqueza por endereço ou atendimento particular, nem ausência de bens por consulta falha.

## Isolamento de exemplos
Nenhum fato de modelo, print institucional, caso anterior ou manual ilustrativo entra na base do caso. Não criar ID PJe para arquivo local: citar nome e página se ID ausente. Transmitir ao NATJus a nota efetiva dos autos e à seleção as lacunas determinantes, sem preencher conhecimento clínico ausente.


## Orientações consolidadas do usuário
Aplicar as [orientações de 19/10/2026](../contestacao-medicamentos/references/ORIENTACOES_CONSOLIDADAS.md), especialmente nome original da petição no SPA, distinção idade/prioridade/Juizado, isolamento por processo, preservação reservada ao humano e verificação visual e de persistência. Não transportar fatos de casos anteriores.

