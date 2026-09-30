<a id="balena-etcher"></a>
# Balena Etcher

Balena Etcher è un pratico programma multipiattaforma per scrivere immagini ISO su unità USB. Adatto per Windows, macOS e Linux.

<a id="important"></a>
## Importante

**Attenzione:** La selezione errata del dispositivo comporterà la perdita dei dati! Controlla sempre con attenzione l’unità selezionata ed esegui il backup dei dati importanti.

<a id="drive-requirements"></a>
## Requisiti dell’unità

<a id="drive-size"></a>
### Dimensione dell’unità

Consulta la [Guida alla compatibilità hardware](Hardware-Compatibility-it) per i requisiti di sistema dettagliati e le dimensioni delle unità.

<a id="preparation"></a>
## Preparazione

1. Scarica Balena Etcher dal [sito ufficiale](https://www.balena.io/etcher/)
2. Installa il programma sul tuo sistema operativo
3. Collega l’unità USB

<a id="creating-bootable-usb-drive"></a>
## Creazione di una chiavetta USB avviabile

1. Avvia Balena Etcher
2. Seleziona l’immagine ISO di MiniOS:
   - Clicca su "Flash from file"
   - Specifica il percorso del file ISO
3. Seleziona l’unità USB di destinazione:
   - Clicca su "Select target"
   - Verifica modello e dimensione del dispositivo
4. Avvia la scrittura:
   - Clicca su "Flash!"
   - Attendi il completamento del processo (5–15 minuti)

<a id="result-and-persistence"></a>
## Risultato e persistenza

Etcher esegue una scrittura raw dell’immagine: copia la struttura dell’ISO sull’intero dispositivo di destinazione. Non crea una partizione ext4 nello spazio inutilizzato, non crea una sessione di persistenza e non esegue un deployment tramite Installatore MiniOS.

La persistenza viene abilitata solo quando una voce di avvio o una riga di comando del kernel la richiede, e richiede comunque uno spazio di archiviazione scrivibile adeguato. Consulta [Modalità di avvio](Boot-Modes-it) e [Persistenza Initrd](Persistence-Internals-it) prima di fare affidamento sulle modifiche salvate.
