<a id="dd"></a>
# dd

`dd` é um utilitário versátil de linha de comando para copiar dados bit a bit entre arquivos e dispositivos. É usado principalmente para gravar imagens ISO em unidades USB, criar backups e recuperar dados.

<a id="important"></a>
## Importante

**Aviso:** A seleção incorreta do dispositivo resultará em perda de dados! Sempre confira novamente a unidade selecionada e faça backup dos dados importantes.

<a id="drive-requirements"></a>
## Requisitos da unidade

<a id="drive-size"></a>
### Tamanho da unidade

Consulte [Guia de compatibilidade de hardware](Hardware-Compatibility-pt-BR) para ver os requisitos detalhados do sistema e os tamanhos das unidades.

<a id="preparation"></a>
## Preparação

1. Identifique sua unidade USB:
   - **Linux:** `lsblk` ou `sudo fdisk -l`
   - **macOS:** `diskutil list`

2. Desmonte a unidade:
   - **Linux:** `sudo umount /dev/sdX*`
   - **macOS:** `sudo diskutil unmountDisk /dev/diskX`

<a id="creating-bootable-usb-drive"></a>
## Criar uma unidade USB inicializável

**Linux:**
```bash
sudo dd if=MiniOS.iso of=/dev/sdX bs=4M status=progress conv=fsync
```

**macOS:**
```bash
sudo dd if=MiniOS.iso of=/dev/diskX bs=4m
```

**Substitua:**
- `MiniOS.iso` - o caminho do arquivo ISO
- `/dev/sdX` - sua unidade USB (por exemplo, `/dev/sdb`)

<a id="result-and-persistence"></a>
## Resultado e persistência

`dd` faz uma gravação bruta da imagem: copia o layout ISO para todo o dispositivo de destino. Não cria uma partição ext4 no espaço não utilizado, não cria uma sessão de persistência nem realiza a implantação do Instalador do MiniOS.

A persistência só é ativada quando uma entrada de inicialização ou a linha de comando do kernel a solicita, e ainda exige armazenamento gravável adequado. Consulte [Modos de inicialização](Boot-Modes-pt-BR) e [Persistência do Initrd](Persistence-Internals-pt-BR) antes de confiar que as alterações serão salvas.
