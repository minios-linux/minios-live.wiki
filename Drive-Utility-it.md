<a id="drive-utility"></a>
# Utilità disco

Utilità disco è uno strumento grafico per scrivere immagini ISO MiniOS su unità USB.

**Installazione:** Disponibile di default in MiniOS, per altre distribuzioni vedi https://github.com/minios-linux/driveutility

<a id="important"></a>
## Importante

**Attenzione:** La selezione errata del dispositivo comporterà la perdita dei dati! Controlla sempre con attenzione l’unità selezionata ed esegui il backup dei dati importanti.

<a id="drive-requirements"></a>
## Requisiti dell’unità

<a id="drive-size-for-minios-writing"></a>
### Dimensione dell’unità (per scrittura MiniOS)

Consulta la [Guida alla compatibilità hardware](Hardware-Compatibility-it) per i requisiti di sistema dettagliati e le dimensioni delle unità.

<a id="supported-filesystems"></a>
### File system supportati

- **FAT32**: massima compatibilità
- **NTFS**: compatibilità con Windows
- **EXT4**: consigliato per Linux

<a id="launching-drive-utility"></a>
## Avvio di Utilità disco

**Dal menu delle applicazioni:**
1. Apri il menu → Sistema → "Utilità disco"

**Dal terminale:**
```bash
driveutility
```

<a id="creating-bootable-usb-drive"></a>
## Creazione di una chiavetta USB avviabile

1. **Seleziona la modalità "Scrivi"** nella finestra principale del programma
2. **Seleziona il file ISO di MiniOS:**
   - Clicca sul pulsante "Sfoglia" accanto al campo "Sorgente"
   - Trova e seleziona il file MiniOS.iso scaricato
3. **Seleziona l’unità di destinazione:**
   - Scegli la tua unità USB dall’elenco dei dispositivi
   - Verifica la selezione tramite dimensione e modello
4. **Avvia la scrittura:**
   - Clicca sul pulsante "Scrivi"
   - Conferma l’operazione: tutti i dati sull’unità verranno eliminati
5. **Attendi il completamento** - il processo richiederà alcuni minuti

<a id="result-and-persistence"></a>
## Risultato e persistenza

La modalità scrittura esegue una scrittura raw dell’immagine: copia la struttura dell’ISO sull’intero dispositivo di destinazione. Non crea una partizione ext4 nello spazio inutilizzato, non avvia una sessione di persistenza e non esegue il deployment tramite Installatore MiniOS. Le opzioni del filesystem sopra riportate si applicano alle operazioni di Utilità disco che formattano un filesystem, non alla struttura delle partizioni copiata tramite scrittura ISO.

La persistenza viene attivata solo quando una voce di avvio o una riga di comando del kernel la richiede, e richiede comunque uno spazio di archiviazione scrivibile adatto. Consulta [Modalità di avvio](Boot-Modes-it) e [Persistenza Initrd](Persistence-Internals-it) prima di fare affidamento sulle modifiche salvate.
