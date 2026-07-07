<a id="session-management-in-minios"></a>
# Gestione delle Sessioni in MiniOS 🔄

<a id="what-are-sessions"></a>
## 🤔 Cosa sono le Sessioni?

Le sessioni di MiniOS offrono uno spazio di archiviazione persistente per le tue modifiche, permettendoti di:

- **Salvare le modifiche** effettuate durante una sessione live
- **Riprendere il lavoro** da dove l’avevi lasciato dopo il riavvio
- **Gestire più** ambienti di lavoro separati
- **Passare tra** diverse configurazioni

Le sessioni utilizzano la tecnologia **Union Filesystem** (AUFS o OverlayFS) per sovrapporre le modifiche al sistema base in sola lettura.

---

<a id="session-types-and-modes"></a>
## 📋 Tipi e Modalità di Sessione

<a id="session-actions"></a>
### **Azioni Sessione**

- **`resume`** - Continua dall’ultima sessione utilizzata (predefinito)
- **`new`** - Crea una nuova sessione
- **`ask`** - Selezione interattiva della sessione durante l’avvio
- **`fresh`** - Nessuna persistenza (sessione temporanea)

<a id="storage-modes"></a>
### **Modalità di Archiviazione**

- **`native`** - Archiviazione diretta su filesystem (richiede filesystem POSIX: ext4, btrfs, xfs)
- **`dynfilefs`** - File contenitore espandibili (funziona su qualsiasi filesystem, consigliato per FAT32/NTFS/exFAT)
- **`raw`** - File immagine a dimensione fissa (funziona su qualsiasi filesystem)

---

<a id="boot-parameters-for-session-control"></a>
## 🚀 Parametri di Avvio per il Controllo delle Sessioni

<a id="core-session-parameters"></a>
### **Parametri Principali della Sessione**

| Parametro | Valori | Descrizione |
|-----------|--------|-------------|
| `perch` | - | Abilita le modifiche persistenti |
| `perchdir` | `resume` \| `new` \| `ask` \| `/path` | Azione sessione o directory |
| `perchmode` | `native` \| `dynfilefs` \| `raw` | Modalità di archiviazione |
| `perchsize` | `<size_in_MB>` | Dimensione iniziale per modalità contenitore/immagine |

<a id="session-directory-structure"></a>
### **Struttura delle Directory di Sessione**

```
/minios/changes/
├── session.conf          # Session configuration (default format)
├── session.json          # JSON metadata (when jq is available)
├── 1/                     # Session #1 directory
├── 2/                     # Session #2 directory
└── N/                     # Session #N directory
```

---

<a id="bootloader-integration"></a>
## 🎛️ Integrazione con il Bootloader

<a id="grub-configuration"></a>
### **Configurazione GRUB**

MiniOS fornisce voci di menu GRUB preconfigurate per le diverse modalità di sessione:

```bash
<a id="resume-previous-session"></a>
# Resume previous session
linux /minios/boot/vmlinuz... perchdir=resume

<a id="start-new-session"></a>
# Start new session  
linux /minios/boot/vmlinuz... perchdir=new

<a id="interactive-session-selection"></a>
# Interactive session selection
linux /minios/boot/vmlinuz... perchdir=ask

<a id="fresh-start-no-persistence"></a>
# Fresh start (no persistence)
linux /minios/boot/vmlinuz... 
```

<a id="syslinux-configuration"></a>
### **Configurazione SYSLINUX**

Voci corrispondenti per SYSLINUX:

```bash
LABEL default
MENU LABEL Run MiniOS (Resume previous session)
APPEND ... perchdir=resume

LABEL perch
MENU LABEL Run MiniOS (Start a new session)  
APPEND ... perchdir=new

LABEL asksession
MENU LABEL Run MiniOS (Choose session during startup)
APPEND ... perchdir=ask

LABEL live
MENU LABEL Run MiniOS (Fresh start)
APPEND ...
```

---

<a id="session-management-commands"></a>
## 🔧 Comandi per la Gestione delle Sessioni

<a id="using-minios-session-manager-gui"></a>
### **Utilizzo di MiniOS Session Manager (GUI)**

```bash
<a id="launch-graphical-session-manager"></a>
# Launch graphical session manager
minios-session-manager
```

**Funzionalità:**
- Visualizza tutte le sessioni disponibili con i metadati
- Crea nuove sessioni con modalità differenti
- Attiva/cambia sessione
- Elimina sessioni vecchie
- Pulisci sessioni più vecchie di un certo numero di giorni

<a id="using-minios-session-cli"></a>
### **Utilizzo di minios-session (CLI)**

⚠️ **Privilegi Amministrativi Richiesti:**

Lo strumento CLI richiede privilegi root e li controllerà automaticamente. Esegui i comandi con `sudo` o tramite `pkexec`:

```bash
sudo minios-session list
<a id="or"></a>
# or
pkexec minios-session activate 3
```

<a id="basic-commands"></a>
#### **Comandi di Base:**

```bash
<a id="list-all-sessions"></a>
# List all sessions
sudo minios-session list

<a id="show-currently-active-session-will-boot-next"></a>
# Show currently active session (will boot next)
sudo minios-session active

<a id="show-currently-running-session-current-boot"></a>
# Show currently running session (current boot)
sudo minios-session running

<a id="check-filesystem-compatibility-and-session-directory-status"></a>
# Check filesystem compatibility and session directory status
sudo minios-session info
sudo minios-session status

<a id="create-new-sessions-using-positional-arguments"></a>
# Create new sessions (using positional arguments)
sudo minios-session create native
sudo minios-session create dynfilefs 2000
sudo minios-session create raw 2000

<a id="activate-specific-session"></a>
# Activate specific session
sudo minios-session activate 3

<a id="delete-session"></a>
# Delete session
sudo minios-session delete 2

<a id="resize-session-dynfilefsraw-modes-only"></a>
# Resize session (dynfilefs/raw modes only)
sudo minios-session resize 1 8000

<a id="export-session-to-archive"></a>
# Export session to archive
sudo minios-session export 1 /path/to/backup.tar.zst

<a id="import-session-from-archive"></a>
# Import session from archive
sudo minios-session import /path/to/backup.tar.zst
sudo minios-session import /path/to/backup.tar.zst dynfilefs  # with mode conversion

<a id="copy-session-with-optional-mode-conversion"></a>
# Copy session with optional mode conversion
sudo minios-session copy 1 2              # copy keeping same mode
sudo minios-session copy 1 3 raw          # copy and convert to raw mode
sudo minios-session copy 1 4 native 3000  # copy, convert to native, set size

<a id="cleanup-old-sessions-older-than-30-days"></a>
# Cleanup old sessions (older than 30 days)
sudo minios-session cleanup --days 30
```

<a id="advanced-options"></a>
#### **Opzioni Avanzate:**

```bash
<a id="json-output-for-automation-available-for-all-commands"></a>
# JSON output for automation (available for all commands)
sudo minios-session --json list
sudo minios-session --json info
sudo minios-session --json active
sudo minios-session --json running
sudo minios-session --json status
sudo minios-session --json create native
sudo minios-session --json activate 2
sudo minios-session --json delete 3
sudo minios-session --json cleanup --days 30
sudo minios-session --json resize 1 8000
sudo minios-session --json export 1 backup.tar.zst
sudo minios-session --json import backup.tar.zst
sudo minios-session --json copy 1 2 native

<a id="custom-sessions-directory"></a>
# Custom sessions directory
sudo minios-session --sessions-dir /custom/path list
sudo minios-session --sessions-dir /mnt/usb/sessions create native
```

<a id="key-command-differences"></a>
#### **Differenze Principali tra i Comandi:**

- `active` - Mostra la sessione che verrà utilizzata al prossimo avvio
- `running` - Mostra la sessione attualmente in uso (se presente)
- `resize` - Modifica la dimensione della sessione (solo per modalità dynfilefs/raw)
- `export` - Esporta la sessione in un archivio .tar.zst per backup
- `import` - Importa una sessione da archivio con eventuale conversione di modalità
- `copy` - Copia una sessione con eventuale conversione di modalità
- `info` - Verifica la compatibilità del filesystem e fornisce raccomandazioni

---

<a id="session-backup-and-migration"></a>
## 📦 Backup e Migrazione delle Sessioni

<a id="export-sessions"></a>
### **Esportazione delle Sessioni**

Esporta le sessioni in archivi compressi per backup o trasferimento:

```bash
<a id="export-session-to-archive-1"></a>
# Export session to archive
sudo minios-session export 1 /backup/session1.tar.zst

<a id="export-with-json-output"></a>
# Export with JSON output
sudo minios-session --json export 2 /backup/session2.tar.zst
```

**Funzionalità:**
- Crea un archivio compresso .tar.zst
- Mantiene tutti i dati e i metadati della sessione
- Può essere importato su qualsiasi sistema MiniOS
- Compressione automatica per ottimizzare lo spazio

<a id="import-sessions"></a>
### **Importazione delle Sessioni**

Importa sessioni da archivi con conversione opzionale della modalità:

```bash
<a id="import-session-keeping-original-mode"></a>
# Import session keeping original mode
sudo minios-session import /backup/session1.tar.zst

<a id="import-and-convert-to-different-mode"></a>
# Import and convert to different mode
sudo minios-session import /backup/session1.tar.zst dynfilefs
sudo minios-session import /backup/session2.tar.zst raw
sudo minios-session import /backup/session3.tar.zst native

<a id="import-with-json-output"></a>
# Import with JSON output
sudo minios-session --json import /backup/session.tar.zst
```

**Funzionalità:**
- Ripristina i dati della sessione dall’archivio
- Converte automaticamente tra modalità di archiviazione se specificato
- Salta i file già esistenti per evitare la perdita di dati
- Crea automaticamente un nuovo numero di sessione

<a id="copy-and-convert-sessions"></a>
### **Copia e Conversione delle Sessioni**

Copia le sessioni tra diverse modalità di archiviazione:

```bash
<a id="copy-session-keeping-same-mode"></a>
# Copy session keeping same mode
sudo minios-session copy 1 2

<a id="copy-and-convert-to-different-mode"></a>
# Copy and convert to different mode
sudo minios-session copy 1 3 raw           # convert to raw mode
sudo minios-session copy 1 4 dynfilefs     # convert to dynfilefs
sudo minios-session copy 1 5 native        # convert to native

<a id="copy-with-custom-size-for-rawdynfilefs"></a>
# Copy with custom size (for raw/dynfilefs)
sudo minios-session copy 1 6 raw 4000      # 4GB raw image
sudo minios-session copy 2 7 dynfilefs 2000 # 2GB dynfilefs
```

**Conversioni Supportate:**
- native ⇄ dynfilefs ⇄ raw
- Tutte le combinazioni di modalità supportate
- Gestione automatica della dimensione
- Mantiene i dati della sessione durante la conversione

**Casi d’Uso:**
- Migrazione da filesystem FAT32 a ext4 (dynfilefs → native)
- Creazione di sessioni portatili (native → dynfilefs/raw)
- Ottimizzazione per filesystem differenti
- Backup delle sessioni con modalità diverse

---

<a id="session-storage-modes-in-detail"></a>
## 🏗️ Dettaglio delle Modalità di Archiviazione Sessione

<a id="native-mode"></a>
### **Modalità Native**

**Ideale per:** Sistemi su filesystem POSIX (ext4, btrfs, xfs)

```bash
<a id="enable-native-mode"></a>
# Enable native mode
perchmode=native
```

**Caratteristiche:**
- Accesso diretto al filesystem senza contenitore
- Piena compatibilità POSIX (hard link, permessi, attributi estesi)
- Migliori prestazioni tra tutte le modalità
- **Requisiti:** Filesystem compatibile POSIX (ext4, btrfs, xfs)
- **Non compatibile:** FAT32, NTFS, exFAT

<a id="dynfilefs-mode"></a>
### **Modalità DynFileFS**

**Ideale per:** Filesystem non POSIX (FAT32, NTFS, exFAT)

```bash
<a id="enable-dynfilefs-mode-with-initial-size"></a>
# Enable dynfilefs mode with initial size
perchmode=dynfilefs perchsize=2000
```

**Caratteristiche:**
- Contenitore espandibile con filesystem ext4 all’interno
- Si espande automaticamente fino allo spazio disponibile
- Funziona su qualsiasi tipo di filesystem
- Leggero overhead prestazionale rispetto alla modalità native
- **Dimensione predefinita:** 1000MB, espandibile dinamicamente
- **Consigliato per:** filesystem FAT32, NTFS, exFAT

<a id="raw-mode"></a>
### **Modalità Raw**

**Ideale per:** Esigenze a dimensione fissa su qualsiasi filesystem

```bash
<a id="enable-raw-mode-with-fixed-size"></a>
# Enable raw mode with fixed size
perchmode=raw perchsize=2000
```

**Caratteristiche:**
- Immagine a dimensione fissa con filesystem ext4 all’interno
- Utilizzo del disco prevedibile e costante
- Funziona su qualsiasi tipo di filesystem
- La dimensione deve essere specificata alla creazione
- **Dimensione predefinita:** 1000MB se non specificato
- **Casi d’uso:** Sessioni portatili, quote di archiviazione, allocazione spazio prevedibile

---

<a id="session-metadata-and-compatibility"></a>
## 🗂️ Metadati e Compatibilità delle Sessioni

<a id="session-metadata-formats"></a>
### **Formati dei Metadati di Sessione**

**Formato Predefinito (session.conf):**
```bash
default=2
session_mode[1]=native
session_version[1]=5.0.0
session_edition[1]=standard
session_union[1]=overlayfs
session_mode[2]=dynfilefs
session_version[2]=5.0.0
session_edition[2]=standard
session_union[2]=overlayfs
```

**Formato JSON (se jq è disponibile):**
```json
{
  "default": "2",
  "sessions": {
    "1": {
      "mode": "native",
      "version": "5.0.0",
      "edition": "standard",
      "union": "overlayfs"
    },
    "2": {
      "mode": "dynfilefs", 
      "version": "5.0.0",
      "edition": "standard",
      "union": "overlayfs"
    }
  }
}
```

> **Nota:** MiniOS rileva automaticamente se `jq` è disponibile e utilizza il formato JSON quando possibile, altrimenti passa al formato conf tradizionale.

<a id="compatibility-checking"></a>
### **Verifica della Compatibilità**

MiniOS controlla automaticamente la compatibilità delle sessioni:

- **Versione diversa** - Crea una nuova sessione se la versione di MiniOS è differente
- **Edizione diversa** - Crea una nuova sessione se l’edizione è diversa (standard/toolbox/ultra)
- **Union FS diverso** - Crea una nuova sessione se il filesystem union è diverso (aufs/overlayfs)
- **Cambio modalità** - Crea una nuova sessione se cambia la modalità di archiviazione

<a id="warning-system"></a>
### **Sistema di Avvisi**

Quando si selezionano sessioni non compatibili, MiniOS mostra degli avvisi:
- Avvisi di incompatibilità di versione
- Notifiche di edizione differente
- Problemi di compatibilità con il filesystem union
- Possibilità di procedere a rischio dell’utente

---

<a id="advanced-session-configuration"></a>
## 🎯 Configurazione Avanzata delle Sessioni

<a id="custom-session-locations"></a>
### **Percorsi Personalizzati delle Sessioni**

```bash
<a id="specify-custom-session-directory"></a>
# Specify custom session directory
perchdir=/dev/sda2/my-sessions

<a id="use-labeled-partition"></a>
# Use labeled partition  
perchdir=label:MYSESSIONS/work

<a id="interactive-disk-selection"></a>
# Interactive disk selection
perchdir=askdisk
```

<a id="session-size-management"></a>
### **Gestione Dimensione Sessione**

```bash
<a id="auto-size-for-dynfilefs-uses-90-of-available-space"></a>
# Auto-size for dynfilefs (uses 90% of available space)
perchmode=dynfilefs perchsize=0

<a id="fixed-size-for-any-mode"></a>
# Fixed size for any mode
perchsize=8000  # 8GB

<a id="size-limits-per-filesystem"></a>
# Size limits per filesystem:
<a id="fat32-maximum-4095mb-4gb-limit"></a>
# - FAT32: Maximum 4095MB (4GB limit)
<a id="others-limited-by-available-space"></a>
# - Others: Limited by available space
```

<a id="automatic-session-management"></a>
### **Gestione automatica delle sessioni**

```bash
<a id="resume-last-session-default-behavior"></a>
# Resume last session (default behavior)
perchdir=resume

<a id="force-new-session-creation"></a>
# Force new session creation
perchdir=new

<a id="interactive-session-management"></a>
# Interactive session management
perchdir=ask
```

---

<a id="troubleshooting-sessions"></a>
## 🛠️ Risoluzione dei problemi delle sessioni

<a id="common-issues"></a>
### **Problemi comuni**

<a id="session-not-found"></a>
#### **Sessione non trovata**

```bash
<a id="check-session-directory"></a>
# Check session directory
ls -la /minios/changes/

<a id="verify-session-metadata"></a>
# Verify session metadata  
cat /minios/changes/session.conf
<a id="or-if-json-format-is-used"></a>
# or if JSON format is used:
cat /minios/changes/session.json
```

<a id="permission-issues"></a>
#### **Problemi di autorizzazione**

```bash
<a id="check-directory-permissions"></a>
# Check directory permissions
ls -ld /minios/changes/

<a id="verify-filesystem-mount-options"></a>
# Verify filesystem mount options
mount | grep changes
```

<a id="storage-mode-failures"></a>
#### **Errori nella modalità di archiviazione**

```bash
<a id="native-mode-falls-back-to-dynfilefs-automatically"></a>
# Native mode falls back to dynfilefs automatically
<a id="check-system-logs-for-details"></a>
# Check system logs for details
sudo minios-session status
sudo minios-session info  # Show filesystem compatibility
```

<a id="session-recovery"></a>
### **Recupero sessione**

```bash
<a id="list-all-sessions-and-their-status"></a>
# List all sessions and their status
sudo minios-session list

<a id="check-session-integrity-and-filesystem-info"></a>
# Check session integrity and filesystem info
sudo minios-session status
sudo minios-session info

<a id="show-active-vs-running-session-status"></a>
# Show active vs running session status
sudo minios-session active
sudo minios-session running

<a id="create-new-session-if-corrupted"></a>
# Create new session if corrupted
sudo minios-session create native
```

<a id="cleaning-up-sessions"></a>
### **Pulizia delle sessioni**

```bash
<a id="remove-sessions-older-than-30-days"></a>
# Remove sessions older than 30 days
sudo minios-session cleanup --days 30

<a id="delete-specific-session-safe-method"></a>
# Delete specific session (safe method)
sudo minios-session delete 3

<a id="manual-session-removal-advanced-users-only"></a>
# Manual session removal (advanced users only)
sudo rm -rf /minios/changes/session_number/
```

---

<a id="session-best-practices"></a>
## 📊 Best practice per le sessioni

<a id="choosing-storage-modes"></a>
### **Scelta delle modalità di archiviazione**

- **Modalità nativa:** Usare quando MiniOS è su filesystem POSIX (ext4, btrfs, xfs) - migliori prestazioni
- **Modalità DynFileFS:** Usare per filesystem FAT32, NTFS, exFAT - gestione automatica dello spazio
- **Modalità raw:** Usare quando serve una dimensione fissa su qualsiasi filesystem - utilizzo disco prevedibile

<a id="size-planning"></a>
### **Pianificazione delle dimensioni**

- **Sessioni piccole:** 1-2GB per modifiche di configurazione di base
- **Sviluppo:** 4-8GB per ambienti di sviluppo
- **Carichi di lavoro intensi:** 8GB+ per installazione software estesa

<a id="session-management"></a>
### **Gestione delle sessioni**

- Pulisci regolarmente le sessioni obsolete
- Usa nomi descrittivi per le sessioni nella gestione manuale
- Monitora l'utilizzo dello spazio su disco
- Mantieni almeno una sessione funzionante per il recupero

<a id="performance-optimization"></a>
### **Ottimizzazione delle prestazioni**

- Usa la modalità nativa quando possibile per le migliori prestazioni
- Conserva le sessioni su dispositivi di archiviazione veloci
- Considera l'uso di SSD per le sessioni utilizzate frequentemente

---
