<a id="dd"></a>
# dd

`dd` è un'utilità da riga di comando versatile per la copia bit a bit dei dati tra file e dispositivi. È usato principalmente per scrivere immagini ISO su unità USB, creare backup e per il recupero dati.

<a id="important"></a>
## Importante

**Attenzione:** La selezione errata del dispositivo comporterà la perdita dei dati! Controlla sempre attentamente l'unità selezionata ed esegui il backup dei dati importanti.

<a id="drive-requirements"></a>
## Requisiti dell’unità

<a id="drive-size"></a>
### Dimensione dell’unità

Consulta la [Guida alla compatibilità hardware](Hardware-Compatibility-it) per i requisiti di sistema dettagliati e le dimensioni delle unità.

<a id="preparation"></a>
## Preparazione

1. Identifica la tua unità USB:
   - **Linux:** `lsblk` o `sudo fdisk -l`
   - **macOS:** `diskutil list`

2. Smonta l’unità:
   - **Linux:** `sudo umount /dev/sdX*`
   - **macOS:** `sudo diskutil unmountDisk /dev/diskX`

<a id="creating-bootable-usb-drive"></a>
## Creazione di una chiavetta USB avviabile

**Linux:**
```bash
sudo dd if=MiniOS.iso of=/dev/sdX bs=4M status=progress conv=fsync
```

**macOS:**
```bash
sudo dd if=MiniOS.iso of=/dev/diskX bs=4m
```

**Sostituisci:**
- `MiniOS.iso` - percorso del tuo file ISO
- `/dev/sdX` - la tua unità USB (ad es. `/dev/sdb`)

<a id="result-and-persistence"></a>
## Risultato e persistenza

`dd` esegue una scrittura raw dell’immagine: copia la struttura ISO sull’intero dispositivo di destinazione. Non crea una partizione ext4 nello spazio non utilizzato, non avvia una sessione di persistenza e non esegue il deploy dell’Installatore MiniOS.

La persistenza viene abilitata solo se richiesta da una voce di avvio o dalla riga di comando del kernel, e richiede comunque uno spazio di archiviazione scrivibile adeguato. Consulta [Modalità di avvio](Boot-Modes-it) e [Persistenza Initrd](Persistence-Internals-it) prima di fare affidamento sulle modifiche salvate.
