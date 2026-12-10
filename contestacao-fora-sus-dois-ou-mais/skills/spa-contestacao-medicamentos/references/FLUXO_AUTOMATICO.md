# Rotina assistida por processo — 09/11/2026

Usar quando a usuária pedir para automatizar/elaborar e salvar contestação no SPA. Entrada: um CNJ ou um processo inequivocamente indicado. Não percorrer nem executar toda a caixa. Não é tarefa agendada, serviço em segundo plano ou autorização para outros processos.

## Comando e alcance

Exemplo: **“Automatize a contestação do processo [CNJ] e salve no SPA.”**

Coordenar as ferramentas existentes até a minuta salva; não pedir à usuária que execute os cliques rotineiros. Não pedir aprovação prévia do modelo e do plano para minutar (02/12/2026): concluída a análise, montar diretamente, seguindo à risca a habilidade de montagem; parar apenas diante de pendência essencial. A autorização limitada de um teste anterior não se aplica automaticamente a outro caso. O pedido de automatização, sozinho, não autoriza alterar minutas existentes, protocolar, assinar, tramitar ou enviar mensagens.

## Estado persistente e retomada

Usar `work/<CNJ>/DOSSIE_MESTRE.md` e `work/<CNJ>/estado.json`, sem misturar casos. Registrar em cada conclusão: estado, data, evidência, limites, próxima ação, identidade do caso e revisão do documento. Nunca guardar credenciais, cookies ou tokens de lote no dossiê. Campos do estado:

```json
{
  "cnj": "",
  "processoId": "",
  "expedienteId": "",
  "etapa": "IDENTIFICAR",
  "modelo": {"nome": "", "id": "", "revisao": ""},
  "documento": {"id": "", "tabId": "", "revisao": ""},
  "aprovacao": {"texto": "", "plano": "", "alcance": ""},
  "conferencias": {},
  "pendencias": [],
  "proxima_acao": ""
}
```

Antes de repetir mutação, verificar se o resultado já existe: mesma cópia Docs, rascunho, modelo aplicado ou PDF atualizado. Não reaplicar modelo, criar nova minuta ou repetir Salvar passo quando a primeira chamada ainda estiver processando. Retomar da evidência válida; nova receita/decisão invalida apenas etapas dependentes.

## Etapas e evidências

| Etapa | Ação | Evidência necessária para avançar |
|---|---|---|
| IDENTIFICAR | Localizar processo indicado no SPA e confirmar manifestação/ato | CNJ, processoId, expedienteId, escopo e minuta existente |
| AUTOS | Consultar exclusivamente MCP PJe CDSP; listar documentos; ler inicial, laudos, receitas, LME, decisões, expediente e NAT pertinentes | Inventário com ID/página, leitura direta versus relato, lacunas e fase real |
| ENQUADRAR | Conferir indicação, dose, idade, bula/SUS/PCDT, CONITEC e fontes oficiais pertinentes | Matriz medicamento × indicação × regime, sem confundir apresentações |
| ACERVO | Buscar e ler modelo-base **e tópicos objetivos específicos** no Drive/acervo autorizado | IDs, nomes, revisões e indicação clínica compatível; procura documentada quando não houver tópico |
| PLANEJAR | Integrar NAT, cálculos CMED, preliminares, mérito, variáveis e imagens | Plano concreto e aprovação humana válida quando exigida, sem transformar lacuna em ausência |
| VINCULAR | Abrir a elaboração ou a edição da minuta existente no SPA | Tipo Contestação, nome original do modelo, ID Docs efetivamente vinculado |
| MONTAR | Editar a mesma cópia com revisão controlada e estilos nativos | Texto fixo, estilos, tabelas, imagens e financeiro preservados; provas com proveniência |
| CHECKLIST | Executar a habilidade [Checklist](../../checklist-contestacao-medicamentos/SKILL.md) na mesma minuta | Checklist na primeira página, conferido contra a peça salva |
| CONFERIR | Auditar conteúdo e aparência; exportar PDF só para conferência interna | Diferenças justificadas, páginas renderizadas legíveis, sem fontes/recuos/espaçamentos próprios |
| SALVAR | Acionar exclusivamente Salvar passo no mesmo formulário | Processamento concluído e PDF atualizado no andamento |
| VERIFICAR | Baixar/abrir o PDF efetivamente armazenado no SPA e comparar com a revisão conferida | Identidade, páginas, texto, imagens, integridade e registro no dossiê |

Na falta de autorização necessária, manter o estado PLANEJAR com trabalho independente concluído. Documento indispensável inacessível impede conclusão jurídica dependente; não impedir tarefas independentes. Teste limitado exige autorização expressa, lacunas no chat e nunca certificação de peça final.

## Ferramentas e recuperação

- Descobrir os esquemas atuais; não reutilizar parâmetros supostos. SPA: `spa_preparar_contestacao`, `spa_inspecionar_minuta`, `spa_salvar_minuta` e ferramentas de navegação disponíveis. PJe: consulta, listagem e leituras do `pje-cdsp`. Acervo/Docs: Google Drive. Não alterar os servidores, extensões ou permissões para executar a rotina.
- A preparação do SPA pode reunir os cliques usuais. Usar `autorizarAplicacao=true` só com autorização válida. Conferir a aplicação pelo documento vinculado e nome exato; clique ou painel antigo não provam sucesso.
- Se ferramenta falhar por carregamento/elemento ausente, conferir estado e tentar uma recuperação fundamentada. Se retornar os mesmos documentos sem inicial, não repetir consulta idêntica indefinidamente: usar listagem/ID, trecho ou imagem pertinentes oferecidos pelo mesmo MCP e registrar cobertura real. Não recorrer aos autos SPA/navegador em substituição ao PJe.
- Se o conector SPA não expuser a ação, usar o Chrome autenticado por CUA dentro do escopo autorizado, conforme `operacao-local.md`. Não contornar recusa de segurança ou comando fora do escopo. A alternativa é navegação normal disponível, nunca alteração clandestina do conector.
- Painel SPA desatualizado: abrir a página do processo corretamente identificado, inspecionar a elaboração e localizar a cópia efetiva antes de editar. Não pressupor que um documento vazio antigo continua vinculado.
- Minuta existente: **Andamentos → Minuta elaborada → Ações → Visualizar e editar minuta**. Conferir o ID e editar a mesma cópia. Não usar Salvar modelo, Deletar passo, envio para revisão ou próximos passos de tramitação.

## Preservação da formatação — requisito da usuária

O modelo existente é a referência, sem padronização própria. Não aplicar regras numéricas genéricas de fonte, corpo, citações, espaçamento ou recuos sobre o original. Essa regra prevalece sobre referências antigas com tamanhos fixos. Não converter a peça em texto puro nem remontá-la para uniformizar aparência.

1. Ler e guardar a estrutura nativa antes da edição: tabs, parágrafos, runs, estilos nomeados, seções, tabelas/células, imagens, cabeçalhos e rodapés. Registrar revisão; modelo-mestre permanece somente leitura.
2. Substituir campos pontualmente nos runs e limites corretos, sem reconstruir o parágrafo para trocar uma variável. Calcular índices UTF-16 e usar `requiredRevisionId` para falhar em edição concorrente.
3. Tópico pronto: conservar texto e estilos do respectivo original, incluindo propriedades herdadas de estilos nomeados. Não copiar apenas texto nem presumir que o estilo do destino é equivalente.
4. Trechos casuísticos autorizados herdam os estilos do bloco institucional correspondente. Não criar tamanhos próprios para legendas ou aplicar espaçamento/recuo global. Preservar dimensão e proporção das imagens e propriedades de tabelas.
5. Conferir antes/depois: texto fixo dos blocos mantidos, formatação por run e parágrafo, listas, tabelas, imagens, margens e financeiro. Uma comparação só do texto não certifica formatação. Corrigir apenas diferenças introduzidas pela montagem, usando a fonte nativa exata.
6. O financeiro permanece integral e reservado. Não inserir notas editoriais, pendências ou justificativas no corpo; comunicar no chat e registrar no dossiê. O checklist da primeira página é a exceção autorizada; ao concluir, informar que o PDF salvo pode contê-lo e precisa ser atualizado depois da retirada, antes do protocolo. Correções expressas de cores/campos continuam restritas ao escopo autorizado, sem uniformização tipográfica.

## Provas e seleção

- Buscar tópico objetivo pela indicação clínica concreta; tópicos do mesmo medicamento para outra doença não são intercambiáveis.
- Ler o NAT integral e representar tanto fundamentos favoráveis à defesa quanto ressalvas/desfavoráveis. Matriz: transcrição/ID/página → conteúdo → item institucional da síntese; conferir nos dois sentidos.
- Transcrever os trechos pertinentes do laudo e do NAT dos autos, com ID e página, preservando o contexto. Conferir os recortes institucionais previstos nos modelos e tópicos escolhidos.
- Não afirmar inexistência de estudos quando o NAT reconhece evidências; ausência no SUS não demonstra alternativa equivalente. Arquivo inacessível não prova ausência de LME, requerimento ou laudo.
- Sem prova para cálculo, preliminar ou tese casuística, registrar a limitação, não preencher por aproximação nem copiar fatos da contestação anterior.

## Verificação do PDF persistido

`scripts/verificar_pdf_spa.py` compara a exportação interna revisada com o PDF baixado do SPA. Igualdade binária prova que são o mesmo arquivo; igualdade de texto/páginas com bytes diferentes **não prova** aparência idêntica e exige inspeção visual adicional. Falha de comparação impede anunciar persistência da revisão. O script não navega, não edita e não certifica correção jurídica.

Exemplo:

```text
python scripts/verificar_pdf_spa.py --revisado <pdf-revisado> --spa <pdf-baixado-do-SPA> --cnj <CNJ> --relatorio work/<CNJ>/verificacao-pdf.json
```

Ao terminar: informar o que foi efetivamente salvo e pendências concretas, citar a mesma minuta editável e distinguir minuta para revisão de peça pronta. Não gerar Word/ZIP nem entregar PDF por iniciativa própria. Não iniciar agendamento sem pedido de periodicidade. Não acessar nem alterar processo durante a configuração desta rotina.
