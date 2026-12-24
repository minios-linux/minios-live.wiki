<a id="moving-from-minios-511-or-600604-to-605"></a>
# Passaggio da MiniOS 5.1.1 o 6.0.0–6.0.4 a 6.0.5

La procedura di aggiornamento dipende dalla modalità di installazione, anche se avvii il sistema da un disco interno.

<a id="classic-native-installation-update-with-apt"></a>
## Installazione Classic (Native): aggiornamento con APT

**Non è necessario scaricare una nuova ISO, sostituire l'immagine o reinstallare il sistema.** Un'installazione Native si avvia da un file system root scrivibile e non usa più l'immagine MiniOS. Esegui:

```bash
sudo apt update
sudo apt upgrade
```

APT installerà gli aggiornamenti disponibili per i pacchetti installati dai repository abilitati. Le applicazioni aggiunte alla ISO 6.0.5 non vengono installate automaticamente solo perché incluse nell'immagine. Installa separatamente quelle che ti servono. **Se usi Native, puoi fermarti qui.**

<a id="modular-live-installation-move-to-a-new-image"></a>
## Installazione live modulare: passare a una nuova immagine

Se avvii da `.sb` moduli, puoi passare direttamente alla versione **6.0.5**. Non è necessario installare le versioni intermedie. Il metodo più sicuro consiste nel copiare 6.0.5 su una seconda unità USB, avviare una nuova sessione e trasferirvi i file. Non cancellare la vecchia unità finché non hai verificato che quella nuova funzioni.

Non è supportato alcun aggiornamento diretto, nemmeno dalla versione 6.0.4. `apt upgrade` modifica i pacchetti nel sistema attuale. Non sostituisce i moduli MiniOS in sola lettura né i file di avvio. Non copiare la directory `minios/` sopra quella vecchia.

<a id="1-save-your-work-on-the-old-system"></a>
## 1. Salva il lavoro sul vecchio sistema

Su un sistema live modulare, esegui questi comandi prima di spegnere il sistema per annotare la versione, l'edizione e la sessione corrente:

```bash
cat /etc/minios-release
sudo minios-session running
sudo minios-session list
```

1. Copia i tuoi documenti e tutti i file nascosti importanti, come i profili del browser e le chiavi SSH, su un altro dispositivo. Includi i file archiviati fuori dalla tua directory home o su partizioni separate. Apri alcuni file dal backup per verificarlo.
2. Annota le applicazioni installate. Salva i tuoi moduli personalizzati, le relative ricette di build ed eventuali modifiche a `minios/config.conf` o al menu di avvio, per poterle consultare in seguito.
3. Se usi RAM, salva le modifiche prima di spegnere il sistema. Per una sessione SquashFS, usa **Salva ora**. Session Manager non può esportare le sessioni SquashFS. Per il Persistence Plugin Ventoy, esegui separatamente il backup dell'immagine di persistenza scollegata e della relativa configurazione Ventoy.

::: warning Prima di aprire un container DynFileFS 5.1.1 in MiniOS 6
Spegni il vecchio sistema ed esegui il backup dell'**intero container scollegato**, comprese tutte le sue parti. Il primo montaggio in scrittura di un container di formato 400 o 500 può convertirlo sul posto al formato 600. Gli strumenti meno recenti non potranno più aprirlo. Se la dimensione dello split è un numero dispari di MiB, la conversione viene rifiutata. Usa invece il vecchio sistema per copiare i tuoi file.
:::

Se vuoi migrare una sessione, completa l'esportazione descritta di seguito **prima di riutilizzare la vecchia unità**. Se hai una sola unità USB, esegui un [backup dell'intero dispositivo](Backing-Up-MiniOS-it) da un altro sistema. La scrittura della nuova ISO può cancellare l'intera unità, incluse le sessioni e i normali file.

<a id="2-install-and-test-605"></a>
## 2. Installare e testare la versione 6.0.5

1. Scarica l'ISO e il file corrispondente `.iso.sha256` dalla versione [MiniOS versione 6.0.5](https://github.com/minios-linux/minios-live/releases/tag/v6.0.5). [Verifica il download](Verifying-Downloads-it) usando il nome effettivo del file della versione 6.0.5. Sui computer più datati a 32 bit, verifica la [compatibilità hardware](Hardware-Compatibility-it): Debian 13 i386 richiede SSE2.
2. Scollega la vecchia unità e il backup prima di scrivere sulla nuova unità. Controlla il modello e la capacità dell'unità di destinazione. Scegli un [metodo di installazione](Installation-Methods-it). Per mantenere le sessioni numerate e i `.sb` moduli, scegli **Live** in [Installatore MiniOS](MiniOS-Installer-it) e usa uno spazio di archiviazione scrivibile.
3. Per un'installazione live, avvia la nuova unità con **Avviare senza salvare**. Controlla `cat /etc/minios-release` per `VERSION="6.0.5"`. Verifica il display, la rete, l'audio e l'accesso ai dischi. Le modifiche apportate durante questo avvio temporaneo andranno perse.
4. Riavvia e scegli **Avviare una nuova sessione**. Crea un file di prova nella tua cartella home, salva la sessione se necessario, quindi riavvia usando la stessa sessione. Prima di ripristinare i dati, verifica che il file sia ancora presente.

<a id="3-restore-your-files-and-applications"></a>
## 3. Ripristina i file e le applicazioni

Per la versione **5.1.1**, inizia dai file personali. Reinstalla le applicazioni su 6.0.5, chiudile e ripristina solo le impostazioni necessarie. Ad esempio, ripristina il profilo del browser invece di sostituire tutto il `~/.config`. Per **6.0.0–6.0.4**, lo stesso approccio funziona anche se la vecchia sessione è contrassegnata come incompatibile.

Riapplica singolarmente le modifiche di avvio e configurazione ai nuovi file. Mantieni insieme il kernel, l’initramfs e i moduli di base di 6.0.5. Ricompila i moduli personalizzati che contengono record dei pacchetti per il nuovo sistema: non mischiare un file di stato `dpkg` legacy con record per singolo pacchetto. Prova i moduli contenenti solo dati uno alla volta. Consulta [Gestire i moduli](Managing-Modules-it).

<a id="optional-recover-a-saved-session"></a>
## Facoltativo: recuperare una sessione salvata

Se ti servono più dei singoli file, prova questa procedura su una **copia**. Conserva la nuova sessione 6.0.5 come alternativa. Per questi passaggi servono Session Manager e una sessione supportata e inattiva.

Sulla vecchia unità, seleziona **Avvio da zero** nella versione 5.1.1 oppure **Avviare senza salvare** nella versione 6.0.x. Ricontrolla il numero della sessione:

```bash
sudo minios-session list
```

L'esempio seguente esporta la sessione 3 su un'unità separata montata in `/media/live/BACKUP`. Sostituisci il numero e il punto di mount con i tuoi.

```bash
sudo minios-session export 3 /media/live/BACKUP/session-3.tar.zst
```

L'archivio contiene **file non crittografati**, anche se la sessione utilizzava LUKS. Proteggi il backup. Per impostazione predefinita, l'importazione crea una sessione non crittografata. Se vuoi usare la crittografia, seleziona esplicitamente LUKS come descritto in [Sessioni e persistenza](Sessions-and-Persistence-it).

Avvia la nuova unità, monta il backup e prova una normale importazione:

```bash
sudo minios-session import /media/live/BACKUP/session-3.tar.zst
```

Se la versione, l'edizione o il filesystem union sono diversi, la normale importazione potrebbe rifiutare l'archivio. Puoi usare il metodo di ripristino dei file descritto sopra. Per provare l'archivio in una sessione separata nonostante la differenza, usa:

```bash
sudo minios-session import /media/live/BACKUP/session-3.tar.zst --auto-convert
```

`--auto-convert` seleziona una modalità di archiviazione adatta. Non **aggiorna** il software nella sessione. Prendi nota del numero della **nuova** sessione visualizzato al termine. Riavvia, apri **Scegliere una sessione salvata** e seleziona quel numero. Se compare un avviso di incompatibilità, puoi tornare all'elenco o reimpostare la copia importata:

- **Reimposta, conserva i dati** rimuove le applicazioni installate dal sistema e ripristina le normali impostazioni di sistema. È l'opzione consigliata per il passaggio dalla versione 5.1.1.
- **Reimposta, conserva le impostazioni** rimuove le applicazioni installate dal sistema, ma conserva le impostazioni di sistema. Usala solo se sai che queste impostazioni sono ancora valide.

Entrambe le opzioni conservano `/home`, `/root`, gli account, le password e le impostazioni personali. Per la reimpostazione serve spazio per una seconda copia dei dati conservati. Se le vecchie impostazioni causano problemi, avvia la nuova sessione e ripristina i file uno alla volta.

Prima di dismettere la vecchia unità, riavvia ancora una volta con collegata solo quella nuova. Apri i documenti, controlla le applicazioni e verifica che le nuove modifiche siano ancora presenti dopo un riavvio.
