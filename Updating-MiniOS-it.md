<a id="updating-minios"></a>
# Aggiornamento di MiniOS

Per un’installazione **classica (nativa)**, usa APT per aggiornare i pacchetti installati. Non è necessario usare una nuova ISO o eseguire una nuova installazione. Il resto di questa introduzione riguarda i **sistemi live modulari**, compresi quelli installati su un disco interno.

::: warning Passare un sistema live modulare a una nuova versione
Non è possibile aggiornare un sistema live modulare a un’altra versione MiniOS con `dist-upgrade`. Installa la nuova versione e poi migra i file e le impostazioni che vuoi conservare.
:::

<a id="apt-is-allowed"></a>
## APT è consentito

MiniOS non blocca né vieta APT. Quando è utile, puoi installare e aggiornare i pacchetti Debian:

```bash
sudo apt update
sudo apt upgrade
```

<a id="modular-live-minios"></a>
### MiniOS live modulare

In una sessione MiniOS live, APT scrive i file dei pacchetti e i metadati dei pacchetti nel livello scrivibile. Se è abilitata la persistenza, queste modifiche possono rimanere anche dopo il riavvio. I moduli sottostanti in sola lettura `.sb` non vengono modificati; nella sessione, i file aggiornati si limitano a sovrascrivere quelli dei moduli.

Si tratta della manutenzione dei pacchetti **all'interno della sessione**, non di un aggiornamento di MiniOS.
Inoltre, consuma spazio di persistenza e può far divergere notevolmente la sessione dall'immagine pubblicata. Una nuova sessione parte comunque dall'insieme di pacchetti contenuto nei moduli MiniOS.

Non modificare le sorgenti APT per passare a un'altra release Debian e non eseguire `upgrade`, `full-upgrade` o `dist-upgrade` aspettandoti di ottenere una release MiniOS più recente.
Così si crea uno stato di sistema ibrido, senza ricreare l'insieme di moduli, i file di avvio, la selezione del firmware, i pacchetti MiniOS o altre scelte di una release MiniOS pubblicata.

<a id="after-native-conversion"></a>
### Dopo la conversione nativa

Un'installazione nativa creata con l'Installatore MiniOS è un normale desktop Debian, non il sistema live modulare MiniOS. Mantiene la familiare esperienza desktop MiniOS, inclusi l'ambiente desktop selezionato, l'identità visiva e le applicazioni comuni, mentre viene rimosso il software live specifico di MiniOS. Il sistema risultante ha un filesystem root scrivibile: APT aggiorna normalmente i pacchetti, il kernel è gestito tramite pacchetti Debian e il bootloader installato e l'initramfs seguono il flusso di lavoro Debian convenzionale.

Il modello di aggiornamento delle release MiniOS non si applica quindi al sistema convertito. L'identità visiva MiniOS e le applicazioni desktop comuni possono rimanere, mentre la manutenzione segue il normale modello Debian anziché il flusso di lavoro MiniOS basato su moduli e sessioni.

<a id="moving-to-a-newer-minios-release"></a>
## Passare a una versione più recente di MiniOS

Se si passa dalla versione 5.1.1 o da una versione compresa tra la 6.0.0 e la 6.0.4, seguire la [guida passo passo per MiniOS 6.0.5](Migrating-to-MiniOS-6-0-5-it).

Considerare una versione più recente di MiniOS come un sistema separato:

1. Scaricare e [verificare](Verifying-Downloads-it) la nuova immagine.
2. Eseguire il backup dei file importanti, della configurazione, dei moduli utente e delle sessioni persistenti, come descritto in [Eseguire il backup di MiniOS](Backing-Up-MiniOS-it).
3. Installare la nuova versione utilizzando il [metodo di installazione](Installation-Methods-it) appropriato.
4. Avviarla prima con una nuova sessione e verificare che l'hardware e le applicazioni necessari funzionino.
5. Migrare i file personali e le configurazioni selezionate. Se Session Manager consente di esportare la vecchia sessione, importarne l'archivio e lasciare che vengano eseguiti i controlli di compatibilità, invece di copiare manualmente un archivio di sessioni in uso.
6. Ricreare o reinstallare i moduli personalizzati se non è noto che siano compatibili con la versione di destinazione.

Conservare la vecchia installazione o il backup finché la nuova versione non è stata testata.
Non combinare moduli di base, file di avvio, file del kernel o file initramfs di versioni diverse di MiniOS nel tentativo di creare un aggiornamento.

<a id="modules-and-kernels-are-separate-maintenance-tasks"></a>
## Moduli e kernel sono attività di manutenzione separate

Un modulo `.sb` creato dall'utente può essere sostituito o ricreato separatamente, se questa è la scelta voluta. Ciò modifica un livello di personalizzazione, ma non la versione MiniOS. Vedi [Gestione dei moduli](Managing-Modules-it).

Anche il kernel MiniOS viene gestito insieme ai moduli del kernel, `vmlinuz`, e all'insieme initramfs. Per questa operazione, usa [Gestione dei kernel](Managing-Kernels-it). Aggiornare solo un pacchetto `linux-image` con APT non corrisponde al flusso di gestione del kernel MiniOS, e modificare il kernel non aggiorna la versione MiniOS.
