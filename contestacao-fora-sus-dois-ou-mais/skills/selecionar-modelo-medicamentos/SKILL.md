---
name: selecionar-modelo-medicamentos
description: Confrontar indicação e critérios SUS/PCDT e selecionar modelos e tópicos institucionais de contestação de medicamentos.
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

# Seleção do modelo — prioridade principal
Entrada: base documental, análise NAT ou ausência declarada. Ler `../contestacao-medicamentos/references/ENQUADRAMENTO.md`, `../contestacao-medicamentos/references/CATALOGO_FONTES.md` e manual nas passagens indicadas. Saída: seções 7–8 do dossiê, matriz por objeto e registro dos modelos candidatos; não redigir peça.

## Regra de precedência do inventário
O inventário incorporado ao final desta skill é a fonte institucional prioritária para os **nomes exatos dos modelos de contestação, seus links e critérios de diferenciação**. Seus links devem ser preservados e utilizados exatamente como constam no inventário.
- Sempre abrir o modelo pelo link exato do inventário e ler o documento efetivo antes de recomendá-lo ou montá-lo.
- O inventário localiza o modelo; não substitui a leitura integral do modelo, de suas notas de uso, imagens, blocos condicionais e pedidos.
- Se outro catálogo ou referência interna trouxer nome ou link diferente para um dos 12 modelos, prevalece este inventário para identificação e localização do arquivo, sem alterar silenciosamente o conteúdo jurídico do modelo.
- Não usar uma contestação pronta de caso concreto como substituto do modelo institucional indicado no inventário.
- Havendo pedido cumulativo ou hipótese não coberta literalmente pelo inventário, aplicar o enquadramento e as regras institucionais, registrar a composição proposta no plano e seguir à montagem sem aprovação prévia (02/12/2026).

## Conferência documental primeiro
1. Identificar para cada objeto: princípio ativo/DCB, produto, apresentação, indicação, CID, estágio, faixa etária e linha terapêutica. Conferir informações de registro ANVISA e bula nos documentos disponíveis; distinguir registro, autorização sanitária, importação individual e uso fora da bula.
2. Localizar política efetivamente aplicável: PCDT/DDT, RENAME, RESME, REMUME, fluxos oncológicos ou específicos. Ler as listas e fontes documentais disponíveis, registrar edição/portaria/data/seção/trecho e correspondência clínica. Não depender de rótulo de interface fixo como “DCB (631)”.
3. Produzir confronto **critério do protocolo | evidência dos autos | atende/não atende/não comprovado/não aplicável | fonte**: diagnóstico, CID, inclusão/exclusão, gravidade/estágio, linha, tratamentos prévios, idade, dose e demais requisitos relevantes. Não confundir ausência de exame com prova de não preenchimento clínico.
4. Se descumprimento relevante comprovado para o PCDT aplicável: recomendar família **CONTESTAÇÃO FORA DO SUS**, mesmo listado para outra indicação. Registrar critério determinante e fonte. Não usar “fora do PCDT” como título de modelo autônomo.
5. Se coberto e critérios atendidos: confirmar componente/grupo para aquela apresentação/indicação. Mapear responsabilidade de aquisição, financiamento e dispensação separadamente; modelo básico/1B/2, 1A/estratégico ou oncológico conforme acervo lido. Não reutilizar grupo de indicação distinta.
6. Se critérios não comprovados, fonte inacessível, conflito NAT/protocolo ou nenhuma política identificável: enquadramento PENDENTE, com candidatos condicionais. Não resolver por confiança subjetiva nem pedir aprovação para “adivinhar”.
7. CONITEC: conferir tecnologia/indicação, população, recomendação, decisão e datas com base no NAT e nos relatórios disponibilizados nos autos ou acervo previsto no manual. Não exigir checagem independente em site nem criar essa pendência quando houver informação documental suficiente. Não confundir recomendação com decisão ou contraindicação clínica.

## Pesquisa do acervo
8. Partir do modelo indicado pelo inventário abaixo e abrir seu link exato no Drive. Para tópicos customizados, consultar também a planilha institucional por medicamento + doença/indicação + população e abrir o documento vinculado à linha. Nome ou resultado de busca não substituem o documento efetivo.
9. Ler o modelo completo, inclusive notas de uso, pedidos, imagens e blocos condicionais. Catalogar título exato, URL/ID, versão/data, leitura completa/parcial e adequação de cada candidato.
10. Estados de acesso: LOCALIZADO E LIDO; LOCALIZADO NÃO LIDO; ACESSO INDISPONÍVEL; MODELO NÃO LOCALIZADO após busca documentada. Sem modelo-base lido, parar a montagem; não usar peça genérica.
11. Canabidiol: identificar regime do produto e indicação e verificar o modelo específico do inventário; não presumir competência pela palavra. Oncologia: distinguir cobertura para situação clínica, DDT/PCDT, serviço habilitado, compra centralizada/descentralizada e não pactuação.
12. Se a regra PCDT comprovadamente apontar FORA DO SUS e houver candidato específico canabidiol/oncológico incompatível, não afastar silenciosamente a regra solicitada: apresentar colisão e plano de base FORA DO SUS com tópicos específicos, ou variante apenas se conteúdo institucional e aprovação humana resolverem a compatibilidade.
13. Pedidos cumulados: uma matriz por objeto; propor modelo-base e tópicos complementares institucionais para uma defesa conjunta, sem omitir pedidos e sem fundir regimes. Absorção de setor não é regra de escolha de modelo nem de soma de preços.

## Recomendação fundamentada
Entregar modelo/família e arquivo efetivamente lido, evidências, confronto PCDT, alternativas descartadas e motivos, confiança justificada, pendências e impacto. Confiança alta exige condições determinantes verificadas; “média” não autoriza suprimir lacuna essencial.
A coordenadora integra cálculos, preliminares e mérito ao plano final. Mesmo invocada isoladamente, esta skill não monta a contestação. Se houver lacuna determinante, terminar com STATUS: ENQUADRAMENTO PENDENTE e indicar diligências. Somente quando a recomendação estiver conferível terminar aguardando aprovação humana; a aprovação não supre prova essencial ausente.

---

**Inventário de modelos de contestação — CDSP/PGE-MT**

Total identificado: 12 modelos de contestação, todos com conteúdo legível.

Os modelos foram organizados em quatro grupos, conforme a natureza do medicamento, a responsabilidade pelo fornecimento e a competência judicial. Em cada item constam o nome exato do arquivo, o resumo de seu conteúdo, a situação de utilização e o critério objetivo de diferenciação.

**GRUPO 1 — Medicamentos oncológicos**

Este grupo contém cinco modelos. A escolha depende de dois critérios principais: a modalidade de aquisição ou incorporação do medicamento oncológico e a Justiça perante a qual tramita o processo.

**1. CNT - Oncológico Compra Centralizada - Justiça Federal - CDSP MED.docx**

[**CNT - Oncológico Compra Centralizada - Justiça Federal - CDSP MED**](https://docs.google.com/document/d/1qGlYFH5wHWEZU3KAUPxUKmsMjJ-jcn0aCg0jjnCqdF4/edit?usp=drive_link)

Resumo: Contestação relativa a medicamento oncológico de compra centralizada pelo Ministério da Saúde. Sustenta a responsabilidade da União pelo fornecimento, conforme o Tema 1234 do STF, e apresenta argumentos subsidiários relacionados à assistência oncológica prestada por UNACON/CACON.

Propósito de uso: Empregar em ações que tramitam na Justiça Federal e discutem o fornecimento de medicamento oncológico incorporado ao SUS, cuja aquisição é centralizada pela União. A defesa busca afastar a obrigação direta do Estado de Mato Grosso, atribuindo à União a responsabilidade pelo fornecimento.

Critério distintivo: Medicamento oncológico de compra centralizada + processo na Justiça Federal.

**2. CNT - Oncológico Compra Centralizada - Justiça Estadual - CDSP MED.docx**

[**CNT - Oncológico Compra Centralizada - Justiça Estadual - CDSP MED**](https://docs.google.com/document/d/12wVvutDLvfCyA-HSsAU0u3r0QIJh9ZkDHx9IR-qClgk/edit?usp=drive_link)

Resumo: Contestação que aborda a responsabilidade federal pela aquisição de medicamentos oncológicos de compra centralizada. Contém argumentos sobre inclusão da União, competência federal, organização da assistência oncológica e responsabilidade das unidades habilitadas.

Propósito de uso: Utilizar quando o Estado de Mato Grosso for demandado perante a Justiça Estadual para fornecer medicamento oncológico de compra centralizada. O modelo permite sustentar a participação da União e o deslocamento da competência para a Justiça Federal, além da defesa subsidiária quanto à responsabilidade pelo fornecimento.

Critério distintivo: Medicamento oncológico de compra centralizada + processo na Justiça Estadual. Diferentemente do modelo anterior, contempla a discussão sobre deslocamento de competência.

**3. CNT - Oncológico Compra Descentralizada - CDSP MED.docx**

[**CNT - Oncológico Compra Descentralizada - CDSP MED**](https://docs.google.com/document/d/1d1HnzoLgHKMZSHQFyU-1UA_5iB6w1PaMc0dM1cXzDq4/edit?usp=drive_link)

Resumo: Contestação destinada a medicamentos oncológicos incorporados ao AF-ONCO, no grupo de aquisição descentralizada. Aborda o funcionamento da rede UNACON/CACON, requerimento administrativo, disponibilização anterior à citação e responsabilidade pela assistência oncológica.

Propósito de uso: Empregar quando a ação discute medicamento oncológico incorporado ao SUS cuja aquisição não é centralizada pela União, especialmente em situações de ausência de solicitação à Central de Regulação em Oncologia ou a uma unidade habilitada, tratamento em hospital particular não habilitado ou medicamento já disponibilizado.

Critério distintivo: Medicamento oncológico incorporado ao SUS, mas de aquisição descentralizada, diferentemente daqueles de compra centralizada ou não pactuados.

**4. CNT - Oncológico Não Pactuado - Justiça Federal - CDSP MED.docx**

[**CNT - Oncológico Não Pactuado - Justiça Federal - CDSP MED**](https://docs.google.com/document/d/1KTHOblu7FHtHpduIHx00fQDE5UNrO2Paw3z8g0wOSQ4/edit?usp=drive_link)

Resumo: Contestação voltada ao fornecimento de medicamento oncológico não pactuado. Aborda os requisitos para concessão judicial, existência de alternativas terapêuticas, ausência de requerimento administrativo e responsabilidade federal nas hipóteses previstas no Tema 1234 do STF.

Propósito de uso: Utilizar em ações na Justiça Federal envolvendo medicamentos oncológicos não pactuados, quando se pretende questionar a obrigação de fornecimento, demonstrar a existência de alternativas terapêuticas disponíveis ou a ausência de comprovação dos requisitos exigidos. Contém defesa subsidiária específica para medicamentos cujo custo anual ultrapassa 210 salários-mínimos.

Critério distintivo: Medicamento oncológico não pactuado + processo na Justiça Federal.

**5. CNT - Oncológico Não Pactuado - Justiça Estadual- CDSP MED.docx**

[**CNT - Oncológico Não Pactuado - Justiça Estadual- CDSP MED**](https://docs.google.com/document/d/1rfTXEV4qkU1uspWT8T7r2LE3hjxK131CVdZSjUl777s/edit?usp=drive_link)

Resumo: Contestação de medicamentos oncológicos não pactuados, com preliminares relativas à competência e inclusão da União, além de argumentos sobre alternativas terapêuticas, requerimento administrativo, requisitos de fornecimento e responsabilidade pelo custeio.

Propósito de uso: Empregar quando a ação tramita na Justiça Estadual e envolve medicamento oncológico não pactuado. Permite questionar a competência estadual nas hipóteses previstas no Tema 1234 do STF, inclusive considerando o custo anual do tratamento, e impugnar o pedido com fundamento na ausência dos requisitos necessários ao fornecimento.

Critério distintivo: Medicamento oncológico não pactuado + processo na Justiça Estadual.

Diferença central entre os cinco modelos: Os modelos de compra centralizada discutem principalmente a responsabilidade da União pela aquisição do medicamento; o de compra descentralizada enfatiza o funcionamento da rede assistencial e a responsabilidade das unidades habilitadas; os modelos de medicamentos não pactuados concentram-se nos requisitos para fornecimento judicial, nas alternativas terapêuticas e nas regras de competência e custeio.

**GRUPO 2 — Medicamentos incorporados ao SUS: componentes 1A, 1B, 2, básico e estratégico**

Este grupo contém cinco modelos. A escolha depende da classificação do medicamento na RENAME, da responsabilidade de aquisição e do órgão jurisdicional.

**6. CNT - 1A - CDSP MED.docx**

[**CNT - 1A - CDSP MED**](https://docs.google.com/document/d/1MDTTAziK5zibkxYKprGEZ82dJYka0jJx87dD4JgyL5c/edit?usp=drive_link)

Resumo: Contestação voltada a medicamentos do Grupo 1A do Componente Especializado da Assistência Farmacêutica. Sustenta que a aquisição é centralizada e financiada pelo Ministério da Saúde, com argumentos sobre competência federal e responsabilidade da União.

Propósito de uso: Utilizar em ações que tramitam na Justiça Estadual e envolvem medicamentos classificados no Grupo 1A da RENAME. A finalidade principal é demonstrar a responsabilidade federal pela aquisição, requerer a inclusão da União e discutir a competência da Justiça Federal.

Critério distintivo: Medicamento expressamente classificado no Grupo 1A da RENAME, com defesa estruturada para questionar a responsabilidade estadual.

**7. CNT - Componente Estratégico - CDSP MED.docx**

[**CNT - Componente Estratégico - CDSP MED**](https://docs.google.com/document/d/19vUUpfqZhNhJzw8AIQMnH96DTMML0EVP-NF7ekWiQbU/edit?usp=drive_link)

Resumo: Contestação referente a medicamentos pertencentes ao Componente Estratégico da Assistência Farmacêutica. Aborda a aquisição pelo Ministério da Saúde, a responsabilidade federal e a necessidade de inclusão da União no polo passivo.

Propósito de uso: Empregar quando a ação envolve medicamento integrante do Componente Estratégico da RENAME, com aquisição centralizada pelo Ministério da Saúde. O modelo busca demonstrar a responsabilidade da União e sustentar o deslocamento da competência para a Justiça Federal.

Critério distintivo: Medicamento classificado no Componente Estratégico, e não no Grupo 1A, embora ambos possam envolver aquisição federal centralizada.

**8. CNT - 1A_estratégico - Justiça Federal.docx**

[**CNT - 1A/estratégico - Justiça Federal**](https://docs.google.com/document/d/1nRRn6du6cH_ER9bGXqx7Eb0NV4dv5MxvlItzpjw0lXg/edit?usp=drive_link)

Resumo: Contestação destinada a medicamentos do Grupo 1A ou do Componente Estratégico em processos federais. Possui tópicos separados para cada classificação e argumentos sobre responsabilidade do Ministério da Saúde, além de preliminar relativa à competência dos Juizados Especiais Federais.

Propósito de uso: Utilizar quando o processo já tramita na Justiça Federal e o medicamento solicitado pertence ao Grupo 1A ou ao Componente Estratégico. O modelo contém orientação expressa para manter o tópico correspondente à classificação do medicamento, conforme a RENAME.

Critério distintivo: Processo na Justiça Federal, admitindo tanto medicamentos do Grupo 1A quanto do Componente Estratégico. Exige selecionar o tópico específico de acordo com a classificação.

**9. CNT - 1B_2_básico - CDSP MED.docx**

[**CNT - 1B/2/básico - CDSP MED**](https://docs.google.com/document/d/1khZxLrL6MnOHJnGlPps8Luek67hMHrKZshDlBTEP05s/edit?usp=drive_link)

Resumo: Contestação referente a medicamentos incorporados ao SUS, especialmente dos Grupos 1B e 2 e do Componente Básico. Aborda a repartição de responsabilidades, a dispensação administrativa, documentação necessária, fornecimento anterior à citação e responsabilidade municipal pelos medicamentos básicos.

Propósito de uso: Utilizar quando a ação busca medicamento incorporado ao SUS cuja dispensação envolve a gestão estadual ou municipal, especialmente nas seguintes hipóteses: falta de atualização da documentação pelo paciente, fornecimento já realizado antes da citação, solicitação administrativa dirigida apenas ao Município ou responsabilidade municipal pelo Componente Básico.

Critério distintivo: Medicamentos dos Grupos 1B e 2 ou do Componente Básico, em contraposição aos medicamentos do Grupo 1A e do Componente Estratégico, cuja aquisição federal é o fundamento central dos modelos anteriores.

Diferença central entre os cinco modelos: Para medicamentos do Grupo 1A e do Componente Estratégico, os modelos defendem a responsabilidade federal pela aquisição. O modelo conjunto destinado à Justiça Federal possui tópicos específicos para ambas as classificações. Já o modelo 1B/2/básico trata da divisão administrativa de responsabilidades e de problemas relacionados à dispensação. O arquivo denominado CNT - 1A_estratégico Justiça Estadual - CDSP MED.docx merece atenção especial por apresentar conteúdo concentrado na ausência de registro sanitário.

**GRUPO 3 — Medicamentos não incorporados ao SUS**

**10. CNT – Sem Registro na ANVISA - CDSP MED.docx**

[**CNT - Sem Registro na ANVISA - CDSP MED**](https://docs.google.com/document/d/1znP4OD9E8qrmg-BzlAhg9CID7LrPXActAhRG_XkxU0o/edit?usp=drive_link)

Resumo: o conteúdo apresenta defesa destacada contra produto sem registro na ANVISA. Discute a competência da Justiça Federal, o Tema 500 do STF e requisitos excepcionais para o fornecimento de produtos não registrados.

Propósito de uso: O conteúdo permite identificar utilização em ações perante a Justiça Estadual que envolvam medicamentos ou produtos sem registro na ANVISA, com discussão sobre inclusão da União e competência federal. 

Critério distintivo: o conteúdo se concentra em produto sem registro na ANVISA. Diferencia-se da contestação geral de medicamento fora do SUS por possuir fundamentos regulatórios específicos.

**11. CNT - Medicamento Fora do SUS - CDSP MED.docx**

[**CNT - Medicamento Fora do SUS - CDSP MED**](https://docs.google.com/document/d/1-O59581qX-fffYom87f3qA3a1WpwuDXGPYoy2Qj7izM/edit?usp=drive_link)

Resumo: Contestação destinada a medicamentos não incorporados às políticas públicas do SUS. Discute os Temas 6 e 1234 do STF, requisitos para concessão judicial, alternativas terapêuticas, requerimento administrativo, evidências científicas e incapacidade financeira da parte autora.

Propósito de uso: Empregar quando a ação busca medicamento com registro na ANVISA, mas não incorporado ao SUS para o tratamento pretendido. O modelo permite questionar a competência judicial conforme o custo anual, especialmente acima de 210 salários-mínimos, e impugnar o fornecimento por ausência de comprovação dos requisitos definidos pelo STF.

Critério distintivo: Medicamento não incorporado ao SUS, sem a especificidade de tratamento oncológico não pactuado ou produto derivado de cannabis. É o modelo geral de contestação para fornecimento excepcional de medicamento fora das políticas públicas.

**GRUPO 4 — Canabidiol e produtos derivados de cannabis**

**12. CNT - Canabidiol - CDSP MED.docx**

[**CNT - Canabidiol - CDSP MED**](https://docs.google.com/document/d/1zocmPcQfnp_RONTLvInlyZC-xc2NWKCLt7e7yvopfo4/edit?usp=drive_link)

Resumo: Contestação específica para canabidiol e produtos derivados de cannabis, com argumentos sobre ausência de registro na ANVISA, autorização sanitária ou de importação, competência federal, exigências regulatórias e requisitos para fornecimento judicial. Inclui tratamento específico para produtos com concentração de THC superior a 0,2%.

Propósito de uso: Utilizar quando a ação pretende obter judicialmente canabidiol ou outro produto derivado de cannabis, especialmente quando não possui registro como medicamento na ANVISA, mas pode estar sujeito a autorização sanitária ou de importação. Permite discutir competência da Justiça Federal, regularidade do produto, imprescindibilidade clínica, alternativas terapêuticas e comprovação dos requisitos para fornecimento.

Critério distintivo: Produto derivado de cannabis, com necessidade de verificar a modalidade de regularização perante a ANVISA e a concentração de THC. Diferencia-se da contestação geral de medicamento fora do SUS por possuir fundamentos regulatórios específicos.

**Critérios complementares para escolha e adaptação**

Os 12 modelos contêm argumentos que dependem das circunstâncias efetivamente comprovadas no processo. Portanto, mesmo após identificar o arquivo correto, é necessário selecionar os tópicos aplicáveis.

Nos arquivos analisados, destacam-se estas situações expressamente previstas:

- Competência da Justiça Federal: verificar a classificação do medicamento, a responsabilidade federal e, quando aplicável, o custo anual do tratamento e os limites previstos no Tema 1234 do STF.
- Medicamento fornecido antes da citação: os modelos CNT - 1B_2_básico - CDSP MED.docx e CNT - Oncológico Compra Descentralizada - CDSP MED.docx contêm argumentos específicos sobre o fornecimento anterior e a causalidade dos honorários.
- Ausência de requerimento administrativo: os modelos de medicamentos não pactuados, medicamento fora do SUS, canabidiol e oncológico de compra descentralizada possuem tópicos relacionados a essa circunstância.
- Prazo de incorporação: os modelos oncológicos não pactuados contêm argumentos condicionados à hipótese de medicamento incorporado cuja disponibilização ainda esteja dentro do prazo indicado no próprio modelo.
- Tabela CMED: diversos modelos possuem orientação para utilizar a discussão sobre preço apenas quando o cálculo permitir reduzir o valor atribuído à causa.
- Ausência de registro na ANVISA: os modelos CNT - Canabidiol - CDSP MED.docx e CNT – Sem registro na ANVISA - CDSP MED.docx contêm defesa específica sobre essa questão, mas não são automaticamente intercambiáveis.

## Orientações consolidadas do usuário
Aplicar as [orientações de 19/10/2026](../contestacao-medicamentos/references/ORIENTACOES_CONSOLIDADAS.md), especialmente nome original da petição no SPA, distinção idade/prioridade/Juizado, isolamento por processo, preservação reservada ao humano e verificação visual e de persistência. Não transportar fatos de casos anteriores.

