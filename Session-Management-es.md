<a id="session-management-in-minios"></a>
# Gestión de Sesiones en MiniOS 🔄

<a id="what-are-sessions"></a>
## 🤔 ¿Qué son las Sesiones?

Las sesiones de MiniOS proporcionan almacenamiento persistente para tus cambios, permitiéndote:

- **Guardar los cambios** realizados durante una sesión en vivo
- **Reanudar el trabajo** desde donde lo dejaste después de reiniciar
- **Gestionar múltiples** entornos de trabajo separados
- **Cambiar entre** diferentes configuraciones

Las sesiones utilizan tecnología de **Union Filesystem** (AUFS u OverlayFS) para superponer los cambios sobre el sistema base de solo lectura.

---

<a id="session-types-and-modes"></a>
## 📋 Tipos y Modos de Sesión

<a id="session-actions"></a>
### **Acciones de Sesión**

- **`resume`** - Continuar desde la última sesión utilizada (predeterminado)
- **`new`** - Crear una nueva sesión
- **`ask`** - Selección interactiva de sesión durante el arranque
- **`fresh`** - Sin persistencia (sesión temporal)

<a id="storage-modes"></a>
### **Modos de Almacenamiento**

- **`native`** - Almacenamiento directo en el sistema de archivos (requiere sistema de archivos POSIX: ext4, btrfs, xfs)
- **`dynfilefs`** - Archivos contenedor expandibles (funciona en cualquier sistema de archivos, recomendado para FAT32/NTFS/exFAT)
- **`raw`** - Archivos de imagen de tamaño fijo (funciona en cualquier sistema de archivos)

---

<a id="boot-parameters-for-session-control"></a>
## 🚀 Parámetros de Arranque para Control de Sesión

<a id="core-session-parameters"></a>
### **Parámetros Principales de Sesión**

| Parámetro | Valores | Descripción |
|-----------|--------|-------------|
| `perch` | - | Habilita cambios persistentes |
| `perchdir` | `resume` \| `new` \| `ask` \| `/path` | Acción de sesión o directorio |
| `perchmode` | `native` \| `dynfilefs` \| `raw` | Modo de almacenamiento |
| `perchsize` | `<size_in_MB>` | Tamaño inicial para modos contenedor/imagen |

<a id="session-directory-structure"></a>
### **Estructura de Directorios de Sesión**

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
## 🎛️ Integración con el Gestor de Arranque

<a id="grub-configuration"></a>
### **Configuración de GRUB**

MiniOS proporciona entradas de menú GRUB preconfiguradas para diferentes modos de sesión:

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
### **Configuración de SYSLINUX**

Entradas correspondientes para SYSLINUX:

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
## 🔧 Comandos para la Gestión de Sesiones

<a id="using-minios-session-manager-gui"></a>
### **Uso del Gestor de Sesiones de MiniOS (GUI)**

```bash
<a id="launch-graphical-session-manager"></a>
# Launch graphical session manager
minios-session-manager
```

**Funciones:**
- Ver todas las sesiones disponibles con metadatos
- Crear nuevas sesiones con diferentes modos
- Activar/cambiar sesiones
- Eliminar sesiones antiguas
- Limpiar sesiones con más días de antigüedad que los especificados

<a id="using-minios-session-cli"></a>
### **Uso de minios-session (CLI)**

⚠️ **Se requieren privilegios administrativos:**

La herramienta CLI requiere privilegios de root y los comprobará automáticamente. Ejecuta los comandos con `sudo` o mediante `pkexec`:

```bash
sudo minios-session list
<a id="or"></a>
# or
pkexec minios-session activate 3
```

<a id="basic-commands"></a>
#### **Comandos Básicos:**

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
#### **Opciones Avanzadas:**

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
#### **Diferencias Clave entre Comandos:**

- `active` - Muestra la sesión que se usará en el próximo arranque
- `running` - Muestra la sesión actualmente en uso (si hay alguna)
- `resize` - Cambia el tamaño de la sesión (solo para modos dynfilefs/raw)
- `export` - Exporta la sesión a un archivo .tar.zst para respaldo
- `import` - Importa una sesión desde un archivo, con conversión de modo opcional
- `copy` - Copia una sesión con conversión de modo opcional
- `info` - Verifica compatibilidad del sistema de archivos y recomendaciones

---

<a id="session-backup-and-migration"></a>
## 📦 Respaldo y Migración de Sesiones

<a id="export-sessions"></a>
### **Exportar Sesiones**

Exporta sesiones a archivos comprimidos para respaldo o transferencia:

```bash
<a id="export-session-to-archive-1"></a>
# Export session to archive
sudo minios-session export 1 /backup/session1.tar.zst

<a id="export-with-json-output"></a>
# Export with JSON output
sudo minios-session --json export 2 /backup/session2.tar.zst
```

**Funciones:**
- Crea un archivo comprimido .tar.zst
- Conserva todos los datos y metadatos de la sesión
- Puede importarse en cualquier sistema MiniOS
- Compresión automática para mayor eficiencia de espacio

<a id="import-sessions"></a>
### **Importar Sesiones**

Importa sesiones desde archivos con conversión de modo opcional:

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

**Funciones:**
- Restaura datos de sesión desde el archivo
- Convierte automáticamente entre modos de almacenamiento si se especifica
- Omite archivos existentes para evitar pérdida de datos
- Crea automáticamente un nuevo número de sesión

<a id="copy-and-convert-sessions"></a>
### **Copiar y Convertir Sesiones**

Copia sesiones entre diferentes modos de almacenamiento:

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

**Conversiones Soportadas:**
- native ⇄ dynfilefs ⇄ raw
- Todas las combinaciones de modos soportadas
- Manejo automático del tamaño
- Conserva los datos de la sesión durante la conversión

**Casos de Uso:**
- Migrar de FAT32 a ext4 (dynfilefs → native)
- Crear sesiones portátiles (native → dynfilefs/raw)
- Optimizar para diferentes sistemas de archivos
- Crear respaldos de sesión en diferentes modos

---

<a id="session-storage-modes-in-detail"></a>
## 🏗️ Modos de Almacenamiento de Sesión en Detalle

<a id="native-mode"></a>
### **Modo Nativo**

**Ideal para:** Sistemas con sistemas de archivos POSIX (ext4, btrfs, xfs)

```bash
<a id="enable-native-mode"></a>
# Enable native mode
perchmode=native
```

**Características:**
- Acceso directo al sistema de archivos sin contenedor
- Cumplimiento total con POSIX (enlaces duros, permisos, atributos extendidos)
- Mejor rendimiento entre todos los modos
- **Requisitos:** Sistema de archivos compatible con POSIX (ext4, btrfs, xfs)
- **No compatible:** FAT32, NTFS, exFAT

<a id="dynfilefs-mode"></a>
### **Modo DynFileFS**

**Ideal para:** Sistemas de archivos no POSIX (FAT32, NTFS, exFAT)

```bash
<a id="enable-dynfilefs-mode-with-initial-size"></a>
# Enable dynfilefs mode with initial size
perchmode=dynfilefs perchsize=2000
```

**Características:**
- Contenedor expandible con sistema de archivos ext4 interno
- Se expande automáticamente según sea necesario hasta el espacio disponible
- Funciona en cualquier tipo de sistema de archivos
- Ligera sobrecarga de rendimiento comparado con nativo
- **Tamaño predeterminado:** 1000MB, se expande dinámicamente
- **Recomendado para:** sistemas de archivos FAT32, NTFS, exFAT

<a id="raw-mode"></a>
### **Modo Raw**

**Ideal para:** Requisitos de tamaño fijo en cualquier sistema de archivos

```bash
<a id="enable-raw-mode-with-fixed-size"></a>
# Enable raw mode with fixed size
perchmode=raw perchsize=2000
```

**Características:**
- Imagen de tamaño fijo con sistema de archivos ext4 interno
- Uso de disco predecible y constante
- Funciona en cualquier tipo de sistema de archivos
- El tamaño debe especificarse al crear
- **Tamaño predeterminado:** 1000MB si no se especifica
- **Casos de uso:** Sesiones portátiles, cuotas de almacenamiento, asignación de espacio predecible

---

<a id="session-metadata-and-compatibility"></a>
## 🗂️ Metadatos y Compatibilidad de Sesión

<a id="session-metadata-formats"></a>
### **Formatos de Metadatos de Sesión**

**Formato Predeterminado (session.conf):**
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

**Formato JSON (si jq está disponible):**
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

> **Nota:** MiniOS detecta automáticamente si `jq` está disponible y utiliza el formato JSON cuando es posible; de lo contrario, usa el formato conf tradicional.

<a id="compatibility-checking"></a>
### **Verificación de Compatibilidad**

MiniOS comprueba automáticamente la compatibilidad de la sesión:

- **Diferencia de versión** - Crea una nueva sesión si la versión de MiniOS es diferente
- **Diferencia de edición** - Crea una nueva sesión si la edición es diferente (standard/toolbox/ultra)
- **Diferencia de Union FS** - Crea una nueva sesión si el sistema de archivos union es diferente (aufs/overlayfs)
- **Cambio de modo** - Crea una nueva sesión si cambia el modo de almacenamiento

<a id="warning-system"></a>
### **Sistema de Advertencias**

Al seleccionar sesiones incompatibles, MiniOS muestra advertencias:
- Advertencias de incompatibilidad de versión
- Notificaciones de diferencia de edición
- Problemas de compatibilidad con el sistema de archivos union
- Opción de continuar bajo riesgo del usuario

---

<a id="advanced-session-configuration"></a>
## 🎯 Configuración Avanzada de Sesiones

<a id="custom-session-locations"></a>
### **Ubicaciones Personalizadas de Sesión**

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
### **Gestión del Tamaño de la Sesión**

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
### **Gestión automática de sesiones**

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
## 🛠️ Solución de problemas de sesiones

<a id="common-issues"></a>
### **Problemas comunes**

<a id="session-not-found"></a>
#### **Sesión no encontrada**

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
#### **Problemas de permisos**

```bash
<a id="check-directory-permissions"></a>
# Check directory permissions
ls -ld /minios/changes/

<a id="verify-filesystem-mount-options"></a>
# Verify filesystem mount options
mount | grep changes
```

<a id="storage-mode-failures"></a>
#### **Fallos en el modo de almacenamiento**

```bash
<a id="native-mode-falls-back-to-dynfilefs-automatically"></a>
# Native mode falls back to dynfilefs automatically
<a id="check-system-logs-for-details"></a>
# Check system logs for details
sudo minios-session status
sudo minios-session info  # Show filesystem compatibility
```

<a id="session-recovery"></a>
### **Recuperación de sesiones**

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
### **Limpieza de sesiones**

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
## 📊 Mejores prácticas para sesiones

<a id="choosing-storage-modes"></a>
### **Elección de modos de almacenamiento**

- **Modo nativo:** Úsalo cuando MiniOS esté en un sistema de archivos POSIX (ext4, btrfs, xfs) - mejor rendimiento
- **Modo DynFileFS:** Úsalo para sistemas de archivos FAT32, NTFS, exFAT - gestión automática del espacio
- **Modo Raw:** Úsalo cuando necesites tamaño fijo en cualquier sistema de archivos - uso de disco predecible

<a id="size-planning"></a>
### **Planificación de tamaño**

- **Sesiones pequeñas:** 1-2GB para cambios básicos de configuración
- **Desarrollo:** 4-8GB para entornos de desarrollo
- **Cargas pesadas:** 8GB+ para instalaciones extensas de software

<a id="session-management"></a>
### **Gestión de sesiones**

- Limpia regularmente las sesiones antiguas
- Usa nombres descriptivos para las sesiones en la gestión manual
- Monitorea el uso del espacio en disco
- Mantén al menos una sesión conocida y funcional para recuperación

<a id="performance-optimization"></a>
### **Optimización de rendimiento**

- Usa el modo nativo cuando sea posible para mejor rendimiento
- Almacena las sesiones en dispositivos de almacenamiento rápidos
- Considera almacenamiento SSD para sesiones de uso frecuente

---
