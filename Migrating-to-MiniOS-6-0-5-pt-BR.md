<a id="moving-from-minios-511-or-600604-to-605"></a>
# Migrando do MiniOS 5.1.1 ou da versão 6.0.0–6.0.4 para a 6.0.5

A forma de atualizar depende do modo de instalação, mesmo que você inicialize por um disco interno.

<a id="classic-native-installation-update-with-apt"></a>
## Instalação Classic (Native): atualize com APT

**Não é necessário baixar uma nova ISO, substituir a imagem nem reinstalar o sistema.** Uma instalação Native inicializa com um sistema de arquivos raiz gravável e não usa mais a imagem MiniOS. Execute:

```bash
sudo apt update
sudo apt upgrade
```

O APT instalará as atualizações disponíveis para os pacotes instalados nos repositórios habilitados. Os aplicativos adicionados à ISO 6.0.5 não serão instalados automaticamente só por estarem nessa imagem. Instale separadamente os que quiser. **Se você usa Native, pode parar por aqui.**

<a id="modular-live-installation-move-to-a-new-image"></a>
## Instalação modular ao vivo: migrar para uma nova imagem

Se você iniciar pelo `.sb` módulos, pode ir direto para **6.0.5**. Não é necessário instalar as versões intermediárias. A maneira mais segura é gravar a versão 6.0.5 em um segundo pendrive, iniciar uma nova sessão e copiar seus arquivos. Não apague o pendrive antigo até testar o novo.

Não há suporte para atualização no próprio sistema, nem mesmo da versão 6.0.4. `apt upgrade` altera os pacotes do sistema atual. Ela não substitui os módulos MiniOS somente leitura nem os arquivos de inicialização. Não copie o novo `minios/` diretório por cima do antigo.

<a id="1-save-your-work-on-the-old-system"></a>
## 1. Salve seu trabalho no sistema antigo

Em um sistema live modular, execute estes comandos antes de desligar para registrar a versão, a edição e a sessão atual:

```bash
cat /etc/minios-release
sudo minios-session running
sudo minios-session list
```

1. Copie seus documentos e todos os arquivos ocultos importantes, como perfis do navegador e chaves SSH, para outro dispositivo. Inclua arquivos armazenados fora do diretório pessoal ou em partições separadas. Abra alguns arquivos do backup para conferir se estão íntegros.
2. Anote os aplicativos que instalou. Salve seus módulos personalizados, as receitas de compilação deles e quaisquer alterações em `minios/config.conf` ou no menu de inicialização para consultar depois.
3. Se você trabalha no RAM, salve as alterações antes de desligar. Em uma sessão SquashFS, use **Salvar agora**. O Session Manager não pode exportar sessões SquashFS. Para o Persistence Plugin Ventoy, faça um backup separado da imagem de persistência desanexada e da configuração Ventoy.

::: warning Antes de abrir um contêiner DynFileFS da versão 5.1.1 no MiniOS 6
Desligue o sistema antigo e faça backup de todo o **contêiner desanexado**, incluindo todas as partes. A primeira montagem com permissão de gravação de um contêiner no formato 400 ou 500 pode convertê-lo para o formato 600 no próprio local. Ferramentas antigas não conseguem abri-lo novamente. Se o tamanho da divisão for um número ímpar de MiB, a conversão será recusada. Use o sistema antigo para copiar seus arquivos.
:::

Se quiser migrar uma sessão, conclua a exportação descrita abaixo **antes de reutilizar o pendrive antigo**. Se você tiver apenas um pendrive, faça um [backup do dispositivo inteiro](Backing-Up-MiniOS-pt-BR) a partir de outro sistema. Gravar a nova ISO pode apagar o pendrive inteiro, incluindo sessões e arquivos comuns.

<a id="2-install-and-test-605"></a>
## 2. Instale e teste a versão 6.0.5

1. Baixe a ISO e o arquivo correspondente `.iso.sha256` da versão [MiniOS versão 6.0.5](https://github.com/minios-linux/minios-live/releases/tag/v6.0.5). [Verifique o download](Verifying-Downloads-pt-BR) usando o nome real do arquivo da versão 6.0.5. Em máquinas mais antigas de 32 bits, verifique a [compatibilidade de hardware](Hardware-Compatibility-pt-BR): o Debian 13 i386 requer SSE2.
2. Desconecte a unidade antiga e o backup antes de gravar na nova unidade. Confira o modelo e a capacidade do destino. Escolha um [método de instalação](Installation-Methods-pt-BR). Para manter sessões numeradas e `.sb` módulos, escolha **Live** em [Instalador do MiniOS](MiniOS-Installer-pt-BR) e use armazenamento gravável.
3. Para uma instalação ao vivo, inicialize a nova unidade com **Iniciar sem salvar**. Confira `cat /etc/minios-release` para `VERSION="6.0.5"`. Teste a tela, a rede, o som e o acesso aos discos. As alterações feitas nesta inicialização temporária serão perdidas.
4. Reinicie e escolha **Iniciar nova sessão**. Crie um arquivo de teste no diretório pessoal, salve a sessão se necessário e reinicie na mesma sessão. Confira se o arquivo ainda está lá antes de restaurar seus dados.

<a id="3-restore-your-files-and-applications"></a>
## 3. Restaure seus arquivos e aplicativos

Para **5.1.1**, comece pelos arquivos pessoais. Reinstale os aplicativos no 6.0.5, feche-os e restaure apenas as configurações necessárias. Por exemplo, restaure um perfil do navegador em vez de substituir todo o `~/.config`. Para **6.0.0–6.0.4**, a mesma abordagem funciona mesmo que a sessão antiga esteja marcada como incompatível.

Reaplique alterações individuais de inicialização e configuração aos novos arquivos. Mantenha juntos o kernel, o initramfs e os módulos base do 6.0.5. Recompile os módulos personalizados que contêm registros de pacotes do novo sistema: não misture um arquivo de status legado`dpkg` com registros por pacote. Teste os módulos que contêm apenas dados um de cada vez. Consulte [Gerenciamento de módulos](Managing-Modules-pt-BR).

<a id="optional-recover-a-saved-session"></a>
## Opcional: recuperar uma sessão salva

Se você precisa recuperar mais do que arquivos individuais, teste este método em uma **cópia**. Mantenha a sessão nova da versão 6.0.5 como alternativa. Estas etapas exigem o Session Manager e uma sessão compatível e inativa.

No pendrive antigo, selecione **Início do zero** na versão 5.1.1 ou **Iniciar sem salvar** na versão 6.0.x. Confira novamente o número da sessão:

```bash
sudo minios-session list
```

O exemplo a seguir exporta a sessão 3 para um pendrive separado montado em `/media/live/BACKUP`. Substitua pelo seu próprio número e ponto de montagem.

```bash
sudo minios-session export 3 /media/live/BACKUP/session-3.tar.zst
```

O arquivo compactado contém **arquivos sem criptografia**, mesmo que a sessão tenha usado LUKS. Proteja o backup. Por padrão, a importação cria uma sessão sem criptografia. Se precisar de criptografia, selecione LUKS explicitamente, conforme descrito em [Sessões e persistência](Sessions-and-Persistence-pt-BR).

Inicialize pelo novo pendrive, monte o backup e tente uma importação normal:

```bash
sudo minios-session import /media/live/BACKUP/session-3.tar.zst
```

Se a versão, a edição ou o sistema de arquivos union forem diferentes, a importação normal poderá recusar o arquivo compactado. Você pode voltar ao método de restauração de arquivos acima. Para tentar importar o arquivo compactado em uma sessão separada apesar da incompatibilidade, use:

```bash
sudo minios-session import /media/live/BACKUP/session-3.tar.zst --auto-convert
```

`--auto-convert` seleciona um modo de armazenamento adequado. Ela **não** atualiza o software da sessão. Anote o número da sessão **nova** exibido ao concluir. Reinicie, abra **Escolher uma sessão salva** e selecione esse número. Se aparecer um aviso de incompatibilidade, você pode voltar à lista ou redefinir a cópia importada:

- **Redefinir, manter os dados** remove os aplicativos instalados pelo sistema e restaura as configurações comuns do sistema. Prefira esta opção ao migrar da versão 5.1.1.
- **Redefinir, manter as configurações** remove os aplicativos instalados pelo sistema, mas mantém as configurações do sistema. Use esta opção somente se souber que essas configurações ainda são válidas.

As duas opções mantêm `/home`, `/root`, contas, senhas e configurações pessoais. A redefinição precisa de espaço para criar uma segunda cópia dos dados mantidos. Se as configurações antigas causarem problemas, inicialize pela sessão nova e restaure os arquivos seletivamente.

Antes de deixar de usar o pendrive antigo, reinicie mais uma vez com apenas o novo conectado. Abra seus documentos, verifique seus aplicativos e confirme que as alterações recentes continuam disponíveis após reiniciar.
