<a id="original-installation-method-windowslinux"></a>
# Metodo di Installazione Originale (Windows/Linux)

Il metodo di installazione originale di MiniOS prevede la copia diretta dei file di sistema sull’unità e l’installazione del bootloader. Questo metodo offre la massima flessibilità di configurazione e compatibilità con diversi tipi di supporti.

⚠️ **Nota**: Questo metodo funziona solo su Windows e Linux a causa dell’utilizzo del bootloader SYSLINUX.

<a id="important"></a>
## Importante

⚠️ **Attenzione:** La selezione errata del dispositivo comporterà la perdita dei dati! Controlla sempre con attenzione l’unità selezionata ed esegui il backup dei dati importanti.

<a id="drive-requirements"></a>
## Requisiti dell’Unità

<a id="drive-size"></a>
### Dimensione dell’Unità

Consulta la [Guida alla Compatibilità Hardware](Hardware-Compatibility-it#system-requirements) per i requisiti di sistema dettagliati e le dimensioni delle unità.

<a id="technical-requirements"></a>
### Requisiti Tecnici

- **File system**: FAT32, NTFS, ext2/3/4, Btrfs
- **Schema di partizionamento**: MBR
- ⚠️ **Avvio EFI**: Quando si utilizzano file system NTFS, exFAT o ext2/3/4, l’avvio in modalità EFI potrebbe non essere disponibile. Per il supporto EFI, si consiglia FAT32.

<a id="creating-bootable-usb-drive"></a>
## Creazione di una Chiavetta USB Avviabile

<a id="step-1-prepare-the-drive"></a>
### Passaggio 1: Preparare l’Unità

**Windows:**
1. Apri "Gestione Disco" (`Win+R` → `diskmgmt.msc`)
2. Trova la chiavetta USB → clic destro → "Elimina volume"
3. Clic destro sullo spazio non allocato → "Nuovo volume semplice"
4. Scegli il file system: FAT32 (consigliato) oppure NTFS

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
### Passaggio 2: Estrai e Copia i File

**Montaggio ISO:**

*Windows:*
- Clic destro sul file ISO → "Monta"

*Linux:*
```bash
sudo mkdir /mnt/minios-iso
sudo mount -o loop MiniOS.iso /mnt/minios-iso
```

**Copia dei File:**
1. **Trova la cartella `/minios/`** nell’ISO montata
2. **Copia l’intera cartella `/minios/`** nella root della chiavetta USB

<a id="step-3-install-bootloader"></a>
### Passaggio 3: Installa il Bootloader

Vai nella cartella `/minios/boot/` sull’unità e avvia l’installer:

**Windows:**
- Esegui `bootinst.bat` **come amministratore**

**Linux:**
```bash
cd /media/$USER/*/minios/boot/
chmod +x bootinst.sh
sudo ./bootinst.sh
```

<a id="automatic-change-persistence"></a>
## Persistenza Automatica delle Modifiche

Al primo avvio, MiniOS controllerà il tipo di file system dell’unità e tenterà di utilizzare la modalità di persistenza delle modifiche più ottimale:

- **ext2/3/4, Btrfs**: tenta di usare la modalità `native` (salvataggio diretto)
- **FAT32/NTFS**: utilizza la modalità `dynfilefs` (file dinamico)
- Quando la modalità native non è disponibile, passa automaticamente a dynfilefs

<a id="parameter-configuration-for-advanced-users"></a>
### Configurazione Parametri (per Utenti Avanzati)

Quando è necessaria una configurazione precisa della persistenza, è possibile utilizzare i parametri di avvio:

- `perchmode=native` - Salvataggio diretto sulla partizione (per ext4)
- `perchmode=dynfilefs` - File espandibile dinamicamente
- `perchmode=raw` - File a dimensione fissa  
- `perchsize=8000` - Dimensione dello spazio dati in MB

Dettagli nei [parametri di avvio](Boot-Parameters-it).
