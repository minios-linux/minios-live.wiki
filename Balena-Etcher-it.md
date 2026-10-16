<a id="balena-etcher"></a>
# Balena Etcher

Balena Etcher è un pratico programma multipiattaforma per scrivere immagini ISO su unità USB. È compatibile con Windows, macOS e Linux.

<a id="important"></a>
## Importante

**Attenzione:** La selezione di un dispositivo errato comporta la perdita dei dati. Controlla sempre due volte l'unità selezionata e fai un backup dei dati importanti.

<a id="drive-requirements"></a>
## Requisiti dell'unità

<a id="drive-size"></a>
### Dimensioni dell'unità

Consulta [la guida alla compatibilità hardware](Hardware-Compatibility-it) per i requisiti di sistema dettagliati e le dimensioni delle unità.

<a id="preparation"></a>
## Preparazione

1. Scarica Balena Etcher dal [sito ufficiale](https://www.balena.io/etcher/)
2. Installa il programma sul tuo sistema operativo
3. Collega l'unità USB

<a id="creating-bootable-usb-drive"></a>
## Creazione di un'unità USB avviabile

1. Avvia Balena Etcher
2. Seleziona l'immagine ISO MiniOS:
   - Fai clic su "Flash from file"
   - Specifica il percorso del file ISO
3. Seleziona l'unità USB di destinazione:
   - Fai clic su "Select target"
   - Controlla il modello e la capacità del dispositivo
4. Avvia la scrittura:
   - Fai clic su "Flash!"
   - Attendi il completamento del processo (5–15 minuti)

<a id="result-and-persistence"></a>
## Risultato e persistenza

Etcher scrive l'immagine in modalità raw: copia la struttura dell'ISO sull'intero dispositivo di destinazione. Non crea una partizione ext4 nello spazio inutilizzato, non crea una sessione di persistenza e non esegue il deployment dell'Installatore MiniOS.

La persistenza viene abilitata solo quando una voce di avvio o la riga di comando del kernel la richiede e necessita comunque di spazio di archiviazione scrivibile adeguato. Consulta [Modalità di avvio](Boot-Modes-it) e [Persistenza initrd](Persistence-Internals-it) prima di fare affidamento sulle modifiche salvate.
