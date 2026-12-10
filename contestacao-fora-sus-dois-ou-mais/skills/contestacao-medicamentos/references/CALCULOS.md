> Fontes: aplicar [FONTES_DE_TRABALHO.md](FONTES_DE_TRABALHO.md). Conferir os documentos disponíveis, sem pesquisa externa automática em sites.

# Memória reproduzível
## Finalidades
| Finalidade | Base numérica e regra de trabalho | Validação jurídica |
|---|---|---|
| Competência federal | Custo anual dos não incorporados elegíveis, PMVG 0%; >= 210 SM | Tema 1234 vigente, modulação, registro e cumulação |
| Valor da causa | Conteúdo econômico do pedido; manual orienta PMVG 17%, com exceção descrita de 0% | CPC, regra tributária/apresentação e fundamento institucional aplicável |
| Juizado | Valor processual total pertinente; limite <= 60 SM | Lei 12.153, parcelas vencidas + 12 vincendas quando cabíveis, exceções/órgão/idade/MP |
| Execução | Período efetivamente ordenado; orientação PMVG 17% sujeita a incidência vigente | Não importar automaticamente custo anual de competência |

Usar salário mínimo do marco jurídico relevante, normalmente ajuizamento para exame da competência inicial, confirmando norma/fonte. Não usar “ano atual” automaticamente nem valor fixo por ano embutido na skill. Registrar data da tabela e adequação temporal à finalidade.

## Algoritmo de consumo
1. Fixar começo e fim exclusivo dos 12 meses; se ano bissexto, o período pode ter 366 dias. Prescrição mensal usa 12 meses, sem trocar por 365/30. Registrar se horizonte é convenção de 365 dias ou intervalo calendárico exato.
2. Enumerar administrações reais previstas: diária, uso/pausa, a cada N dias, mensal, ataque/manutenção, titulação. Não arredondar número de ciclos para cima e cobrar doses posteriores ao fim. Se início/fase desconhecido e material, apresentar cenários documentados ou pendência.
3. Converter dose para unidade farmacêutica: dose mg / concentração mg por unidade ou mg/mL; multiplicar por tomadas e dias efetivos. Não supor comprimido fracionável, volume útil, fator de gotas ou estabilidade.
4. Uso único: unidades de recipiente por administração = teto(dose/conteúdo por recipiente); depois converter para embalagem comercial. Reutilizável com suporte: agrupar apenas dentro do período de estabilidade comprovado. Não aplicar teto anual único a frasco descartável nem teto por tomada a cartela de comprimidos aproveitável.
5. Preço da embalagem × embalagens adquiríveis; demonstrar sobras/perdas e restrições. Não comparar preços brutos de embalagens com conteúdos distintos: comparar custo de esquemas tecnicamente compatíveis sob a regra jurídica aplicável.
6. Não usar flutuantes binários para dinheiro; manter decimais e arredondar centavos no final, distinguindo arredondamento de embalagem. Listar fórmulas e fontes.

## Campos de saída por cálculo
ID/caso/objetos; finalidade; prescrição transcrita e referência; horizonte; cronograma; dose/concentração/unidade; apresentação e embalagem; perdas/reaproveitamento; fórmula; fonte CMED ou alternativa, linha/data/coluna/alíquota; quantidade; preço unitário; total; salário mínimo e fonte/marco; limite/margem/comparador; ressalvas e conferência.

## Limites dos scripts
`scripts/calcular_tratamento.py` recebe cronograma diário cíclico ou intervalos constantes, em unidades farmacêuticas já convertidas e comprovadas. Calcula 12 meses com data inicial, ou convenção explícita de 365 dias. Não converte mg/m², gotas, múltiplas apresentações, calendários mensais, doses de ataque ou titulação; usar memória específica nesses casos. Entradas fictícias de teste não são preço nem receita utilizáveis em processo.

Tema 1033/STF trata de ressarcimento de serviços privados por ordem judicial. Não o rotular como regra universal de PMVG de medicamentos. Se um modelo o usa por analogia, registrar a analogia e exigir conferência jurídica e humana, sem apagar o texto fixo por iniciativa própria.

