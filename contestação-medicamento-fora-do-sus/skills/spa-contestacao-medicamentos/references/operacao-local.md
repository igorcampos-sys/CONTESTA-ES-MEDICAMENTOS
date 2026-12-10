# Referência operacional — 21/10/2026

## Integrações distintas

- **MCP triagem / TRIAGEM TERAPIA:** extensão do Chrome e ponte Native Messaging para vincular uma aba do SPA. O usuário clica em **Conectar esta aba à IA**.
- **MCP PJe CDSP:** consulta autos pelo CNJ, conforme o fluxo solicitado pelo usuário.
- **Minutas de Contestação Medicamentos:** análise, referências institucionais, montagem e auditoria da defesa.

Nesta instalação, o MCP triagem foi limitado a leitura e status. Para navegação ou edição não exposta por suas ferramentas, usar o navegador controlado com a habilidade computer-use, dentro do pedido do usuário. Não ampliar o MCP silenciosamente.

## Instalação local observada

- Pasta permanente: `C:\Users\PGE-MT\Documents\Codex\Integracoes\SPA\Triagem`.
- A extensão foi adaptada do domínio antigo `spa.pge.mt.gov.br` para `pge.mt.spa.coreplan.com.br` e a nova mesa `/workspace`.
- Versão local preparada: 0.7.3. Conferir os arquivos atuais antes de executar preparadores antigos: o preparador fornecido recriava a versão 0.6.0, perdendo atualizações.
- Host do Chrome: `br.local.triagem_terapia_leitura`. O registro do usuário aponta para `ponte\native-manifest.json` na pasta permanente.
- Servidor registrado no Codex: `triagem`. O teste bem-sucedido retornou `conectado: true`, `estado: aba_spa_conectada`.
- Se houver `PONTE_INDISPONIVEL`, conferir registro, extensão, caminhos do executável e inicialização da ponte. Não repetir apenas a tentativa de conexão sem diagnosticar.
- O PowerShell bloqueou scripts neste computador. Não alterar a política corporativa nem usar bypass para contornar o bloqueio. O registro foi concluído depois com `reg.exe`, explicitamente no usuário habitual. Conferir caminhos e conflitos antes de propor novo registro.
- Nunca incluir tokens, segredos locais, credenciais ou dados processuais nesta habilidade.

## Editor incorporado

O SPA usa Google Docs incorporado. Se necessário, abrir o mesmo documento em outra aba pelo endereço observado no iframe atual, confirmando que é a cópia vinculada ao processo e não o modelo mestre.

Antes de edições extensas, preservar cópia de trabalho e verificar mudanças recentes do usuário. Preferir operações pontuais quando preservarem melhor o modelo. A exportação automática apresentou falhas nesta sessão; não declarar exportação concluída sem verificar o arquivo.

Se usar HTML intermediário, auditar o equilíbrio de tabelas/células: remover um intervalo que começa dentro da caixa de um título pode deixar todo o restante dentro de uma célula cinza. Conferir também tamanho aceito pelo canal, estilos, espaçamento e imagens após a importação. Scripts casuísticos desta sessão não são ferramentas genéricas para outros documentos.

Após atualizações extensas, aguardar repaginação, conferir **Alterações salvas no Drive**, inspecionar o trecho afetado e retirar a seleção ativa. Uma operação iniciada não comprova alteração concluída.
