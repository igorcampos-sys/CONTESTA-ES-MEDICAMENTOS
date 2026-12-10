# Lições de montagem no Google Docs — 09/12/2026

Aprendizados do caso CNT-Canabidiol (processo 1000931-38.2026.8.11.0019) aprovados pelo usuário. Valem para qualquer processo, mas **não carregam dados do caso**. Prevalecem sobre orientações anteriores em conflito. Aplicar na Montagem, no Checklist e na Auditoria.

## 1. Edição via Google Docs API (batchUpdate)
1. **Ordem das operações:** aplicar primeiro os estilos de parágrafo (`updateParagraphStyle`, sobretudo `namedStyleType`) e **só depois** os estilos de texto. Mudar o `namedStyleType` de um parágrafo zera negrito, itálico, sublinhado, cor e link dos trechos. Foi o que fez os títulos perderem o negrito.
2. **Posições:** inserções e exclusões deslocam todos os índices seguintes. Aplicar do fim para o começo ou reler o documento e recalcular após cada lote que insira ou apague texto. Mapear posições antigas para novas por âncora de texto, nunca por memória.
3. **Parágrafo em branco antes de tabela:** a API recusa apagá-lo ("Cannot delete the requested range"). Apagar o `\n` do parágrafo anterior (juntando os dois). Parágrafos em branco depois da tabela podem ser apagados normalmente.
4. **Lotes atômicos:** um pedido inválido cancela o lote inteiro. Em lotes grandes, separar estilos, exclusões e inserções, e conferir o retorno de cada um.
5. **Leitura:** `read_doc` pode exceder o limite e ser salvo em arquivo. Analisar com script (JSON) em vez de ler tudo no contexto.

## 2. Títulos e estilos efetivos
- O estilo nomeado H2 da minuta **não é negrito**; o do documento-fonte do Drive é negrito e itálico. Não confiar na herança: gravar explicitamente em cada run.
- Título de tópico (H2): Times New Roman 14, negrito, cor #000080, justificado, fundo F2F2F2 e bordas de 0,5 pt, `keepLinesTogether`. Citação normativa que segue o título: itálico, mesma cor, sem negrito.
- Título de seção (H1): TNR 16, #000080, negrito, centralizado.
- Subtítulos internos (ex.: "PARECER DO CNJ…", "PARECER DO NATJUS…"): centralizados, negrito, texto preto.
- Citações/transcrições: TNR 12, recuo à esquerda de 70,9 pt, texto preto.
- Corpo: TNR 14, justificado, entrelinhas 1,15, recuo de primeira linha de cerca de 35 pt, sem recuo à esquerda. Parágrafos casuísticos ("No caso, …", "Além disso, …") seguem o mesmo padrão do corpo, sem recuo à esquerda e sem espaçamento próprio.
- Nenhum run pode ficar sem família de fonte ou sem tamanho (Arial/padrão é erro).

## 3. Cópia de tópicos do Drive para a minuta
1. Copiar **a partir do H1 do tópico**, incluindo o título. Iniciar no parágrafo seguinte perde o título (ocorreu no tópico objetivo).
2. Entre o tópico objetivo e o subjetivo deve haver um H1 separador. Nunca apagar a linha-título do modelo ("TÓPICO SUBJETIVO: …") sem repor o título correspondente.
3. Depois de colar, **comparar por diff** o estilo de cada trecho com a fonte (negrito, itálico, sublinhado, cor, link, fonte, tamanho, alinhamento, recuos, espaçamento, bordas). Conferir só o texto não basta: o texto colado perde estilo, links e negritos.
4. Reinserir frases ou parágrafos que a colagem tenha perdido (ex.: a frase que remete à nota técnica "em anexo", com seu link).
5. Remover parágrafos em branco soltos ao redor das tabelas e H2 vazios.
6. Links (NATJus, CNJ, matérias, páginas oficiais) devem ser preservados com cor azul e sublinhado. Conferir cada um após a colagem.

## 4. Regras de conteúdo
- **Transcrições** de laudo e NATJus: texto preto, sem grifo e sem imagem. Não herdar a cor vermelha ou amarela do espaço reservado do modelo. Conferir a cor de cada trecho transcrito.
- **Juizado Especial:** antes de manter a preliminar de Juizado ou de valor da causa, verificar a idade do paciente (menor), a representação, a intervenção do MP e se a conta dos autos supera o teto. Registrar o conflito no dossiê, não ocultá-lo.
- **Valor da causa:** a impugnação não pode ficar com "XXXX". Preencher com o orçamento dos autos e os preços da SES/CMED, ou registrar pendência visível e perguntar ao usuário.
- **Texto fixo de tópicos temáticos (ex.: TEA):** conferir idade, quadro clínico e documentos citados contra o paciente (ex.: texto que fala em "adultos" quando o paciente é criança; nota técnica de outro caso citada como exemplo).
- **Inconsistências do laudo/receita** (data inexistente, comorbidade ou medicamento estranho ao quadro, "continua em uso" sem suporte) vão para a lista de pendências do usuário, não para a peça.
- **Quantidade de medicamentos:** conferir sempre na petição inicial.
- **Deixar na peça**, sinalizado em vermelho/destaque do modelo, o que é reservado ao humano (THC/receita/TCLE, bloco financeiro com CPF, print de tela, imagem do Juizado). Listar esses itens no relato final.

## 5. Fluxo, checklist e auditoria
- Concluída a análise, minutar direto, sem pedir aprovação; depois Checklist e Auditoria.
- A **Auditoria deve incluir verificação estrutural da formatação** sobre o documento relido: H1/H2 em negrito e na cor correta, ausência de H2 vazios, subtítulos centralizados, links presentes, nenhum run sem fonte/tamanho, transcrições em preto, parágrafos casuísticos no padrão do corpo, ausência de parágrafos em branco ao redor de tabelas. Sem renderização, declarar a limitação e pedir conferência visual ao usuário. Não declarar a formatação como integralmente conferida.
- O Checklist da primeira página deve ser atualizado a cada correção e retirado antes do protocolo.
- O relatório final ao usuário lista: arquivos, pendências humanas (placeholders e inconsistências do caso), decisões abertas e um próximo passo. Sem recapitular as etapas.
