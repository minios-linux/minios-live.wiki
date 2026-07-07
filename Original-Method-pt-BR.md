<a id="original-installation-method-windowslinux"></a>
# Método de Instalação Original (Windows/Linux)

O método original de instalação do MiniOS envolve copiar os arquivos do sistema diretamente para a unidade e instalar o bootloader. Esse método oferece máxima flexibilidade de configuração e compatibilidade com diversos tipos de mídia.

⚠️ **Nota**: Este método funciona apenas no Windows e Linux devido ao uso do bootloader SYSLINUX.

<a id="important"></a>
## Importante

⚠️ **Atenção:** Selecionar o dispositivo incorreto resultará em perda de dados! Sempre confira cuidadosamente a unidade selecionada e faça backup dos dados importantes.

<a id="drive-requirements"></a>
## Requisitos da Unidade

<a id="drive-size"></a>
### Tamanho da Unidade

Consulte o [Guia de Compatibilidade de Hardware](Hardware-Compatibility-pt-BR#system-requirements) para requisitos detalhados de sistema e tamanhos de unidade.

<a id="technical-requirements"></a>
### Requisitos Técnicos

- **Sistemas de arquivos**: FAT32, NTFS, ext2/3/4, Btrfs
- **Esquema de partição**: MBR
- ⚠️ **Inicialização EFI**: Ao usar sistemas de arquivos NTFS, exFAT ou ext2/3/4, a inicialização em modo EFI pode não estar disponível. Para suporte EFI, recomenda-se o uso de FAT32.

<a id="creating-bootable-usb-drive"></a>
## Criando Unidade USB Inicializável

<a id="step-1-prepare-the-drive"></a>
### Passo 1: Preparar a Unidade

**Windows:**
1. Abra o "Gerenciamento de Disco" (`Win+R` → `diskmgmt.msc`)
2. Localize o pen drive USB → clique com o botão direito → "Excluir Volume"
3. Clique com o botão direito no espaço não alocado → "Novo Volume Simples"
4. Escolha o sistema de arquivos: FAT32 (recomendado) ou NTFS

**Linux:**
```bash
<a id="identify-the-device"></a>
# Identify the device
lsblk

<a id="create-new-mbr-partition-table"></a>
# Create new MBR partition table
sudo fdisk /dev/sdX
<a id="in-fdisk-o-new-table-n-new-partition-p-primary-a-bootable-w-write"></a>
# In fdisk: o (new table), n (new partition), p (primary), a (bootable), w (write)

<a id="create-file-system"></a>
# Create file system
sudo mkfs.vfat -F 32 /dev/sdX1  # For FAT32
sudo mkfs.ext4 /dev/sdX1         # For ext4
```

<a id="step-2-extract-and-copy-files"></a>
### Passo 2: Extrair e Copiar Arquivos

**Montando o ISO:**

*Windows:*
- Clique com o botão direito no arquivo ISO → "Montar"

*Linux:*
```bash
sudo mkdir /mnt/minios-iso
sudo mount -o loop MiniOS.iso /mnt/minios-iso
```

**Copiando Arquivos:**
1. **Encontre a pasta `/minios/`** no ISO montado
2. **Copie toda a pasta `/minios/`** para a raiz do pen drive USB

<a id="step-3-install-bootloader"></a>
### Passo 3: Instalar o Bootloader

Acesse a pasta `/minios/boot/` na unidade e execute o instalador:

**Windows:**
- Execute `bootinst.bat` **como administrador**

**Linux:**
```bash
cd /media/$USER/*/minios/boot/
chmod +x bootinst.sh
sudo ./bootinst.sh
```

<a id="automatic-change-persistence"></a>
## Persistência Automática de Alterações

No primeiro boot, o MiniOS verificará o tipo de sistema de arquivos da unidade e tentará usar o modo de persistência de alterações mais adequado:

- **ext2/3/4, Btrfs**: tenta usar o modo `native` (salvamento direto)
- **FAT32/NTFS**: utiliza o modo `dynfilefs` (arquivo dinâmico)
- Quando o modo nativo não está disponível, alterna automaticamente para dynfilefs

<a id="parameter-configuration-for-advanced-users"></a>
### Configuração de Parâmetros (para Usuários Avançados)

Quando for necessária uma configuração precisa de persistência, é possível utilizar parâmetros de boot:

- `perchmode=native` - Salvamento direto na partição (para ext4)
- `perchmode=dynfilefs` - Arquivo expansível dinamicamente
- `perchmode=raw` - Arquivo de tamanho fixo  
- `perchsize=8000` - Espaço de armazenamento de dados em MB

Mais detalhes em [parâmetros de boot](Boot-Parameters-pt-BR).
