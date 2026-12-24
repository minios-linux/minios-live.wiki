<a id="updating-minios"></a>
# Aggiornamento di MiniOS

La procedura di aggiornamento dipende da come è stato installato MiniOS. Entrambi i tipi possono essere avviati da un'unità USB o da un disco interno.

- **Classico (nativo)**: il sistema si avvia da un normale filesystem root scrivibile. Aggiorna i pacchetti con APT.
- **Modulare (Live)**: il sistema si avvia da moduli `.sb` compressi. Puoi aggiornare i pacchetti durante una sessione oppure installare una nuova immagine per passare alla release MiniOS.

Se non sei sicuro, esegui `findmnt -no FSTYPE /`. Su MiniOS, `aufs` o `overlay` indicano di solito un sistema live. Un filesystem root come `ext4` o `btrfs` indica di solito un'installazione classica. Una sessione live salvata in una directory può anche essere chiamata `native` in Session Manager. Questo nome descrive il modo in cui vengono salvate le modifiche, non il tipo di installazione.

<a id="classic-native-installation-update-with-apt"></a>
## Installazione Classic (Native): aggiornare con APT

**Non è necessario scaricare una nuova ISO, sostituire l’immagine o reinstallare il sistema.** Un’installazione Native si avvia da un filesystem root scrivibile e non utilizza più l’immagine MiniOS. Esegui:

```bash
sudo apt update
sudo apt upgrade
```

APT installa gli aggiornamenti disponibili per i pacchetti installati dai repository abilitati. Esamina le modifiche proposte prima di confermare. Se un’immagine MiniOS più recente include applicazioni che non hai, installa separatamente quelle che desideri. **Per i normali aggiornamenti di un’installazione Native, puoi fermarti qui.**

<a id="live-update-packages-in-one-session"></a>
## Live: aggiornare i pacchetti in una sessione

Puoi eseguire gli stessi comandi APT in una sessione live. I file aggiornati hanno la precedenza su quelli dei moduli in sola lettura e occupano spazio nel livello scrivibile. Salva la sessione per mantenere le modifiche dopo il riavvio. Una nuova sessione continua a usare i pacchetti dei moduli originali.

<a id="live-move-to-a-new-minios-release"></a>
## Live: passare a una nuova release MiniOS

MiniOS non supporta l'aggiornamento sul posto di un'installazione modulare. Modificare le sorgenti APT ed eseguire `dist-upgrade` non sostituirà i moduli né i file di avvio. Non copiare una nuova directory `minios/` sopra quella precedente. Il modo più sicuro per passare a una nuova release è installarla su un secondo disco e trasferirvi i file. Non cancellare i dati sul vecchio disco finché non hai verificato che quello nuovo funzioni.

<a id="1-save-your-work-on-the-old-system"></a>
### 1. Salva il tuo lavoro sul vecchio sistema

Su un sistema live modulare, esegui questi comandi prima di spegnerlo per registrare la release, l’edizione e la sessione corrente:

```bash
cat /etc/minios-release
sudo minios-session running
sudo minios-session list
```

1. Copia i tuoi documenti e tutti i file nascosti importanti, come i profili del browser e le chiavi SSH, su un altro dispositivo. Includi i file archiviati al di fuori della tua directory home o su partizioni separate. Apri alcuni file dal backup per verificarlo.
2. Annota le applicazioni installate. Salva i moduli personalizzati, le relative ricette di build e tutte le modifiche apportate a `minios/config.conf` o al menu di avvio, per poterle consultare in seguito.
3. Se lavori in RAM, salva le modifiche prima di spegnere il sistema. Per una sessione SquashFS, usa **Salva ora**. Session Manager non può esportare le sessioni SquashFS. Per il Persistence Plugin Ventoy, esegui separatamente il backup dell’immagine di persistenza scollegata e della relativa configurazione Ventoy.

::: warning Prima di aprire un container DynFileFS meno recente
Spegni il vecchio sistema ed esegui il backup dell’**intero container scollegato**, incluse tutte le sue parti. Il primo montaggio in scrittura di un container in formato 400 o 500 può convertirlo sul posto al formato 600. Gli strumenti meno recenti non potranno riaprirlo. Se la dimensione delle parti è un numero dispari di MiB, la conversione viene rifiutata. Usa il vecchio sistema per copiare i tuoi file.
:::

Se vuoi migrare una sessione, completa l’esportazione descritta di seguito **prima di riutilizzare la vecchia unità**. Se hai una sola unità USB, esegui un backup dell’[intero dispositivo](Backing-Up-MiniOS-it) da un altro sistema. La scrittura della nuova ISO può cancellare l’intera unità, incluse le sessioni e i normali file.

<a id="2-install-and-test-the-new-release"></a>
### 2. Installare e testare la nuova versione

1. Verifica la [compatibilità hardware](Hardware-Compatibility-it) e scegli un'edizione e un'architettura. Scarica il file ISO e il file corrispondente `.iso.sha256` dalla stessa versione [MiniOS](https://github.com/minios-linux/minios-live/releases). [Verifica il download](Verifying-Downloads-it) prima di scrivere l'immagine.
2. Scollega l'unità precedente e il backup prima di scrivere sulla nuova unità. Controlla il modello e la capacità del dispositivo di destinazione. Scegli un [metodo di installazione](Installation-Methods-it). Per mantenere le sessioni numerate e i `.sb` moduli, scegli **Live** in [Installatore MiniOS](MiniOS-Installer-it) e usa uno spazio di archiviazione scrivibile.
3. Avvia la nuova unità con **Avviare senza salvare**. Esegui `cat /etc/minios-release` e verifica che la versione e l'edizione corrispondano all'immagine scelta. Prova lo schermo, la rete, l'audio e l'accesso ai dischi. Le modifiche apportate durante questo avvio temporaneo andranno perse.
4. Riavvia e scegli **Avviare una nuova sessione**. Crea un file di prova nella tua cartella home, salva la sessione se necessario, quindi riavvia nella stessa sessione. Prima di ripristinare i dati, verifica che il file sia ancora presente.

<a id="3-restore-your-files-and-applications"></a>
### 3. Ripristina i tuoi file e le tue applicazioni

Inizia dai file personali. Reinstalla le applicazioni sul nuovo sistema, chiudile e ripristina solo le impostazioni che ti servono. Ad esempio, ripristina il profilo del browser anziché sostituire tutto `~/.config`. Questo approccio funziona anche se la vecchia sessione è incompatibile.

Applica di nuovo ai nuovi file le singole modifiche di avvio e configurazione. Mantieni kernel, initramfs e moduli di base della stessa release. Prima di dismettere il vecchio disco, riavvia il sistema connesso solo al nuovo disco. Apri i tuoi documenti, controlla le applicazioni e verifica che le nuove modifiche vengano mantenute dopo il riavvio.

<a id="optional-recover-a-saved-session"></a>
## Facoltativo: ripristinare una sessione salvata

Se ti servono più di singoli file, prova a farlo su una **copia**. Conserva la nuova sessione come copia di riserva. Questi passaggi richiedono Session Manager e una sessione supportata e inattiva.

Sul vecchio drive, seleziona **Avviare senza salvare** (chiamata **Avvio da zero** nelle versioni precedenti). Controlla di nuovo il numero della sessione:

```bash
sudo minios-session list
```

L'esempio seguente esporta la sessione 3 su un drive separato montato in `/media/live/BACKUP`. Sostituisci il numero e il punto di mount con i tuoi.

```bash
sudo minios-session export 3 /media/live/BACKUP/session-3.tar.zst
```

L'archivio contiene **file non crittografati**, anche se la sessione usava LUKS. Proteggi il backup. L'importazione crea una sessione non crittografata per impostazione predefinita. Se ti serve la crittografia, seleziona esplicitamente LUKS, come descritto in [Sessioni e persistenza](Sessions-and-Persistence-it).

Avvia il nuovo drive, monta il backup e prova un'importazione normale:

```bash
sudo minios-session import /media/live/BACKUP/session-3.tar.zst
```

Se la versione, l'edizione o il filesystem union sono diversi, l'importazione normale potrebbe rifiutare l'archivio. Puoi usare di nuovo il metodo di ripristino dei file descritto sopra. Per provare l'archivio in una sessione separata nonostante la differenza, usa:

```bash
sudo minios-session import /media/live/BACKUP/session-3.tar.zst --auto-convert
```

`--auto-convert` seleziona una modalità di archiviazione adeguata. Non **aggiorna** il software nella sessione. Prendi nota del numero della sessione **nuova** visualizzato al termine dell'operazione. Riavvia, apri **Scegliere una sessione salvata** e seleziona quel numero. Se compare un avviso di incompatibilità, puoi tornare all'elenco o reimpostare la copia importata:

- **Reimposta, conserva i dati** rimuove le applicazioni installate dal sistema e ripristina le normali impostazioni di sistema. Scegli questa opzione se non sai se le vecchie impostazioni sono ancora valide.
- **Reimposta, conserva le impostazioni** rimuove le applicazioni installate dal sistema, ma conserva le impostazioni di sistema. Usala solo se sai che le impostazioni sono ancora valide.

Entrambe le opzioni conservano `/home`, `/root`, gli account, le password e le impostazioni personali. Per reimpostare il sistema serve spazio sufficiente per una seconda copia dei dati conservati. Se le vecchie impostazioni causano problemi, avvia la nuova sessione e ripristina solo i file che ti servono.

<a id="updating-live-modules-and-the-kernel"></a>
## Aggiornare i moduli live e il kernel

È possibile sostituire singoli moduli personalizzati senza cambiare la versione MiniOS. Ricompilare i moduli che contengono record dei pacchetti per il sistema di destinazione. Non combinare un file di stato legacy `dpkg` con record per singolo pacchetto. Testare i moduli con soli dati uno alla volta. Vedere [Gestire i moduli](Managing-Modules-it).

Per aggiornare il kernel live, mantenere insieme il modulo del kernel, `vmlinuz` e initramfs. Installare un pacchetto `linux-image` con APT in una sessione live non aggiorna il kernel avviato dal bootloader. Seguire [Gestire i kernel](Managing-Kernels-it).
