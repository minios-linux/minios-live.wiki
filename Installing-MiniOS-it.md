<a id="installing-minios"></a>
# Installazione di MiniOS

Questa guida descrive i diversi modi per installare MiniOS su dispositivi di archiviazione.

<a id="1-download-the-minios-iso-file"></a>
## 1. Scarica il file ISO di MiniOS

- Scarica il file ISO di MiniOS dal sito ufficiale.

<a id="2-create-a-bootable-drive"></a>
## 2. Crea un'unità avviabile

Scegli uno dei seguenti metodi:

- [Metodo originale](Original-Method-it)
- [Utilizzando Rufus](Rufus-it) (Windows) (Consigliato)
- [Utilizzando UNetbootin](UNetbootin-it) (Windows/Linux/MacOS)
- [Utilizzando Ventoy](Ventoy-it) (Windows/Linux) (Consigliato)
- [Utilizzando Balena Etcher](Balena-Etcher-it) (Windows/Linux/MacOS) (Consigliato)
- [Utilizzando `dd`](dd-it) (Linux/MacOS) (Consigliato)
- [Utilizzando Drive Utility](Drive-Utility-it) (Linux) (Consigliato)
- [Utilizzando MiniOS Installer](MiniOS-Installer-it) (Consigliato, solo MiniOS)

<a id="3-booting-from-the-drive"></a>
## 3. Avvio dall'unità

1.  Riavvia il computer.
2.  Seleziona l'unità avviabile dal menu di avvio del computer per eseguire l'avvio.

<a id="4-notes"></a>
## 4. Note

- Il boot installer non supporta il multiboot; solo MiniOS sarà avviabile dall'unità.
- Il disco deve utilizzare lo schema di partizionamento `msdos` (usa MBR, non GPT).
- L'unità deve essere formattata con uno dei file system supportati: FAT32, NTFS, ext2, ext3, ext4, btrfs.

---


**Promemoria:** Il metodo di installazione originale non è più quello principale consigliato, poiché può risultare difficile per utenti alle prime armi. Utilizzando Balena Etcher, `dd` o Drive Utility, la partizione per il salvataggio delle modifiche verrà creata automaticamente.
