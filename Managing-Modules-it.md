<a id="managing-modules"></a>
# Gestione dei moduli

Il Gestore moduli MiniOS è l'applicazione grafica per ispezionare, creare e gestire i moduli MiniOS `.sb`. Dispone di due aree di lavoro: **Moduli** per la composizione del sistema e **Crea** per la creazione di nuovi moduli.

Avvialo dal menu delle applicazioni oppure esegui:

```bash
minios-module-manager
```

L'applicazione viene eseguita come utente desktop. Richiede l'autenticazione amministratore solo quando necessario per l'operazione richiesta.

<a id="running-now-and-next-boot"></a>
## In esecuzione ora e al prossimo avvio

L'area di lavoro Moduli mantiene due viste separate:

- **In esecuzione ora** è l'insieme ordinato dei moduli che attualmente compongono il sistema attivo.
- **Prossimo avvio** è l'insieme ordinato selezionato dalle attuali regole di avvio MiniOS.

Modificare una vista non cambia silenziosamente l'altra. Ad esempio, **Attiva per questa sessione** riguarda solo il sistema in esecuzione, mentre **Aggiungi al prossimo avvio** copia un modulo nell'archivio persistente dei moduli senza attivarlo subito.

Per le regole autorevoli di avvio, inclusi i livelli sorgente candidati, la sostituzione esatta del basename, l'ordinamento numerico e i filtri `load=`, `noload=` e `bext=`, consulta [Caricamento moduli Initrd](Module-Loading-it). Questa guida spiega anche perché In esecuzione ora e Prossimo avvio possono differire.

L'attivazione e la disattivazione a runtime sono disponibili solo quando il filesystem root utilizza attualmente AUFS. Non sono disponibili su un root OverlayFS, anche se il kernel supporta AUFS. I moduli di base non possono essere disattivati tramite l'applicazione.

Le modifiche per il prossimo avvio sono disponibili solo quando MiniOS trova uno storage per moduli adatto, durevole e scrivibile. I moduli di base e quelli su storage in sola lettura o volatile non possono essere rimossi. I filtri di avvio come `load`, `noload` e `bext` determinano comunque quali moduli vengono selezionati.

<a id="inspecting-a-module"></a>
## Ispezione di un modulo

Seleziona un modulo per visualizzare il suo sorgente, la dimensione compressa e il contenuto del filesystem. Se il file di origine è disponibile, **Estrai in cartella** crea una nuova directory contenente i file del modulo.

L'ispezione non richiede privilegi di amministratore. **Estrai in cartella** richiede l'autenticazione amministrativa per poter mantenere proprietari, permessi e file speciali. L'estrazione non sovrascrive mai una destinazione esistente né modifica il modulo sorgente.

Puoi anche aprire un file locale `.sb` dal gestore file. L'apertura di un file ne consente solo l'ispezione; non lo attiva né lo aggiunge a Next Boot.

<a id="creating-a-module"></a>
## Creazione di un modulo

L'area di lavoro Crea utilizza un flusso **Configura**, **Rivedi**, **Esegui**, e **Risultato**. Un modulo creato con successo rimane un file nella posizione di output. Non viene attivato né aggiunto automaticamente a Next Boot.

I metodi disponibili sono:

- **Pacchetti** installa pacchetti dai repository e file locali selezionati `.deb`, incluse le relative dipendenze, in un ambiente di build isolato MiniOS. L'installazione dei pacchetti richiede l'autenticazione amministrativa.
- **Script di installazione** esegue uno script revisionato senza terminale interattivo. Una cartella seed opzionale può fornire file iniziali. Lo script viene eseguito con privilegi di amministratore ma non viene memorizzato nel modulo risultante.
- **Chroot interattivo** apre una shell root temporanea nel terminale integrato. Digita `exit` al termine, quindi crea il modulo, riapri la shell o scarta le modifiche. Chiudere o annullare la sessione non modifica il sistema in esecuzione.
- **Cartella** crea un pacchetto con il contenuto di una directory esistente. La directory sorgente non viene annidata all'interno del modulo. Il flusso grafico richiede l'autenticazione amministrativa per leggere file protetti e preservare gli attributi del filesystem; la sorgente rimane invariata. Le cartelle estratte con la conservazione della proprietà vengono riconosciute automaticamente e mantengono i loro proprietari. Per una cartella estratta in precedenza senza record di origine, seleziona **Mantieni proprietà sorgente** se è necessario conservare i proprietari.
- **Modifiche della sessione corrente** cattura file idonei e cancellazioni dal layer scrivibile della sessione attuale. Utilizza la policy standard MiniOS `savechanges`, che esclude log, cache, dati di avvio e percorsi runtime temporanei. La lettura dell'intero layer scrivibile richiede l'autenticazione amministrativa.

Scegli un nuovo percorso di output per ogni flusso di lavoro. I file esistenti non vengono mai sovrascritti. Stato di avanzamento e diagnostica backend restano visibili durante l'operazione, e la cattura della sessione corrente può essere annullata.

Per altre cartelle, il flusso Cartella predefinito cambia gli ID utente e gruppo ordinari (1000–60000) in root al di fuori di `/home` e `/opt`, mantiene gli ID di sistema e rende di proprietà root le directory principali standard. La proprietà persa durante una precedente estrazione senza privilegi non può essere recuperata da questa opzione.

Modifiche della sessione corrente è pensato per una cattura standard comoda, non per la revisione di ogni percorso incluso. Un layer scrivibile attivo può contenere dati personali o riservati. Per policy di privacy esplicite `exact`, `clean`, o selezionate per percorso, usa il flusso da riga di comando `savechanges` descritto in [Cattura modifiche della sessione corrente](Managing-Modules-it#capture-current-session-changes).

<a id="drag-and-drop"></a>
## Drag and drop

Il drag and drop serve solo per compilare un campo di input o aprire l'ispezione:

- Un modulo apre i suoi dettagli.
- I file `.deb` vengono aggiunti a Pacchetti.
- Una directory viene selezionata per Cartella.
- Un altro file regolare viene selezionato come Script di installazione.

Il trascinamento di un elemento non esegue codice né modifica In esecuzione ora o Prossimo avvio.

<a id="related-documentation"></a>
## Documentazione correlata

- [Creazione dei moduli](Managing-Modules-it#creating-modules)
- [Caricamento moduli initrd](Module-Loading-it)
- [Modalità di avvio](Boot-Modes-it)
- [Composizione di immagini ISO da riga di comando](Creating-Custom-MiniOS-Images-it#composing-minios-iso-images-from-the-command-line)
- [Parametri di avvio](Boot-Parameters-it)

<a id="creating-modules"></a>
## Creazione dei moduli

I moduli MiniOS sono immagini del filesystem SquashFS di sola lettura, convenzionalmente denominate con l'estensione `.sb`. All'avvio, MiniOS ordina i moduli selezionati in un filesystem root stratificato. I file in uno strato con priorità superiore possono integrare o nascondere i file degli strati inferiori. Questa pipeline live modulare è parte dell'architettura caratteristica di MiniOS, descritta in [Informazioni su MiniOS](About-MiniOS-it) e [Modalità di avvio](Boot-Modes-it). Dopo la conversione nativa, la root stratificata `.sb` viene sostituita da un filesystem Debian classico e scrivibile. Il software di gestione dei moduli MiniOS viene rimosso poiché i flussi di lavoro dei moduli non sono più applicabili, mentre l'ambiente desktop selezionato e le normali applicazioni restano installati come pacchetti standard.

Questa guida documenta gli attuali flussi di lavoro a riga di comando degli strumenti MiniOS. Per l'applicazione grafica, consulta [Gestore moduli MiniOS](Managing-Modules-it). Per il processo completo di creazione delle immagini e l'architettura di sistema, vedi [Building MiniOS](Building-MiniOS-it). Le liste di pacchetti utilizzate durante la creazione di MiniOS sono descritte nella [documentazione CondinAPT](CondinAPT-it).

<a id="safety-and-privilege-boundaries"></a>
### Sicurezza e limiti dei privilegi

Non tutte le operazioni sui moduli richiedono root:

| Operazione | Privilegio |
|---|---|
| Elenca moduli attivi ora o al prossimo avvio con `sb` | Senza root |
| Ispeziona un modulo con `sb inspect` | Senza root |
| Conversione a riga di comando ordinaria `dir2sb` e `sb2dir` conversione | Senza root |
| Mantieni proprietà o consenti file speciali durante la conversione | Root |
| Build con `apt2sb`, `script2sb`, o `chroot2sb` | Root |
| Cattura la sessione con `savechanges` | Root |
| Attiva, disattiva, aggiungi a Next Boot o rimuovi da Next Boot | Root |

I builder utilizzano un'unione isolata e non installano pacchetti o modifiche tramite script nel root in esecuzione. La creazione inoltre non attiva il risultato né lo seleziona per il prossimo avvio.

I flussi grafici Cartella ed Estrai in cartella richiedono l'autenticazione amministrativa per gestire file protetti e preservare gli attributi del filesystem.

I converter e i builder attuali utilizzano la pubblicazione senza sovrascrittura. Un target già esistente, incluso un link simbolico, non viene sovrascritto. Scegli un nuovo percorso di output o rimuovi manualmente il vecchio output dopo averlo verificato.

Usa l'output `--help` di ciascun comando come riferimento alla versione installata. Le opzioni di compressione standard del builder sono `zstd` (predefinita), `gzip`, `lzo`, e `xz`; `dir2sb` supporta anche `lz4`.

<a id="module-names-and-filter-levels"></a>
### Nomi dei moduli e livelli di filtro

I nomi iniziano spesso con un numero come `06-browser.sb` perché l'ordine dei layer influisce sulla risoluzione dei conflitti. Un modulo dovrebbe contenere percorsi relativi alla root di sistema, come `usr/bin/example`, e non una directory aggiuntiva che contiene quell'albero.

Per i livelli sorgente candidati esatti, il comportamento in caso di collisione del basename, l'ordinamento numerico e le semantiche di `bext=`, `load=` e `noload=`, consulta [Caricamento moduli Initrd](Module-Loading-it). In particolare, usa un basename univoco a meno che il modulo non sia destinato a sostituire lo slot omonimo da un livello sorgente precedente.

L'opzione `--level LEVEL` su `apt2sb`, `script2sb` e `chroot2sb` limita i layer di base utilizzati per costruire l'unione di build. Con `--level 3`, vengono usati i layer numerati fino a `03` e quelli con numerazione superiore vengono filtrati. Questo può rendere un modulo meno dipendente dai layer opzionali superiori, al costo di includere più dipendenze nel risultato.

<a id="create-a-module-from-packages"></a>
### Crea un modulo da pacchetti

`apt2sb` installa pacchetti dai repository o file locali `.deb` leggibili in un'unione di build privata e cattura il risultato. Richiede una sessione live MiniOS supportata e privilegi root.

```bash
sudo apt2sb install chromium chromium-sandbox
sudo apt2sb install -y --level 3 -n 06-browser.sb chromium chromium-sandbox
sudo apt2sb install -y --no-install-recommends ./example_amd64.deb -n 06-example.sb
```

Senza `--name`, il nome di output viene derivato dal primo pacchetto. Opzioni APT utili includono `--install-recommends`, `--no-install-recommends`, `--install-suggests`, `--no-install-suggests`, `--allow-downgrades` e `--target-release RELEASE`. L'opzione target-release si applica solo a `install`.

Per catturare gli aggiornamenti dei pacchetti già installati:

```bash
sudo apt2sb upgrade -y -n upgrades.sb
```

<a id="create-a-module-from-a-script"></a>
### Crea un modulo da uno script

`script2sb` copia uno script di installazione in una chroot privata, lo rende eseguibile, lo esegue come root senza terminale interattivo, lo rimuove e acquisisce le modifiche risultanti al filesystem. Se lo script fallisce, non viene creato alcun modulo.

```bash
sudo script2sb --script ./install-example.sh -n 06-example.sb
sudo script2sb --script ./install-example.sh --directory ./seed-root --level 3 -n 06-example.sb
```

L'opzione `--directory DIR` copia tutti i contenuti della sorgente, inclusi i file nascosti, nella root del modulo prima dell'esecuzione dello script. Organizza la directory seed come un albero del filesystem:

```text
seed-root/
`-- usr/
    `-- share/
        `-- applications/
            `-- example.desktop
```

Controlla lo script prima di eseguirlo. Viene eseguito con privilegi di amministratore e può lanciare comandi arbitrari. Usa `chroot2sb` invece se l'installazione richiede prompt o interventi manuali.

<a id="create-a-module-interactively"></a>
### Crea un modulo in modo interattivo

`chroot2sb` crea una build union privata e apre una shell root al suo interno. Installa pacchetti o modifica file, quindi esci dalla shell per acquisire le modifiche:

```bash
sudo chroot2sb --level 3 -n 06-custom.sb
sudo chroot2sb --directory ./seed-root -c xz -n 06-custom.sb
```

I comandi inseriti nella shell non vengono rieseguiti al caricamento del modulo; il modulo è uno snapshot dello stato risultante del filesystem. La cronologia della shell viene rimossa dal risultato. Se non viene fornito un nome, quello generato utilizza data e ora correnti.

Il ciclo di vita suddiviso `prepare`, `shell`, `finish` e `cancel` esiste per le interfacce grafiche protette. Per l'uso normale da terminale, utilizza il comando interattivo singolo mostrato sopra.

<a id="create-a-module-from-a-directory"></a>
### Crea un modulo da una directory

`dir2sb` crea un pacchetto con il contenuto di una directory preparata in un nuovo modulo. Sono richiesti entrambi gli argomenti:

```bash
dir2sb my-app-root 06-my-app.sb
dir2sb --comp xz my-app-root 06-my-app-xz.sb
```

La conversione ordinaria non richiede root. La sorgente rimane invariata, gli ID utente e gruppo ordinari (1000–60000) vengono cambiati in root al di fuori di `/home` e `/opt`, gli ID di sistema vengono mantenuti e le directory principali standard diventano di proprietà root. I nodi di dispositivo, i socket e i FIFO vengono rifiutati e il target non viene mai sovrascritto. `--keep-ownership` mantiene tutti i proprietari della sorgente e `--allow-special` consente i file speciali; entrambe richiedono i privilegi di root.

`sb2dir` scrive `.minios-module-origin.json` nella directory estratta. Se l'estrazione ha mantenuto la proprietà, `dir2sb` riconosce questo record e preserva automaticamente proprietari e file speciali durante il reimpacchettamento; il record stesso non viene incluso nel nuovo modulo. Una directory estratta senza la conservazione della proprietà non può essere reimpacchettata, perché i proprietari originali non sono più noti. Estrai nuovamente il modulo originale con le opzioni privilegiate.

<a id="capture-current-session-changes"></a>
### Acquisisci le modifiche della sessione corrente

`savechanges` legge il layer scrivibile autorevole di una sessione MiniOS in esecuzione. Richiede i privilegi di root perché quel layer può contenere file accessibili solo da root. La posizione predefinita delle modifiche viene rilevata automaticamente:

```bash
sudo savechanges session-changes.sb
sudo savechanges --comp xz session-changes-xz.sb
```

Senza `--profile`, la policy storica MiniOS esclude directory vuote, cache, log, dati di avvio, percorsi runtime, pseudo-filesystem e file di sessione e di sistema selezionati. Questo è comodo per la creazione tradizionale di moduli, ma non rappresenta una garanzia esplicita di privacy.

I profili espliciti sono:

- `exact` conserva le modifiche rappresentabili, inclusi dati utente, log, cache, file di identità, credenziali e metadati di eliminazione supportati. Rifiuta oggetti filesystem non supportati invece di perderli silenziosamente.
- `clean` utilizza una allowlist di percorsi strettamente orientata al software. Esclude dati home e root, log, cache, identità, configurazione di rete, credenziali, configurazione di sistema arbitraria e `/usr/local`. Riduce l'esposizione della privacy ma non può garantire che un file software consentito non contenga segreti.
- `selected` include solo percorsi relativi verificati da un file di inventario e selezione. Le esclusioni esplicite hanno la precedenza. Questo è il profilo appropriato quando il modulo deve contenere solo un sottoinsieme controllato delle modifiche di sessione.

Esempi:

```bash
sudo savechanges --profile exact exact-session.sb
sudo savechanges --profile clean --comp xz software-session.sb
sudo savechanges --inventory-json session-inventory.json
sudo savechanges --profile selected --selection selection.json selected-session.sb
```

Un file di selezione ha questa struttura JSON rigorosa:

```json
{
  "product_kind": "minios-session-selection",
  "schema_version": 1,
  "include_paths": ["etc/default", "opt/my-app"],
  "exclude_paths": ["opt/my-app/private"]
}
```

I percorsi sono normalizzati, non vuoti e relativi alla root delle modifiche. Genera e verifica prima l'inventario; ogni inclusione deve corrispondere ai dati dell'inventario. L'inventario registra metadati come percorso, tipo, categoria, sensibilità e dimensione, ma non legge né emette contenuti dei file, destinazioni di link simbolici o valori segreti. Gli output e gli inventari dei profili espliciti sono in modalità `0600`; i moduli con policy legacy sono in modalità `0644`.

L'acquisizione della sessione può mantenere le eliminazioni di file supportate e l'opacità delle directory per il backend attivo AUFS o OverlayFS. Sono esclusi i mount runtime, filesystem annidati, bookkeeping delle union e l'output stesso. Un target esistente non viene mai sostituito.

<a id="inspect-and-extract-modules"></a>
### Ispeziona ed estrai moduli

Ispeziona un modulo senza montarlo o estrarlo:

```bash
sb inspect 06-example.sb
sb inspect 06-example.sb --json
```

L'ispezione non richiede root e funziona anche al di fuori di una sessione MiniOS attiva.

Estrai un modulo in una nuova directory:

```bash
sb2dir 06-example.sb example-root
```

L'estrazione ordinaria non richiede root e non modifica la sorgente. La directory di destinazione non deve esistere. I file speciali vengono rifiutati a meno che `--allow-special` sia richiesto con privilegi sufficienti.

Per una directory che può essere reimpacchettata fedelmente, estrai con privilegi amministrativi e mantieni proprietà e file speciali:

```bash
sudo sb2dir --keep-ownership --allow-special 06-example.sb example-root
```

L'estrazione registra l'origine del modulo in `.minios-module-origin.json` all'interno della nuova directory. L'estrazione senza privilegi registra che la proprietà non è stata mantenuta; tale directory non può essere reinserita in `dir2sb`. Conserva il record di origine con un'estrazione privilegiata fino al reimpacchettamento.

Le directory prodotte dagli attuali `sb2dir` sono directory ordinarie. `rmsbdir`, `sb rm`, e `sb rmdir` sono comandi di compatibilità obsoleti che rifiutano sempre la rimozione; non smontano né eliminano ricorsivamente nulla. Controlla un percorso estratto e il suo contenuto prima di rimuoverlo con gli strumenti standard del filesystem.

<a id="manage-running-and-next-boot-modules"></a>
### Gestisci moduli attivi e al prossimo avvio

Running Now e Next Boot sono composizioni indipendenti. Vedi [costruzione delle unioni e attivazione a runtime](Module-Loading-it#union-construction) per il confine tra avvio e runtime e perché le due liste possono differire.

Elenca i moduli che compongono effettivamente la root AUFS o OverlayFS corrente, dal livello di priorità più basso al più alto:

```bash
sb list
sb list --json
```

Elenca i moduli selezionati dalle regole di avvio correnti:

```bash
sb next-boot
sb next-boot --json
```

Queste interrogazioni non richiedono root. Le regole canoniche [tier dei candidati e regole di sostituzione](Module-Loading-it#candidate-tiers) determinano quale sorgente fornisce ogni basename di Next Boot.

Per rendere disponibile un modulo utente al prossimo avvio:

```bash
sudo sb next-boot add 50-extra.sb
```

MiniOS utilizza uno storage scrivibile durevole idoneo, prepara e valida la copia e la pubblica in modo atomico senza sostituire un modulo esistente. Il nome file deve rispettare i filtri di avvio attuali. Rimuovi un modulo utente selezionato usando esattamente il suo basename:

```bash
sudo sb next-boot remove 50-extra.sb
```

La rimozione viene rifiutata per i moduli base e per quelli su sorgenti di sola lettura o volatili.

L'attivazione a runtime è un'operazione separata e valida solo per la sessione:

```bash
sudo sb activate 50-extra.sb
sudo sb deactivate 50-extra.sb
```

Attivazione e disattivazione funzionano solo quando `/` è attualmente una unione AUFS. Non sono disponibili su OverlayFS, e il solo supporto kernel AUFS non è sufficiente. Nessun comando modifica Next Boot.

Il dispatcher di conversione di compatibilità richiede entrambi gli argomenti:

```bash
sudo sb conv my-app-root 06-my-app.sb
sudo sb conv 06-my-app.sb example-root
```

L'uso diretto di `dir2sb` e `sb2dir` è preferibile perché la conversione ordinaria può essere eseguita senza root.

<a id="related-documentation-1"></a>
### Documentazione correlata

- [Gestore moduli MiniOS](Managing-Modules-it)
- [Caricamento moduli initrd](Module-Loading-it)
- [Modalità di avvio](Boot-Modes-it)
- [Ricostruzione delle immagini ISO](Creating-Custom-MiniOS-Images-it)
- [Compilazione MiniOS](Building-MiniOS-it)
- [Parametri di avvio](Boot-Parameters-it)
