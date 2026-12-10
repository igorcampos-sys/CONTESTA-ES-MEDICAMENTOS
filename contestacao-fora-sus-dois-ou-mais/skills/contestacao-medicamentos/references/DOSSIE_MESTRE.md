# Dossiê Mestre — modelo de preenchimento
Copiar este roteiro para a pasta do caso. Campos ainda sem dados devem receber estado e motivo, não valores fictícios. Este arquivo é roteiro de análise, não minuta judicial. Use referências estáveis O01 (objeto), D01 (documento), F01 (fonte), C01 (cálculo), T01 (tópico) e P01 (pendência), sem confundi-las com IDs reais do PJe.

## 0. Controle
Caso/CNJ ou identificador provisório; versão; data; escopo do usuário; etapa; responsável humano informado; último evento; tarefas autorizadas e limites; dependências invalidadas.

## 1. Identificação, ato e prazos — triagem
Partes/beneficiário/representante/réus; órgão/comarca/rito/fase; ajuizamento; origem/recursos; último ato; peça devida; intimação e regra/calendário; prazo e grau de confirmação; setor/absorção; recebimento e redistribuição.

## 2. Inventário e cobertura — documentos
Documento | arquivo/ID real | data | páginas | origem/hash | lido/parcial/ilegível/indisponível | relevância | lacuna.
Não declarar leitura integral se faltarem anexos relevantes ou texto completo.

## 3. Pedidos e objetos — documentos
O-ID | pedido inicial/emenda | medicamento/objeto | indicação | parte beneficiária | fonte | relação com outros pedidos. Registrar danos morais, reembolso, multa e pedidos genéricos quando existentes.

## 4. Fatos e cronologia — documentos
Fato | estado probatório | documento/ID/página/trecho | data | conflito | diligência. Cronologia processual e administrativa sem inferir datas.

## 5. Matriz clínica/administrativa — documentos
O-ID | DCB/produto/apresentação | dose/frequência/ciclo/duração | diagnóstico/CID/idade | exames/laudo/histórico | pedido/negativa | fornecimento | fontes | pendências.

## 6. NATJus — módulo NAT
Nota/vínculo/ID/data/páginas; leitura; matriz por O-ID com achados, conclusão, ressalvas, prova adversa, utilidade defensiva e trechos candidatos à transcrição. Notas externas separadas.

## 7. Fontes e enquadramento — seleção
F-ID | oficial/institucional/autos | título/URL/caminho | versão/portaria/data | consulta efetiva | trecho/seção | conclusão sustentada | validade temporal | limitação.
Por objeto: ANVISA/bula; incorporação/listas; PCDT e matriz critério × prova × atende/não atende/não comprovado/não aplicável; CONITEC; grupo/aquisição/financiamento/dispensação; regime; confiança e lacunas.

## 8. Modelos candidatos — seleção
Título exato | família | caminho/ID/versão/hash | leitura | escopo | correspondências | incompatibilidades | selecionado/descartado/condicional | motivo. Registrar extensão da busca quando não localizado.

## 9. Cálculos — cálculos
C-ID | O-IDs | finalidade | prescrição/fonte | horizonte/cronograma | quantidades/embalagens/perdas | tabela/linha/data/PMVG/ICMS | fórmula | valor | SM/marco/fonte | limite/margem | conferência | pendências. Anexar entrada e saída reproduzíveis.

## 10. Preliminares — preliminares
Todas as hipóteses do roteiro: estado, natureza, evidência, direito verificado, exceções, diligência, tópico lido, consequência e pedido.

## 11. Mérito e pedidos — mérito
O-ID | tese/tópico institucional e versão | objetivo/individualizado | prova de apoio e contrária | fonte vigente | pedido correspondente | posição | M/A/E/S/N | motivo | aprovação necessária.

## 12. Plano e aprovação — coordenação
Versão do plano; modelo-base/tópicos; alternativas; mapa de variáveis com locais/fontes/dependências; mapa de imagens com origem/ação; tarjas; cálculos; preliminares; mérito; pedidos; conflitos; pendências bloqueantes/não bloqueantes. Aprovação: texto literal/data/autor conhecido/versão/alcance. Ausência de resposta não é aprovação.

## 13. Montagem — montagem
Arquivo/versão/hash; origem intacta; operações e diferenças; campos preenchidos; imagens; verificação textual e visual; páginas examinadas; limitações; encaminhamento à auditoria.

## 14. Auditoria — auditoria
Versão revisada, achados, fontes conferidas, veredito, correções recomendadas, autorização posterior, reauditoria e pendências. Não marcar correção concluída sem nova verificação.

## 15. Histórico e pendências — coordenação
Evento | data | versão afetada | fonte/autor | decisão | motivo | etapas invalidadas | próximo passo.
P-ID | falta/conflito | fonte a obter | impacto | responsável | bloqueia qual etapa | situação/resolução. Não transformar pendência não resolvida em fato negativo.

