<a id="session-management-in-minios"></a>
# Gestion des sessions dans MiniOS 🔄

<a id="what-are-sessions"></a>
## 🤔 Qu'est-ce qu'une session ?

Les sessions MiniOS offrent un stockage persistant de vos modifications, vous permettant de :

- **Sauvegarder les modifications** effectuées pendant une session live
- **Reprendre votre travail** là où vous l'avez laissé après un redémarrage
- **Gérer plusieurs** environnements de travail distincts
- **Basculer entre** différentes configurations

Les sessions utilisent la technologie **Union Filesystem** (AUFS ou OverlayFS) pour superposer les modifications au-dessus du système de base en lecture seule.

---

<a id="session-types-and-modes"></a>
## 📋 Types et modes de session

<a id="session-actions"></a>
### **Actions sur les sessions**

- **`resume`** - Continuer à partir de la dernière session utilisée (par défaut)
- **`new`** - Créer une nouvelle session
- **`ask`** - Sélection interactive de la session au démarrage
- **`fresh`** - Sans persistance (session temporaire)

<a id="storage-modes"></a>
### **Modes de stockage**

- **`native`** - Stockage direct sur le système de fichiers (nécessite un système de fichiers POSIX : ext4, btrfs, xfs)
- **`dynfilefs`** - Fichiers conteneurs extensibles (fonctionne sur tout système de fichiers, recommandé pour FAT32/NTFS/exFAT)
- **`raw`** - Fichiers image de taille fixe (fonctionne sur tout système de fichiers)

---

<a id="boot-parameters-for-session-control"></a>
## 🚀 Paramètres de démarrage pour le contrôle des sessions

<a id="core-session-parameters"></a>
### **Paramètres principaux des sessions**

| Paramètre | Valeurs | Description |
|-----------|--------|-------------|
| `perch` | - | Active la persistance des modifications |
| `perchdir` | `resume` \| `new` \| `ask` \| `/path` | Action ou dossier de session |
| `perchmode` | `native` \| `dynfilefs` \| `raw` | Mode de stockage |
| `perchsize` | `<size_in_MB>` | Taille initiale pour les modes conteneur/image |

<a id="session-directory-structure"></a>
### **Structure du dossier de session**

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
## 🎛️ Intégration au bootloader

<a id="grub-configuration"></a>
### **Configuration GRUB**

MiniOS propose des entrées de menu GRUB préconfigurées pour différents modes de session :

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
### **Configuration SYSLINUX**

Entrées SYSLINUX correspondantes :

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
## 🔧 Commandes de gestion des sessions

<a id="using-minios-session-manager-gui"></a>
### **Utilisation du gestionnaire de sessions MiniOS (GUI)**

```bash
<a id="launch-graphical-session-manager"></a>
# Launch graphical session manager
minios-session-manager
```

**Fonctionnalités :**
- Afficher toutes les sessions disponibles avec leurs métadonnées
- Créer de nouvelles sessions avec différents modes
- Activer/basculer entre les sessions
- Supprimer les anciennes sessions
- Nettoyer les sessions plus anciennes qu'un nombre de jours spécifié

<a id="using-minios-session-cli"></a>
### **Utilisation de minios-session (CLI)**

⚠️ **Privilèges administrateur requis :**

L'outil en ligne de commande nécessite les droits root et les vérifie automatiquement. Exécutez les commandes avec `sudo` ou via `pkexec` :

```bash
sudo minios-session list
<a id="or"></a>
# or
pkexec minios-session activate 3
```

<a id="basic-commands"></a>
#### **Commandes de base :**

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
#### **Options avancées :**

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
#### **Principales différences de commandes :**

- `active` - Affiche la session qui sera utilisée au prochain démarrage
- `running` - Affiche la session actuellement utilisée (le cas échéant)
- `resize` - Modifier la taille de la session (seulement pour les modes dynfilefs/raw)
- `export` - Exporter la session vers une archive .tar.zst pour sauvegarde
- `import` - Importer une session depuis une archive avec conversion de mode optionnelle
- `copy` - Copier une session avec conversion de mode optionnelle
- `info` - Vérifier la compatibilité du système de fichiers et recommandations

---

<a id="session-backup-and-migration"></a>
## 📦 Sauvegarde et migration des sessions

<a id="export-sessions"></a>
### **Exporter des sessions**

Exportez les sessions vers des archives compressées pour sauvegarde ou transfert :

```bash
<a id="export-session-to-archive-1"></a>
# Export session to archive
sudo minios-session export 1 /backup/session1.tar.zst

<a id="export-with-json-output"></a>
# Export with JSON output
sudo minios-session --json export 2 /backup/session2.tar.zst
```

**Fonctionnalités :**
- Crée une archive compressée .tar.zst
- Préserve toutes les données et métadonnées de session
- Peut être importée sur n'importe quel système MiniOS
- Compression automatique pour optimiser l'espace

<a id="import-sessions"></a>
### **Importer des sessions**

Importez des sessions depuis des archives avec conversion de mode optionnelle :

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

**Fonctionnalités :**
- Restaure les données de session depuis une archive
- Convertit automatiquement entre les modes de stockage si précisé
- Ignore les fichiers existants pour éviter toute perte de données
- Crée automatiquement un nouveau numéro de session

<a id="copy-and-convert-sessions"></a>
### **Copier et convertir des sessions**

Copiez des sessions entre différents modes de stockage :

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

**Conversions prises en charge :**
- native ⇄ dynfilefs ⇄ raw
- Toutes les combinaisons de modes sont supportées
- Gestion automatique de la taille
- Préserve les données de session lors de la conversion

**Cas d'usage :**
- Migrer de FAT32 vers ext4 (dynfilefs → native)
- Créer des sessions portables (native → dynfilefs/raw)
- Optimiser pour différents systèmes de fichiers
- Sauvegarder des sessions avec différents modes

---

<a id="session-storage-modes-in-detail"></a>
## 🏗️ Détail des modes de stockage de session

<a id="native-mode"></a>
### **Mode natif**

**Idéal pour :** Systèmes sur des systèmes de fichiers POSIX (ext4, btrfs, xfs)

```bash
<a id="enable-native-mode"></a>
# Enable native mode
perchmode=native
```

**Caractéristiques :**
- Accès direct au système de fichiers sans conteneur
- Conformité POSIX totale (liens physiques, permissions, attributs étendus)
- Meilleures performances parmi tous les modes
- **Exigences :** Système de fichiers compatible POSIX (ext4, btrfs, xfs)
- **Non compatible :** FAT32, NTFS, exFAT

<a id="dynfilefs-mode"></a>
### **Mode DynFileFS**

**Idéal pour :** Systèmes de fichiers non POSIX (FAT32, NTFS, exFAT)

```bash
<a id="enable-dynfilefs-mode-with-initial-size"></a>
# Enable dynfilefs mode with initial size
perchmode=dynfilefs perchsize=2000
```

**Caractéristiques :**
- Conteneur extensible avec un système de fichiers ext4 à l'intérieur
- S'agrandit automatiquement selon l'espace disponible
- Fonctionne sur tout type de système de fichiers
- Légère surcharge de performance par rapport au natif
- **Taille par défaut :** 1000 Mo, expansion dynamique
- **Recommandé pour :** systèmes de fichiers FAT32, NTFS, exFAT

<a id="raw-mode"></a>
### **Mode Raw**

**Idéal pour :** Besoins de taille fixe sur tout système de fichiers

```bash
<a id="enable-raw-mode-with-fixed-size"></a>
# Enable raw mode with fixed size
perchmode=raw perchsize=2000
```

**Caractéristiques :**
- Image de taille fixe avec système de fichiers ext4 à l'intérieur
- Utilisation disque prévisible et constante
- Fonctionne sur tout type de système de fichiers
- Taille à spécifier lors de la création
- **Taille par défaut :** 1000 Mo si non spécifié
- **Cas d'usage :** Sessions portables, quotas de stockage, allocation d'espace prévisible

---

<a id="session-metadata-and-compatibility"></a>
## 🗂️ Métadonnées de session et compatibilité

<a id="session-metadata-formats"></a>
### **Formats des métadonnées de session**

**Format par défaut (session.conf) :**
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

**Format JSON (si jq est disponible) :**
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

> **Remarque :** MiniOS détecte automatiquement si `jq` est disponible et utilise le format JSON quand c'est possible, sinon il revient au format conf traditionnel.

<a id="compatibility-checking"></a>
### **Vérification de la compatibilité**

MiniOS vérifie automatiquement la compatibilité des sessions :

- **Incompatibilité de version** - Crée une nouvelle session si la version de MiniOS diffère
- **Incompatibilité d'édition** - Crée une nouvelle session si l'édition diffère (standard/toolbox/ultra)
- **Incompatibilité Union FS** - Crée une nouvelle session si le système de fichiers union diffère (aufs/overlayfs)
- **Changement de mode** - Crée une nouvelle session si le mode de stockage change

<a id="warning-system"></a>
### **Système d’avertissement**

Lors de la sélection de sessions incompatibles, MiniOS affiche des avertissements :
- Avertissements d’incompatibilité de version
- Notifications de différence d’édition
- Problèmes de compatibilité du système de fichiers union
- Option de continuer à vos risques et périls

---

<a id="advanced-session-configuration"></a>
## 🎯 Configuration avancée des sessions

<a id="custom-session-locations"></a>
### **Emplacements personnalisés pour les sessions**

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
### **Gestion de la taille des sessions**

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
### **Gestion automatique des sessions**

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
## 🛠️ Dépannage des sessions

<a id="common-issues"></a>
### **Problèmes courants**

<a id="session-not-found"></a>
#### **Session introuvable**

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
#### **Problèmes de permissions**

```bash
<a id="check-directory-permissions"></a>
# Check directory permissions
ls -ld /minios/changes/

<a id="verify-filesystem-mount-options"></a>
# Verify filesystem mount options
mount | grep changes
```

<a id="storage-mode-failures"></a>
#### **Échecs du mode de stockage**

```bash
<a id="native-mode-falls-back-to-dynfilefs-automatically"></a>
# Native mode falls back to dynfilefs automatically
<a id="check-system-logs-for-details"></a>
# Check system logs for details
sudo minios-session status
sudo minios-session info  # Show filesystem compatibility
```

<a id="session-recovery"></a>
### **Récupération de session**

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
### **Nettoyage des sessions**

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
## 📊 Bonnes pratiques pour les sessions

<a id="choosing-storage-modes"></a>
### **Choisir les modes de stockage**

- **Mode natif :** À utiliser lorsque MiniOS est sur un système de fichiers POSIX (ext4, btrfs, xfs) – meilleures performances
- **Mode DynFileFS :** À privilégier pour les systèmes de fichiers FAT32, NTFS, exFAT – gestion automatique de l’espace
- **Mode brut :** À utiliser lorsque vous avez besoin d’une taille fixe sur n’importe quel système de fichiers – occupation disque prévisible

<a id="size-planning"></a>
### **Planification de la taille**

- **Petites sessions :** 1-2 Go pour des modifications de configuration basiques
- **Développement :** 4-8 Go pour des environnements de développement
- **Charges lourdes :** 8 Go+ pour des installations logicielles importantes

<a id="session-management"></a>
### **Gestion des sessions**

- Nettoyez régulièrement les anciennes sessions
- Utilisez des noms de session explicites en gestion manuelle
- Surveillez l’utilisation de l’espace disque
- Conservez au moins une session stable connue pour la récupération

<a id="performance-optimization"></a>
### **Optimisation des performances**

- Utilisez le mode natif lorsque possible pour de meilleures performances
- Placez le stockage des sessions sur des supports rapides
- Privilégiez un SSD pour les sessions fréquemment utilisées

---
