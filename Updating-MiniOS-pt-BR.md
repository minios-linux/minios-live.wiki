<a id="updating-minios"></a>
# Atualizando MiniOS

A forma de atualização depende de como MiniOS foi instalado. Ambos os tipos podem ser executados a partir de um pendrive ou de um disco interno.

- **Clássico (nativo)**: o sistema inicia a partir de um sistema de arquivos raiz comum e gravável. Atualize os pacotes com o APT.
- **Modular (Live)**: o sistema inicia a partir de módulos `.sb`compactados. Você pode atualizar os pacotes durante uma sessão ou instalar uma nova imagem para mudar a versão MiniOS.

Se não tiver certeza, execute `findmnt -no FSTYPE /`. No MiniOS, `aufs` ou `overlay` normalmente indica um sistema Live. Um sistema de arquivos raiz como `ext4` ou `btrfs` normalmente indica uma instalação clássica. Uma sessão Live armazenada em um diretório também pode ser chamada de `native` no Session Manager. Esse nome descreve como as alterações são salvas, não o tipo de instalação.

<a id="classic-native-installation-update-with-apt"></a>
## Instalação Classic (Native): atualize com o APT

**Não é necessário baixar uma nova ISO, substituir a imagem ou reinstalar o sistema.** Uma instalação Native inicia com um sistema de arquivos raiz gravável e não usa mais a imagem MiniOS. Execute:

```bash
sudo apt update
sudo apt upgrade
```

O APT instala as atualizações disponíveis para os pacotes instalados a partir dos repositórios habilitados. Revise as alterações propostas antes de confirmar. Se uma imagem MiniOS mais recente incluir aplicativos que você não tem, instale separadamente os que quiser. **Para atualizações de rotina em uma instalação Native, você pode parar por aqui.**

<a id="live-update-packages-in-one-session"></a>
## Live: atualize pacotes em uma sessão

Você pode executar os mesmos comandos do APT em uma sessão Live. Os arquivos atualizados substituem os arquivos dos módulos somente leitura e ocupam espaço na camada gravável. Salve a sessão para manter as alterações após reiniciar. Uma nova sessão continuará usando os pacotes dos módulos originais.

<a id="live-move-to-a-new-minios-release"></a>
## Live: migre para uma nova versão do MiniOS

O MiniOS não oferece suporte à atualização de uma instalação modular no próprio sistema. Alterar as fontes do APT e executar `dist-upgrade` não substituirá os módulos nem os arquivos de inicialização. Não copie um novo diretório `minios/` sobre o antigo. A maneira mais segura de migrar para uma nova versão é instalá-la em uma segunda unidade e transferir seus arquivos. Não apague nenhum dado da unidade antiga antes de testar a nova.

<a id="1-save-your-work-on-the-old-system"></a>
### 1. Salve seu trabalho no sistema antigo

Em um sistema modular em execução, execute estes comandos antes de desligar para registrar o release, a edição e a sessão atual:

```bash
cat /etc/minios-release
sudo minios-session running
sudo minios-session list
```

1. Copie seus documentos e todos os arquivos ocultos importantes, como perfis do navegador e chaves SSH, para outro dispositivo. Inclua arquivos armazenados fora do seu diretório pessoal ou em partições separadas. Abra alguns arquivos do backup para verificar se estão corretos.
2. Anote quais aplicativos você instalou. Salve seus módulos personalizados, as receitas de build e quaisquer alterações em `minios/config.conf` ou no menu de inicialização para referência.
3. Se você trabalha no RAM, salve as alterações antes de desligar. Em uma sessão SquashFS, use **Salvar agora**. O Session Manager não pode exportar sessões SquashFS. Para o Persistence Plugin Ventoy, faça backup separadamente da imagem de persistência desanexada e da configuração Ventoy.

::: warning Antes de abrir um contêiner DynFileFS mais antigo
Desligue o sistema antigo e faça backup de todo o **contêiner desanexado**, incluindo todas as partes. A primeira montagem com permissão de gravação de um contêiner no formato 400 ou 500 pode convertê-lo para o formato 600 no próprio local. Ferramentas antigas não conseguem abri-lo novamente. Se o tamanho da divisão for um número ímpar de MiB, a conversão será recusada. Use o sistema antigo para copiar seus arquivos.
:::

Se quiser migrar uma sessão, conclua a exportação descrita abaixo **antes de reutilizar a unidade antiga**. Se você tiver apenas uma unidade USB, faça um backup do [dispositivo inteiro](Backing-Up-MiniOS-pt-BR) usando outro sistema. Gravar a nova ISO pode apagar toda a unidade, incluindo sessões e arquivos comuns.

<a id="2-install-and-test-the-new-release"></a>
### 2. Instale e teste a nova versão

1. Verifique a [compatibilidade de hardware](Hardware-Compatibility-pt-BR) e escolha uma edição e arquitetura. Baixe a ISO e o arquivo correspondente da mesma `.iso.sha256` [MiniOS versão](https://github.com/minios-linux/minios-live/releases). [Verifique o download](Verifying-Downloads-pt-BR) antes de gravar a imagem.
2. Desconecte a unidade antiga e o backup antes de gravar a nova unidade. Confira o modelo e a capacidade do dispositivo de destino. Escolha um [método de instalação](Installation-Methods-pt-BR). Para manter as sessões numeradas e os `.sb` módulos, escolha **Live** em [Instalador do MiniOS](MiniOS-Installer-pt-BR) e use um dispositivo de armazenamento gravável.
3. Inicialize pela nova unidade com **Iniciar sem salvar**. Execute `cat /etc/minios-release` e confira se a versão e a edição correspondem à imagem escolhida. Teste a tela, a rede, o som e o acesso aos discos. As alterações feitas nesta inicialização temporária serão perdidas.
4. Reinicie e escolha **Iniciar nova sessão**. Crie um arquivo de teste no diretório pessoal, salve a sessão se necessário e reinicie na mesma sessão. Confira se o arquivo ainda está lá antes de restaurar seus dados.

<a id="3-restore-your-files-and-applications"></a>
### 3. Restaure seus arquivos e aplicativos

Comece pelos arquivos pessoais. Reinstale os aplicativos no novo sistema, feche-os e restaure apenas as configurações de que precisa. Por exemplo, restaure um perfil do navegador em vez de substituir todo o conteúdo de `~/.config`. Essa abordagem funciona mesmo que a sessão antiga seja incompatível.

Reaplique individualmente as alterações de inicialização e configuração aos novos arquivos. Mantenha o kernel, o initramfs e os módulos básicos da mesma versão. Antes de desativar a unidade antiga, reinicie o sistema com apenas a nova unidade conectada. Abra seus documentos, verifique seus aplicativos e confirme que as novas alterações continuam após uma reinicialização.

<a id="optional-recover-a-saved-session"></a>
## Opcional: recuperar uma sessão salva

Se você precisar de mais do que arquivos individuais, tente fazer isso em uma **cópia**. Mantenha a sessão nova como alternativa. Estas etapas exigem o Session Manager e uma sessão compatível e inativa.

Na unidade antiga, selecione **Iniciar sem salvar** (chamada **Iniciar do zero** nas versões anteriores). Confira novamente o número da sessão:

```bash
sudo minios-session list
```

O exemplo a seguir exporta a sessão 3 para uma unidade separada montada em `/media/live/BACKUP`. Substitua pelo seu número e ponto de montagem.

```bash
sudo minios-session export 3 /media/live/BACKUP/session-3.tar.zst
```

O arquivo contém **arquivos sem criptografia**, mesmo que a sessão tenha usado LUKS. Proteja o backup. Por padrão, a importação cria uma sessão sem criptografia. Se precisar de criptografia, selecione LUKS explicitamente, conforme descrito em [Sessões e persistência](Sessions-and-Persistence-pt-BR).

Inicialize pela nova unidade, monte o backup e tente uma importação normal:

```bash
sudo minios-session import /media/live/BACKUP/session-3.tar.zst
```

Se a versão, a edição ou o sistema de arquivos union forem diferentes, a importação normal poderá recusar o arquivo. Você pode voltar ao método de restauração de arquivos acima. Para tentar importar o arquivo em uma sessão separada apesar da incompatibilidade, use:

```bash
sudo minios-session import /media/live/BACKUP/session-3.tar.zst --auto-convert
```

`--auto-convert` seleciona um modo de armazenamento adequado. Isso **não** atualiza o software na sessão. Anote o número da sessão **nova** exibido após a conclusão. Reinicie, abra **Escolher uma sessão salva** e selecione esse número. Se aparecer um aviso de incompatibilidade, você poderá voltar à lista ou redefinir a cópia importada:

- **Redefinir, manter dados** remove os aplicativos instalados pelo sistema e redefine as configurações comuns do sistema. Escolha esta opção se não tiver certeza de que as configurações antigas ainda se aplicam.
- **Redefinir, manter configurações** remove os aplicativos instalados pelo sistema, mas mantém as configurações do sistema. Use esta opção somente se souber que essas configurações ainda se aplicam.

As duas opções mantêm `/home`, `/root`, contas, senhas e configurações pessoais. A redefinição precisa de espaço para uma segunda cópia dos dados mantidos. Se as configurações antigas causarem problemas, inicialize pela sessão nova e restaure os arquivos seletivamente.

<a id="updating-live-modules-and-the-kernel"></a>
## Atualização de módulos em execução e do kernel

Você pode substituir módulos personalizados individuais sem alterar a versão MiniOS. Recompile os módulos que contêm registros de pacotes para o sistema de destino. Não misture um arquivo de status legado `dpkg` com registros por pacote. Teste os módulos que contêm apenas dados um de cada vez. Consulte [Gerenciar módulos](Managing-Modules-pt-BR).

Para atualizar o kernel em execução, mantenha o módulo do kernel, `vmlinuz` e o initramfs juntos. Instalar um `linux-image` pacote com o APT em uma sessão ativa não atualiza o kernel iniciado pelo carregador de inicialização. Siga [Gerenciar kernels](Managing-Kernels-pt-BR).
