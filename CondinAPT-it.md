<a id="condinapt-a-comprehensive-guide-to-conditional-package-installation"></a>
# CondinAPT: Guida Completa all’Installazione Condizionale dei Pacchetti

**CondinAPT** è uno strumento versatile per automatizzare l’installazione dei pacchetti su qualsiasi sistema basato su Debian (Debian, Ubuntu e le loro derivate). La sua caratteristica principale è la possibilità di definire condizioni e regole complesse per l’installazione di ciascun pacchetto in base a configurazioni di sistema arbitrarie.

**Ambiti di Applicazione:**
- Sistemi di build per distribuzioni Linux
- Automazione della configurazione di server e workstation
- Deployment di diverse configurazioni di sistema
- Gestione dei pacchetti in container Docker
- Pipeline CI/CD per la preparazione degli ambienti
- Creazione di immagini di installazione personalizzate

<a id="table-of-contents"></a>
## Indice

<a id="fundamentals"></a>
### Fondamenti

- [Come funziona e componenti principali](#how-it-works-and-core-components)
- [Guida rapida](#quick-start)
- [Utilizzo](#usage)

<a id="syntax-and-capabilities"></a>
### Sintassi e funzionalità

- [Sintassi del file elenco pacchetti](#package-list-file-syntax)
- [Filtri e condizioni](#filters-and-conditions)
- [Code di installazione](#installation-queues)
- [Coda prioritaria](#priority-queue)

<a id="operating-modes"></a>
### Modalità di funzionamento

- [Modalità di funzionamento e Debug](#operating-modes-and-debugging)
- [Gestione degli errori e ripristino](#error-handling-and-recovery)

<a id="advanced-usage"></a>
### Utilizzo avanzato

- [Funzionalità avanzate](#advanced-features)
- [Integrazione con i sistemi di build](#integration-with-build-systems)

<a id="practical-examples"></a>
### Esempi Pratici

- [Esempi di scenari reali](#examples-of-real-world-scenarios)
- [Consigli per l’ottimizzazione](#optimization-tips)
- [Risoluzione dei problemi](#troubleshooting)

**Funzionalità principali:**

*   **Installazione condizionale:** Installa i pacchetti in base a filtri flessibili (+, -).
*   **Configurazione esterna:** Separazione completa della logica (elenco pacchetti) dai dati (parametri di sistema).
*   **Code di installazione:** Suddividi il processo in fasi sequenziali per risolvere le dipendenze.
*   **Coda prioritaria:** Installazione garantita dei pacchetti critici come prima cosa.
*   **Logica complessa:** Supporto per operatori "AND" (`&&`), "OR" (`||`), oltre a filtri di gruppo (`+{a|b}`, `-{a&b}`).
*   **Leggibilità:** Supporto per commenti e righe vuote per strutturare gli elenchi.
*   **Retrocompatibilità:** Supporta elenchi di pacchetti semplici senza condizioni.

<a id="how-it-works-and-core-components"></a>
## Come funziona e componenti principali

CondinAPT opera con quattro file chiave:

1.  **Script `condinapt`:** Il cuore del sistema, contiene tutta la logica di elaborazione.

2.  **File di configurazione principale (`-c`):** Un file con variabili bash che descrivono l'ambiente corrente.

    Esempio (`system.conf`):

    ```bash
    DISTRIBUTION="bookworm"
    SYSTEM_TYPE="server"
    ENVIRONMENT="production"
    LOCALE="en_US"
    FEATURES="web,database"
    ```

3.  **File di mappatura dei filtri (`-m`):** Collega prefissi brevi (usati nell'elenco pacchetti) ai nomi delle variabili presenti nel file di configurazione principale. Questo file è **opzionale**. Se un filtro non è presente nel file di mappatura, verrà utilizzato come nome variabile dal file di configurazione principale. Se la variabile non viene trovata, CondinAPT la dichiarerà vuota.

    Esempio (`filters.map`):

    ```text
    d=DISTRIBUTION
    st=SYSTEM_TYPE
    env=ENVIRONMENT
    arch=ARCHITECTURE
    feat=FEATURES
    ```

4.  **File elenco pacchetti (`-l`):** Il file principale che descrive cosa installare e in quali condizioni.

<a id="quick-start"></a>
## Guida rapida

Per prendere rapidamente confidenza con CondinAPT, crea un semplice esempio:

**1. Crea il file di configurazione `config.conf`:**
```bash
<a id="basic-system-parameters"></a>
# Basic system parameters
DISTRIBUTION="bookworm"
SYSTEM_TYPE="server"
ENVIRONMENT="production"
```

**2. Crea l'elenco pacchetti `packages.list`:**
```text
<a id="base-packages---always-installed"></a>
# Base packages - always installed
vim
curl

<a id="packages-only-for-servers"></a>
# Packages only for servers
nginx +SYSTEM_TYPE=server
mysql-server +SYSTEM_TYPE=server

<a id="exclude-packages-for-production-environment"></a>
# Exclude packages for production environment
debug-tools -ENVIRONMENT=production
```

**3. Esegui l'installazione:**
```bash
bash
./condinapt -l packages.list -c config.conf
```

**4. Oppure testa in modalità simulazione:**
```bash
bash
./condinapt -l packages.list -c config.conf -s
```

<a id="usage"></a>
## Utilizzo

<a id="command-line"></a>
### Riga di comando

```bash
./condinapt [OPTIONS]
```

| Flag         | Flag lunga                      | Argomento | Descrizione                                         |
| :----------- | :----------------------------- | :-------- | :-------------------------------------------------- |
| `-l`         | `--package-list`               | `PERCORSO`| **(Obbligatorio)** Percorso al file elenco pacchetti.|
| `-c`         | `--config`                     | `PERCORSO`| **(Obbligatorio)** Percorso al file di configurazione principale. |
| `-m`         | `--filter-mapping`             | `PERCORSO`| (Opzionale) Percorso al file di mappatura dei filtri.|
| `-P`         | `--priority-list`              | `PERCORSO`| (Opzionale) Percorso a un file di filtri di priorità. Il file contiene pattern regex per individuare i pacchetti. I pacchetti corrispondenti vengono spostati in una coda prioritaria (mantenendo i filtri). |
| `-s`         | `--simulation`                 |           | Modalità simulazione. I pacchetti non verranno installati. |
| `-C`         | `--check-only`                 |           | Controlla solo se i pacchetti sono già installati. Restituisce codice di uscita 1 se ci sono pacchetti non installati. Alla fine, mostra un comando per installare i pacchetti mancanti. |
| `-v` / `-vv` | `--verbose` / `--very-verbose` |           | Output dettagliato / molto dettagliato.              |
| `-x`         | `--xtrace`                     |           | Abilita il tracing dei comandi `set -x`.            |
| `-f`         | `--force`                      |           | Forza l'aggiornamento delle liste pacchetti prima dell'installazione. Di default, l'aggiornamento viene saltato se `/var/cache/apt/pkgcache.bin` esiste. |
| `-h`         | `--help`                       |           | Mostra l'aiuto.                                     |

<a id="package-list-file-syntax"></a>
## Sintassi del file elenco pacchetti

<a id="basic-structure"></a>
### Struttura di base

Questo è il cuore di CondinAPT. Tutta la logica viene descritta qui.

Ogni riga del file elenco pacchetti è composta da due parti principali:

1. **Nome del pacchetto con eventuale versione e specifica del rilascio**
2. **Filtri di condizione** - definiscono le condizioni in cui il pacchetto verrà installato

> **Base per tutti gli esempi seguenti:**
> Per tutti gli esempi successivi, si assume che vengano utilizzati i file `system.conf` e `filters.map` dalla sezione [Come funziona e componenti principali](#come-funziona-e-componenti-principali).
>
> *   `DISTRIBUTION` = "bookworm"
> *   `SYSTEM_TYPE` = "server"
> *   `ENVIRONMENT` = "production"

<a id="package-name-structure"></a>
### Struttura del nome pacchetto

**Nome semplice:**
```
vim
```

**Versione del pacchetto:**
- `package=version` — requisito di versione flessibile. Se la versione richiesta non è disponibile, viene installata una versione disponibile.
  ```
  git=2.25.1
  ```
- `package==version` — requisito rigido. Se la versione non viene trovata, l'installazione si interrompe con errore.
  ```
  curl==7.68.0
  ```

**Specifica del rilascio:**
Il rilascio si specifica usando il simbolo `@`, che permette di collegare l'installazione a un ramo specifico del repository.
```
telegram@bookworm-backports
kernel-image-6.5.0@trixie-backports
```

<a id="file-structure"></a>
### Struttura del file

*   **Nomi pacchetto:** Ogni pacchetto o condizione va scritto su una nuova riga.
*   **Commenti:** Le righe che iniziano con `#`, o il testo dopo `#` su una riga, vengono completamente ignorati.
*   **Righe vuote:** Ignorate e utili solo per separazione visiva.

```bash
#=== Multimedia ===
vlc          # Excellent media player
audacious    # Another media player

#=== Graphics ===
gimp
```

<a id="filters-and-conditions"></a>
## Filtri e condizioni

I filtri permettono di impostare condizioni aggiuntive per la selezione dei pacchetti. Confrontano i valori delle variabili di sistema (architettura, distribuzione, ambiente di lavoro) con quelli specificati nel file di configurazione.

<a id="single-filters"></a>
#### Filtri singoli

*   **`+` (Positivo):** La condizione è vera se il valore della variabile **corrisponde**.
    **Formato:** `+<prefisso>=<valore>`
    
    *   **Riga:** `nginx +st=server`
    *   **Analisi:** `SYSTEM_TYPE` è uguale a "server". La condizione è vera.
    *   **Risultato:** `nginx` verrà installato.

*   **Più filtri positivi con lo stesso prefisso:**
    Agiscono come condizioni OR.
    **Formato:** `+<prefisso>=<valore1> +<prefisso>=<valore2>`
    
    *   **Riga:** `debug-tools +env=development +env=testing`
    *   **Analisi:** `ENVIRONMENT` è uguale a "production", che non corrisponde né a "development" né a "testing". La condizione è falsa.
    *   **Risultato:** `debug-tools` non verrà installato.

*   **`-` (Negativo):** La condizione è vera se il valore della variabile **non corrisponde**.
    **Formato:** `-<prefisso>=<valore>`

    *   **Riga:** `monitoring-tools -st=desktop`
    *   **Analisi:** `SYSTEM_TYPE` è uguale a "server", che non è uguale a "desktop". La condizione è vera.
    *   **Risultato:** `monitoring-tools` verrà installato.

*   **Più filtri negativi:**
    Il pacchetto viene escluso se QUALSIASI condizione corrisponde.
    **Formato:** `-<prefisso>=<valore1> -<prefisso>=<valore2>`
    
    *   **Riga:** `realtek-driver -d=trixie -d=sid`
    *   **Analisi:** `DISTRIBUTION` è uguale a "bookworm", che non è uguale né a "trixie" né a "sid". Le condizioni di esclusione non si attivano.
    *   **Risultato:** `realtek-driver` verrà installato.

<a id="group-filters"></a>
#### Filtri di gruppo

*   **`+{a|b}` (OR per inclusione):** Vero se **almeno una** delle condizioni nel gruppo è vera.

    *   **Riga:** `web-server +{st=server|st=web-server}`
    *   **Analisi:** `SYSTEM_TYPE` è uguale a "server". La prima condizione è vera, quindi basta.
    *   **Risultato:** Il pacchetto verrà installato.

*   **`+{a&b}` (AND per inclusione):** Vero solo se **tutte** le condizioni nel gruppo sono vere.

    *   **Riga:** `database-tools +{d=bookworm&st=server}`
    *   **Analisi:** `DISTRIBUTION` è uguale a "bookworm" (vero) E `SYSTEM_TYPE` è uguale a "server" (vero).
    *   **Risultato:** Il pacchetto verrà installato.

*   **`-{a|b}` (OR per esclusione):** Il pacchetto è escluso se **almeno una** delle condizioni è vera.

    *   **Riga:** `debug-tools -{env=production|st=minimal}`
    *   **Analisi:** `ENVIRONMENT` è uguale a "production". La prima condizione è vera, quindi il pacchetto è escluso.
    *   **Risultato:** Il pacchetto non verrà installato.

*   **`-{a&b}` (AND per esclusione):** Il pacchetto è escluso solo se **tutte** le condizioni sono vere.

    *   **Riga:** `development-tools -{env=production&st=minimal}`
    *   **Analisi:** `ENVIRONMENT` è uguale a "production" (vero), ma `SYSTEM_TYPE` non è uguale a "minimal". La seconda condizione è falsa. Il gruppo non si attiva per l'esclusione.
    *   **Risultato:** Il pacchetto verrà installato (se non ci sono altri filtri).

<a id="alternatives"></a>
### Alternative

Possono essere proposti pacchetti diversi per la stessa funzionalità e installati in base alle condizioni. Le alternative sono separate dall'operatore `||`.

**Importante:** Ogni alternativa deve includere una descrizione completa — nome pacchetto (con eventuale versione e rilascio) e un insieme di filtri.

**Esempio:**
```
postgresql +st=database-server || mysql-server +st=web-server
```
- Se `SYSTEM_TYPE` è `database-server`, viene selezionato **postgresql**.
- Se `SYSTEM_TYPE` è `web-server`, viene installato **mysql-server**.

<a id="logical-operators-for-packages"></a>
### Operatori logici per i pacchetti

*   **`||` (OR / Fallback):** Prova a installare la parte sinistra. Se fallisce (pacchetto non trovato o filtrato), prova a installare la parte destra.

    *   **Riga:** `exfatprogs -d=bookworm || exfat-utils`
    *   **Analisi:** `DISTRIBUTION` non è uguale a "bookworm", la parte sinistra viene filtrata. CondinAPT passa alla parte destra. `exfat-utils` non ha filtri, quindi verrà installato.
    *   **Risultato:** `exfat-utils` verrà installato.

*   **`&&` (AND / Congiunzione):** Tutte le parti devono superare con successo i controlli dei filtri per essere aggiunte alla coda.

    *   **Riga:** `nginx +st=web-server && php-fpm`
    *   **Analisi:** `SYSTEM_TYPE` è uguale a "server", ma la condizione richiede "web-server". La parte sinistra fallisce.
    *   **Risultato:** Nessun pacchetto verrà installato.

    *   **Esempio complesso:** `monitoring-tools +env=production && prometheus +env=production && grafana +env=production`
    *   **Risultato:** Tutti e tre i pacchetti verranno installati solo se `ENVIRONMENT` è `production`.

<a id="special-modifiers"></a>
### Modificatori speciali

*   **`!` (Pacchetto obbligatorio):** Se un pacchetto è marcato con `!` ma non può essere trovato nei repository, CondinAPT interromperà l'esecuzione con errore.

    *   **Riga:** `!essential-package`

*   **`@` (Specifica del rilascio):** Installa un pacchetto da uno specifico rilascio Debian/Ubuntu (es. `bookworm-backports`).

    *   **Riga:** `kernel-image-6.5.0 @trixie-backports`

<a id="package-version-specification"></a>
### Specifica della versione del pacchetto

CondinAPT permette un controllo preciso sulle versioni dei pacchetti installati.

*   **Sintassi:**
    *   `package=VERSION`: Tenta di installare la versione specificata (`VERSION`). Se non è disponibile nei repository, CondinAPT installerà qualsiasi versione disponibile del pacchetto.
        *   Esempio: `my-app=1.2.3` (tenta di installare la 1.2.3, altrimenti installa, ad esempio, la 1.2.4)
    *   `package==VERSION`: Installazione **rigida** di una versione specifica. Se questa versione non è disponibile nei repository, il pacchetto **non verrà installato**. Se il pacchetto era anche marcato come obbligatorio (`!`), lo script terminerà con errore.
        *   Esempio: `another-app==2.0.0` (installa solo la 2.0.0, altrimenti salta il pacchetto o errore se obbligatorio)

*   **Comportamento:**
    1.  CondinAPT verifica prima se la versione richiesta del pacchetto è già installata sul sistema. Se sì, il pacchetto è considerato installato e viene saltato.
    2.  Poi controlla se la versione specificata è disponibile nei repository (`apt-cache madison`).
    3.  **Con `=` (versione flessibile):**
        *   Se la versione specificata non è disponibile, CondinAPT emetterà un avviso che la versione esatta non è stata trovata.
        *   Tuttavia, tenterà comunque di installare una qualsiasi versione disponibile del pacchetto dai repository.
    4.  **Con `==` (versione rigida):**
        *   Se la versione specificata non è disponibile, CondinAPT **non** installerà il pacchetto.
        *   Se il pacchetto era marcato come obbligatorio (`!`), lo script interromperà l'esecuzione con errore.
    5.  **Blocco versione (`apt-mark hold`):**
        *   Se un pacchetto è stato installato con successo nella **versione esatta richiesta** (cioè, se `package==VERSION` è andato a buon fine, o `package=VERSION` ha trovato *esattamente* quella versione e l'ha installata), CondinAPT applicherà automaticamente il comando `apt-mark hold` per quel pacchetto.
        *   Questo impedisce l'aggiornamento automatico del pacchetto a una nuova versione durante successivi `apt upgrade`.

<a id="complex-filter-examples"></a>
### Esempi di filtri complessi

<a id="example-1-complex-filters-for-a-single-package"></a>
#### Esempio 1: Filtri complessi per un singolo pacchetto

**Obiettivo:** Installare `database-tools` per la distribuzione `bookworm`, ma solo se il tipo di sistema è `server` o `database-server`, e non per l'ambiente `minimal`.

**`packages.list`:**

```bash
database-tools +d=bookworm +{st=server|st=database-server} -env=minimal
```

**Analisi (con la nostra configurazione):**

1.  `+d=bookworm`: Vero.
2.  `+{st=server|st=database-server}`: Vero, perché `SYSTEM_TYPE` è "server".
3.  `-env=minimal`: Vero, perché `ENVIRONMENT` è "production".
    **Risultato:** Tutte le condizioni sono vere. Il pacchetto verrà installato.

<a id="example-2-fallback-chain-with-different-conditions"></a>
#### Esempio 2: Catena di fallback con condizioni diverse

**Obiettivo:** Per Debian `trixie`, installare `firefox-esr`. Per `bookworm`, installare `firefox`. In tutti gli altri casi, installare `w3m`.

**`packages.list`:**

```bash
firefox-esr +d=trixie || firefox +d=bookworm || w3m
```

**Analisi:**

1.  `firefox-esr +d=trixie`: Parte sinistra. `DISTRIBUTION` è "bookworm", condizione falsa.
2.  `firefox +d=bookworm`: Parte centrale. `DISTRIBUTION` è "bookworm", condizione vera.
3.  Poiché la seconda parte della catena `||` ha funzionato, la terza (`w3m`) verrà ignorata.
    **Risultato:** `firefox` verrà installato.

<a id="example-3-interaction-of-priority-queue-and-mandatory-package"></a>
#### Esempio 3: Interazione tra coda prioritaria e pacchetto obbligatorio

**Obiettivo:** `dkms` è fondamentale per la compilazione dei moduli; deve essere installato per primo. Nell'elenco principale, è marcato come obbligatorio, ma con una condizione.

*   **`priority.list`:**

    ```text
^dkms$
^build-essential$
```

*   **`packages.list`:**

    ```text
!dkms +pv=standard # Mandatory, but with a condition
vim
```

**Analisi:**

1.  CondinAPT legge i pattern di priorità `^dkms$` e `^build-essential$`.
2.  La riga `!dkms +pv=standard` corrisponde al pattern `^dkms$` e viene spostata nella coda prioritaria **con tutte le sue proprietà**: flag obbligatorio (`!`) e filtro (`+pv=standard`).
3.  **Piano di esecuzione:**

    *   **Coda prioritaria:** Installa `!dkms +pv=standard` (flag obbligatorio e filtro sono mantenuti).
    *   **Coda normale:** `vim`.

**Risultato:** `dkms` verrà installato per primo, ma il filtro `+pv=standard` verrà comunque valutato. Se la condizione del filtro non è soddisfatta, l'installazione fallirà a causa del flag `!` (obbligatorio).

<a id="installation-queues"></a>
## Code di installazione

Il separatore `---` su una riga separata divide l'elenco in gruppi (code). I pacchetti di una coda vengono installati insieme in una singola chiamata `apt`. Le code vengono eseguite rigorosamente in sequenza.

<a id="normal-queues"></a>
### Code normali

**Esempio:**

```text
<a id="queue-1-base-system"></a>
# Queue 1: Base system
systemd
network-manager
---
<a id="queue-2-web-server"></a>
# Queue 2: Web server
nginx
php-fpm
---
<a id="queue-3-monitoring"></a>
# Queue 3: Monitoring
prometheus
```

<a id="target-queues-with-release-specification"></a>
### Code di destinazione (con specifica del rilascio)

I pacchetti con `@release` vengono automaticamente raggruppati in code separate per rilascio:

```text
<a id="regular-packages"></a>
# Regular packages
vim
git
---
<a id="packages-from-backports-create-a-separate-queue"></a>
# Packages from backports (create a separate queue)
linux-image-amd64 @bookworm-backports
nvidia-driver @bookworm-backports
```

<a id="priority-queue"></a>
## Coda prioritaria

Questo meccanismo serve per l'installazione prioritaria di pacchetti critici mantenendo i loro filtri e condizioni.

*   **Principio:** Il file specificato dal flag `-P` contiene pattern regex (uno per riga, senza filtri). CondinAPT scansiona tutte le code, trova i pacchetti che corrispondono a questi pattern e li sposta (con tutti i loro filtri e condizioni) in una speciale "Coda Prioritaria", che viene eseguita per prima.
*   **Corrispondenza pattern:** Usa il matching regex bash (operatore `=~`). I pattern possono essere semplici nomi pacchetto o espressioni regex complesse.
*   **Mantenimento del contesto:** A differenza delle semplici liste di priorità, questo meccanismo mantiene tutte le condizioni, i filtri e le specifiche di rilascio dei pacchetti dall'elenco originale.
*   **Sovrascrittura:** I pacchetti corrispondenti vengono automaticamente rimossi dalle code originali (sia normali che di destinazione con `@release`) e spostati nelle code prioritarie. I rilasci di destinazione vengono mantenuti in code prioritarie dedicate.

**Esempio 1: Corrispondenza semplice del nome pacchetto**

*   **`packages.list`:**

    ```text
git +st=full-server   # Will only be installed for full servers
gpg -st=minimal       # Will be installed in all types except minimal
curl                  # Always installed
wget +d=trixie        # Only for trixie
vim +env=development  # Only for development environment
```

*   **`priority.list`:**

    ```text
^gpg$
^git$
```

*   **Analisi:**

    1.  CondinAPT legge `priority.list` e sa che i pacchetti che corrispondono ai pattern `^gpg$` e `^git$` devono essere installati per primi.
    2.  Scansiona `packages.list` e trova la riga `git +st=full-server`. Poiché `git` corrisponde al pattern, l'intera riga (con il filtro `+st=full-server`) viene spostata nella coda prioritaria.
    3.  Analogamente, `gpg -st=minimal` viene spostato nella coda prioritaria con il filtro `-st=minimal` mantenuto.
    4.  **Piano finale:**

        *   **Coda prioritaria:** Installa `git +st=full-server` e `gpg -st=minimal` (i filtri sono mantenuti e valutati).
        *   **Coda normale:** `curl`, `wget +d=trixie`, `vim +env=development`.

**Esempio 2: Corrispondenza con pattern regex**

*   **`packages.list`:**

    ```text
linux-image-6.1.0-amd64 +arch=amd64
linux-headers-6.1.0-amd64 +arch=amd64
firmware-linux
build-essential
nginx +st=server
```

*   **`priority.list`:**

    ```text
^linux-.*
^firmware-.*
```

*   **Analisi:**

    1.  Il pattern `^linux-.*` corrisponde sia a `linux-image-6.1.0-amd64` che a `linux-headers-6.1.0-amd64`.
    2.  Il pattern `^firmware-.*` corrisponde a `firmware-linux`.
    3.  **Piano finale:**

        *   **Coda prioritaria:** `linux-image-6.1.0-amd64 +arch=amd64`, `linux-headers-6.1.0-amd64 +arch=amd64`, `firmware-linux`.
        *   **Coda normale:** `build-essential`, `nginx +st=server`.

<a id="operating-modes-and-debugging"></a>
## Modalità operative e debug

<a id="simulation-mode--s"></a>
#### Modalità simulazione (`-s`)

Permette di vedere quali pacchetti verrebbero installati senza eseguire realmente l'installazione:

```bash
./condinapt -l packages.list -c system.conf -s
```

**Esempio di output:**
```text
I: Installation Queue #1:
I: Simulation mode ON. These packages would be installed: firefox-esr vlc htop
I: Simulation mode ON. No installation will be performed.
```

**Nota:** In modalità simulazione, lo script termina con codice di uscita 1.

<a id="check-mode--c"></a>
#### Modalità controllo (`-C`)

Controlla quali pacchetti dell'elenco sono già installati sul sistema:

```bash
./condinapt -l packages.list -c system.conf -C
```

**Comportamento:**
- Mostra errori per i pacchetti non installati
- Restituisce codice di uscita 1 se ci sono pacchetti non installati
- Alla fine, mostra un comando per installare i pacchetti mancanti

<a id="debugging-modes"></a>
#### Modalità di debug

**Output dettagliato (`-v`):**
- Mostra informazioni dettagliate sui controlli dei filtri
- Visualizza i risultati per ogni pacchetto

**Output molto dettagliato (`-vv`):**
- Massimo dettaglio del processo
- Mostra tutti i passaggi intermedi

**Tracing dei comandi (`-x`):**
- Abilita `set -x` per il debug dello script
- Mostra ogni comando eseguito

**Esempio con debug:**
```bash
./condinapt -l packages.list -c system.conf -vv -x
```

<a id="force-cache-update--f"></a>
#### Forza aggiornamento cache (`-f`)

Forza CondinAPT a eseguire `apt update` prima dell'installazione:

```bash
./condinapt -l packages.list -c system.conf -f
```

<a id="advanced-features"></a>
## Funzionalità avanzate

<a id="array-support-in-configuration"></a>
### Supporto array in configurazione

CondinAPT può lavorare con variabili array nel file di configurazione:

**`system.conf`:**
```bash
SUPPORTED_ARCHITECTURES=("amd64" "i386" "arm64")
AVAILABLE_ENVIRONMENTS=("production" "staging" "development")
```

**`filters.map`:**
```text
arch=SUPPORTED_ARCHITECTURES
env=AVAILABLE_ENVIRONMENTS
```

**`packages.list`:**
```text
<a id="install-for-any-supported-architecture"></a>
# Install for any supported architecture
multilib-support +arch=amd64
<a id="install-for-any-available-environment"></a>
# Install for any available environment
monitoring-tools +env=production
```

<a id="special-packages"></a>
### Pacchetti speciali

CondinAPT ha il supporto integrato per pacchetti speciali che richiedono una gestione particolare:

**Pacchetti virtuali:**
- `qemu-kvm` - trattato come pacchetto virtuale

**Meccanismo di gestione:**
1. CondinAPT verifica se il pacchetto è virtuale tramite il comando `apt-cache show`
2. Se il pacchetto è marcato come "puramente virtuale", viene considerato disponibile per l'installazione
3. L'elenco dei pacchetti speciali è definito nell'array `SPECIAL_PACKAGES` all'interno dello script:
   ```bash
   SPECIAL_PACKAGES=("qemu-kvm")
   ```

**Estensione dell'elenco:** Per aggiungere nuovi pacchetti speciali, è necessario modificare l'array `SPECIAL_PACKAGES` nel codice di CondinAPT.

<a id="error-handling-and-recovery"></a>
## Gestione errori e recovery

<a id="mandatory-packages"></a>
### Pacchetti obbligatori (`!`)

Se un pacchetto è marcato come obbligatorio ma non viene trovato nei repository, CondinAPT:
1. Mostra un messaggio di errore
2. Interrompe l'esecuzione (tranne in modalità simulazione)
3. Restituisce codice di uscita 1

**Esempio:**
```text
!essential-package +pv=standard
```

Se `essential-package` non viene trovato nei repository, l'esecuzione verrà interrotta.

<a id="handling-unavailable-versions"></a>
### Gestione versioni non disponibili

**Versioni flessibili (`=`):**
- Se la versione esatta non è disponibile, viene installata qualsiasi versione disponibile
- Viene mostrato un avviso sull'indisponibilità della versione richiesta

**Versioni rigide (`==`):**
- Se la versione esatta non è disponibile, il pacchetto viene saltato
- Se il pacchetto è obbligatorio (`!`), l'esecuzione si interrompe

<a id="version-holding-apt-mark-hold"></a>
### Blocco versione (`apt-mark hold`)

CondinAPT blocca automaticamente le versioni dei pacchetti nei seguenti casi:
- Quando è stata installata esattamente la versione richiesta
- Per pacchetti con `==VERSION`, se la versione è stata trovata e installata
- Per pacchetti con `=VERSION`, se esattamente quella versione è stata trovata e installata

<a id="integration-with-build-systems"></a>
## Integrazione con sistemi di build

<a id="usage-in-automation-scripts"></a>
### Utilizzo in script di automazione

CondinAPT si integra facilmente in sistemi di build e script di automazione. Per maggiori dettagli sulla sintassi dei file pacchetti, vedi la sezione [Sintassi del file elenco pacchetti](#sintassi-del-file-elenco-pacchetti).

<a id="general-integration-example"></a>
### Esempio di integrazione generale:

**In uno script di automazione (`install.sh`):**
```bash
#!/bin/bash
set -e

<a id="define-base-paths"></a>
# Define base paths
SCRIPT_DIR="$(dirname "$(readlink -f "$0")")"
CONFIG_DIR="${SCRIPT_DIR}/config"

<a id="install-packages-via-condinapt"></a>
# Install packages via CondinAPT
./condinapt \
    -l "${SCRIPT_DIR}/packages.list" \
    -c "${CONFIG_DIR}/system.conf" \
    -m "${CONFIG_DIR}/filters.map"
```

<a id="universal-configuration-examples"></a>
### Esempi di configurazione universale

**Esempio di file di mappatura filtri (`filters.map`):**
```text
<a id="basic-system-parameters-1"></a>
# Basic system parameters
d=DISTRIBUTION
arch=ARCHITECTURE
st=SYSTEM_TYPE
env=ENVIRONMENT

<a id="additional-features"></a>
# Additional features
feat=FEATURES
locale=LOCALE
version=VERSION
```

**Esempio di configurazione (`system.conf`):**
```bash
<a id="basic-parameters"></a>
# Basic parameters
DISTRIBUTION="bookworm"
ARCHITECTURE="amd64"
SYSTEM_TYPE="server"
ENVIRONMENT="production"

<a id="system-capabilities"></a>
# System capabilities
FEATURES="web,database,monitoring"
LOCALE="en_US"
VERSION="1.0"
```

<a id="examples-of-real-world-scenarios"></a>
## Esempi di scenari reali

<a id="example-1-multimedia-server"></a>
### Esempio 1: Server Multimediale

**`packages.list`:**
```text
<a id="basic-multimedia-codecs---always"></a>
# Basic multimedia codecs - always
gstreamer1.0-plugins-base
gstreamer1.0-plugins-good

<a id="additional-codecs---not-for-minimal-installation"></a>
# Additional codecs - not for minimal installation
gstreamer1.0-plugins-bad -st=minimal
gstreamer1.0-plugins-ugly -st=minimal
gstreamer1.0-libav -st=minimal

<a id="professional-tools---only-for-full-configuration"></a>
# Professional tools - only for full configuration
ffmpeg +st=media-server
vlc +st=media-server

---

<a id="distribution-specific-packages-from-backports-for-older-distributions"></a>
# Distribution-specific packages from backports for older distributions
ffmpeg @bookworm-backports +d=bookworm
```

<a id="example-2-web-server-with-various-configurations"></a>
### Esempio 2: Server Web con Varie Configurazioni

**`packages.list`:**
```text
<a id="basic-web-server-components"></a>
# Basic web server components
nginx
openssl

<a id="database---only-for-full-installations"></a>
# Database - only for full installations
mysql-server +st=full-server -{env=minimal}
postgresql +st=database-server

<a id="php---for-web-servers"></a>
# PHP - for web servers
php-fpm +feat=php
php-mysql +{feat=php&st=full-server}

<a id="monitoring---not-for-development-environment"></a>
# Monitoring - not for development environment
prometheus-node-exporter -env=development
htop +env=production
```

<a id="example-3-container-platform"></a>
### Esempio 3: Piattaforma Container

**`packages.list`:**
```text
<a id="basic-containerization-tools"></a>
# Basic containerization tools
docker.io
containerd

<a id="kubernetes---only-for-cluster-installations"></a>
# Kubernetes - only for cluster installations
kubectl +st=k8s-node
kubelet +st=k8s-master
kubeadm +st=k8s-master

<a id="container-monitoring"></a>
# Container monitoring
docker-compose +env=development
portainer +feat=gui

<a id="network-tools---exclude-for-minimal-installations"></a>
# Network tools - exclude for minimal installations
bridge-utils -st=minimal
iptables-persistent -st=minimal
```

<a id="example-4-advanced-filter-usage"></a>
### Esempio 4: Uso Avanzato dei Filtri

**`packages.list`:**
```text
<a id="complex-conditions-for-databases"></a>
# Complex conditions for databases
postgresql +{st=database-server&env=production} +arch=amd64
mysql-server +{st=web-server|st=full-server} -env=minimal

<a id="monitoring-with-exclusions"></a>
# Monitoring with exclusions
prometheus +env=production -st=desktop
grafana +{env=production|env=staging} +feat=monitoring

<a id="alternatives-with-conditions"></a>
# Alternatives with conditions
nginx +st=web-server || apache2 +st=legacy-server || lighttpd -st=full-server

<a id="localization-for-different-environments"></a>
# Localization for different environments
language-pack-en +locale=en_US +env=production
language-pack-ru +locale=ru_RU -{env=minimal&st=embedded}
fonts-dejavu +{locale=ru_RU|locale=de_DE} +feat=gui
```

<a id="optimization-tips"></a>
## Suggerimenti per l'Ottimizzazione

<a id="organizing-package-lists"></a>
### Organizzazione delle Liste di Pacchetti

1. **Raggruppamento per funzionalità:**
```text
#=== System ===
systemd
dbus

#=== Network ===
network-manager
wireless-tools

#=== Multimedia ===
pulseaudio
alsa-utils
```

2. **Utilizzo delle code per le dipendenze:**
```text
<a id="base-system---first-queue"></a>
# Base system - first queue
build-essential
pkg-config
---
<a id="development-libraries---second-queue"></a>
# Development libraries - second queue
libgtk-3-dev
libqt5-dev
---
<a id="applications---third-queue"></a>
# Applications - third queue
gedit
qtcreator
```

3. **Ottimizzazione delle condizioni:**
```text
<a id="inefficient"></a>
# Inefficient
package1 +st=server +env=production
package2 +st=server +env=production
package3 +st=server +env=production

<a id="better-to-group"></a>
# Better to group
package1 +{st=server&env=production}
package2 +{st=server&env=production}
package3 +{st=server&env=production}
```

<a id="performance"></a>
### Prestazioni

- Usa code prioritarie per i pacchetti critici
- Minimizza il numero di code
- Raggruppa i pacchetti correlati in un'unica coda
- Utilizza la cache APT per build di grandi dimensioni

<a id="troubleshooting"></a>
## Risoluzione dei Problemi

<a id="common-issues"></a>
### Problemi Comuni

**Problema:** Il pacchetto non viene installato nonostante le condizioni corrette
**Soluzione:** Verifica con il flag `-vv` per informazioni dettagliate sui filtri

**Problema:** CondinAPT si interrompe su un pacchetto obbligatorio
**Soluzione:** Controlla la disponibilità del pacchetto nei repository o utilizza un fallback. Vedi la sezione [Gestione degli Errori e Ripristino](#error-handling-and-recovery)

**Problema:** Comportamento inatteso con le versioni dei pacchetti
**Soluzione:** Usa la [modalità simulazione](#operating-modes-and-debugging) (`-s`) per la verifica

<a id="debugging-filters"></a>
### Debug dei Filtri

```bash
<a id="check-a-specific-package"></a>
# Check a specific package
echo "package-name +condition" | ./condinapt -l /dev/stdin -c system.conf -s -vv

<a id="check-the-entire-list-in-simulation-mode"></a>
# Check the entire list in simulation mode
./condinapt -l packages.list -c system.conf -s -vv
```

<a id="checking-package-availability"></a>
### Verifica della Disponibilità dei Pacchetti

```bash
<a id="check-without-installation"></a>
# Check without installation
./condinapt -l packages.list -c system.conf -C

<a id="view-package-information"></a>
# View package information
apt-cache policy package-name
apt-cache madison package-name
```
