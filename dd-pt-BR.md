<a id="dd"></a>
# dd

`dd` é uma ferramenta de linha de comando versátil para cópia bit a bit de dados entre arquivos e dispositivos. É mais comumente utilizada para gravar imagens ISO em drives USB, criar backups e realizar recuperação de dados.

<a id="important"></a>
## Importante

**Atenção:** Selecionar o dispositivo incorreto resultará em perda de dados! Sempre confira cuidadosamente o drive selecionado e faça backup dos dados importantes.

<a id="drive-requirements"></a>
## Requisitos do Drive

<a id="drive-size"></a>
### Tamanho do Drive

Consulte o [Guia de Compatibilidade de Hardware](Hardware-Compatibility-pt-BR) para requisitos detalhados de sistema e tamanhos de drive.

<a id="preparation"></a>
## Preparação

1. Identifique seu drive USB:
   - **Linux:** `lsblk` ou `sudo fdisk -l`
   - **macOS:** `diskutil list`

2. Desmonte o drive:
   - **Linux:** `sudo umount /dev/sdX*`
   - **macOS:** `sudo diskutil unmountDisk /dev/diskX`

<a id="creating-bootable-usb-drive"></a>
## Criando um Pendrive USB Bootável

**Linux:**
```bash
sudo dd if=MiniOS.iso of=/dev/sdX bs=4M status=progress conv=fsync
```

**macOS:**
```bash
sudo dd if=MiniOS.iso of=/dev/diskX bs=4m
```

**Substitua:**
- `MiniOS.iso` - caminho para o seu arquivo ISO
- `/dev/sdX` - seu drive USB (ex.: `/dev/sdb`)

<a id="result-and-persistence"></a>
## Resultado e persistência

`dd` realiza uma gravação bruta da imagem: ele copia o layout ISO para todo o dispositivo de destino. Não cria uma partição ext4 no espaço não utilizado, não cria uma sessão de persistência e não executa uma implantação do Instalador do MiniOS.

A persistência só é habilitada quando uma entrada de boot ou linha de comando do kernel solicita, e ainda assim requer armazenamento gravável adequado. Consulte [Modos de Boot](Boot-Modes-pt-BR) e [Persistência no Initrd](Persistence-Internals-pt-BR) antes de confiar em alterações salvas.
