---
name: triar-medicamentos
description: Identificar a demanda, o ato cabível, pedidos e prazos em processos de medicamentos, antes da análise ou montagem.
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

# Triagem
Entrada: autos ou CNJ com acesso, data de recebimento quando disponível. Saída: seção 1 do dossiê e status APTA, PENDENTE ou REDISTRIBUIÇÃO PROPOSTA. APTA autoriza a análise, não a montagem.

1. Ler inicial/emendas, decisão completa (fundamentação e dispositivo), expediente/intimação e documentos necessários à identificação. Não inferir ato pela etiqueta da tarefa. Confirmar autor, beneficiário, representante, réus, órgão, comarca, classe, rito, fase, distribuição, origem/recurso e último ato.
2. Enumerar **todos** os pedidos, cada medicamento/indicação e pedidos não medicamentosos. Não excluir consultas, exames, home care, terapias, indenização, ressarcimento ou pedidos genéricos.
3. Verificar se já houve contestação, sentença, cumprimento ou satisfação do objeto. Não elaborar peça redundante nem inferir perda do objeto de mero agendamento ou notícia incompleta.
4. Aplicar absorção do manual P0150–P0172: medicamento prevalece para distribuição interna; depois terapias; home care/energia; internação compulsória; TFD; fora do SUS. A absorção define setor, não modelo, competência judicial ou regime de todos os pedidos.
5. Demanda alheia: prazo interno de redistribuição de dois dias úteis, condicionado à data de recebimento/calendário. Se esgotado, registrar orientação do manual de responsabilidade pela minuta e necessidade de orientação do setor competente, sem declarar redistribuição efetuada.
6. Prazos: registrar ato, tipo de comunicação, disponibilização/publicação/ciência, marco inicial aplicável, prazo fixado, regra legal, dias úteis/corridos, feriados/suspensões e fonte do calendário. Sem isso, `PRAZO NÃO CONFIRMADO`; alertar urgência, não criar data segura aparente.
7. Manual P0175–P0177 reserva tese de 30 dias no Juizado/Infância para última hipótese de prazo esgotado. Não utilizá-la como calendário normal nem aplicar prazo em dobro indistintamente. Conferir regra do rito e ordem judicial.
8. Listar pesquisas necessárias. Pode indicar famílias candidatas como hipótese, mas não recomendar modelo definitivo antes da análise técnica. Identificar risco de outra peça urgente para decisão humana, sem redigi-la automaticamente.


## Orientações consolidadas do usuário
Aplicar as [orientações de 19/10/2026](../contestacao-medicamentos/references/ORIENTACOES_CONSOLIDADAS.md), especialmente nome original da petição no SPA, distinção idade/prioridade/Juizado, isolamento por processo, preservação reservada ao humano e verificação visual e de persistência. Não transportar fatos de casos anteriores.

