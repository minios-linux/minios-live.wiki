<a id="session-management-in-minios"></a>
# Управление сессиями в MiniOS 🔄

<a id="what-are-sessions"></a>
## 🤔 Что такое сессии?

Сессии MiniOS обеспечивают постоянное хранение ваших изменений, позволяя вам:

- **Сохранять изменения**, сделанные во время живой сессии
- **Возобновлять работу** с того места, где вы остановились после перезагрузки
- **Управлять несколькими** отдельными рабочими средами
- **Переключаться между** разными конфигурациями

Сессии используют технологию **Union Filesystem** (AUFS или OverlayFS) для наложения изменений поверх базовой системы только для чтения.

---

<a id="session-types-and-modes"></a>
## 📋 Типы и режимы сессий

<a id="session-actions"></a>
### **Действия с сессиями**

- **`resume`** — Продолжить с последней использованной сессии (по умолчанию)
- **`new`** — Создать новую сессию
- **`ask`** — Интерактивный выбор сессии при загрузке
- **`fresh`** — Без сохранения (временная сессия)

<a id="storage-modes"></a>
### **Режимы хранения**

- **`native`** — Прямое хранение на файловой системе (требуется POSIX ФС: ext4, btrfs, xfs)
- **`dynfilefs`** — Расширяемые контейнерные файлы (работает на любой ФС, рекомендуется для FAT32/NTFS/exFAT)
- **`raw`** — Файлы-образы фиксированного размера (работает на любой ФС)

---

<a id="boot-parameters-for-session-control"></a>
## 🚀 Параметры загрузки для управления сессиями

<a id="core-session-parameters"></a>
### **Основные параметры сессии**

| Параметр | Значения | Описание |
|-----------|--------|-------------|
| `perch` | - | Включить сохранение изменений |
| `perchdir` | `resume` \| `new` \| `ask` \| `/path` | Действие сессии или директория |
| `perchmode` | `native` \| `dynfilefs` \| `raw` | Режим хранения |
| `perchsize` | `<size_in_MB>` | Начальный размер для контейнерных/образных режимов |

<a id="session-directory-structure"></a>
### **Структура директорий сессии**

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
## 🎛️ Интеграция с загрузчиком

<a id="grub-configuration"></a>
### **Конфигурация GRUB**

MiniOS предоставляет готовые записи меню GRUB для разных режимов сессий:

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
### **Конфигурация SYSLINUX**

Соответствующие записи SYSLINUX:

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
## 🔧 Команды управления сессиями

<a id="using-minios-session-manager-gui"></a>
### **Использование MiniOS Session Manager (GUI)**

```bash
<a id="launch-graphical-session-manager"></a>
# Launch graphical session manager
minios-session-manager
```

**Возможности:**
- Просмотр всех доступных сессий с метаданными
- Создание новых сессий с разными режимами
- Активация/переключение сессий
- Удаление старых сессий
- Очистка сессий старше указанного количества дней

<a id="using-minios-session-cli"></a>
### **Использование minios-session (CLI)**

⚠️ **Требуются права администратора:**

Для работы CLI-инструмента необходимы root-права, которые будут проверены автоматически. Запускайте команды с помощью `sudo` или через `pkexec`:

```bash
sudo minios-session list
<a id="or"></a>
# or
pkexec minios-session activate 3
```

<a id="basic-commands"></a>
#### **Базовые команды:**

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
#### **Расширенные опции:**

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
#### **Ключевые различия команд:**

- `active` — Показывает сессию, которая будет использована при следующей загрузке
- `running` — Показывает текущую активную сессию (если есть)
- `resize` — Изменить размер сессии (только для dynfilefs/raw)
- `export` — Экспортировать сессию в архив .tar.zst для резервного копирования
- `import` — Импортировать сессию из архива с возможной конвертацией режима
- `copy` — Копировать сессию с возможной конвертацией режима
- `info` — Проверить совместимость файловой системы и рекомендации

---

<a id="session-backup-and-migration"></a>
## 📦 Резервное копирование и миграция сессий

<a id="export-sessions"></a>
### **Экспорт сессий**

Экспортируйте сессии в сжатые архивы для резервного копирования или переноса:

```bash
<a id="export-session-to-archive-1"></a>
# Export session to archive
sudo minios-session export 1 /backup/session1.tar.zst

<a id="export-with-json-output"></a>
# Export with JSON output
sudo minios-session --json export 2 /backup/session2.tar.zst
```

**Возможности:**
- Создает сжатый архив .tar.zst
- Сохраняет все данные и метаданные сессии
- Может быть импортирован на любой системе MiniOS
- Автоматическое сжатие для экономии места

<a id="import-sessions"></a>
### **Импорт сессий**

Импортируйте сессии из архивов с возможной конвертацией режима:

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

**Возможности:**
- Восстанавливает данные сессии из архива
- Автоматически конвертирует между режимами хранения, если указано
- Пропускает существующие файлы для предотвращения потери данных
- Автоматически создает новый номер сессии

<a id="copy-and-convert-sessions"></a>
### **Копирование и конвертация сессий**

Копируйте сессии между разными режимами хранения:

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

**Поддерживаемые конвертации:**
- native ⇄ dynfilefs ⇄ raw
- Все комбинации режимов поддерживаются
- Автоматическое управление размером
- Сохраняет данные сессии при конвертации

**Примеры использования:**
- Миграция с FAT32 на ext4 (dynfilefs → native)
- Создание переносимых сессий (native → dynfilefs/raw)
- Оптимизация под разные файловые системы
- Создание резервных копий сессий в разных режимах

---

<a id="session-storage-modes-in-detail"></a>
## 🏗️ Подробно о режимах хранения сессий

<a id="native-mode"></a>
### **Native Mode**

**Лучше всего подходит для:** Систем на POSIX-файловых системах (ext4, btrfs, xfs)

```bash
<a id="enable-native-mode"></a>
# Enable native mode
perchmode=native
```

**Характеристики:**
- Прямой доступ к файловой системе без контейнера
- Полная поддержка POSIX (жесткие ссылки, права доступа, расширенные атрибуты)
- Лучшая производительность среди всех режимов
- **Требования:** Совместимая с POSIX файловая система (ext4, btrfs, xfs)
- **Не совместим:** FAT32, NTFS, exFAT

<a id="dynfilefs-mode"></a>
### **DynFileFS Mode**

**Лучше всего подходит для:** Не-POSIX файловых систем (FAT32, NTFS, exFAT)

```bash
<a id="enable-dynfilefs-mode-with-initial-size"></a>
# Enable dynfilefs mode with initial size
perchmode=dynfilefs perchsize=2000
```

**Характеристики:**
- Расширяемый контейнер с файловой системой ext4 внутри
- Автоматически увеличивается по мере необходимости до доступного пространства
- Работает на любой файловой системе
- Незначительное снижение производительности по сравнению с native
- **Размер по умолчанию:** 1000MB, увеличивается динамически
- **Рекомендуется для:** файловых систем FAT32, NTFS, exFAT

<a id="raw-mode"></a>
### **Raw Mode**

**Лучше всего подходит для:** Фиксированного размера на любой файловой системе

```bash
<a id="enable-raw-mode-with-fixed-size"></a>
# Enable raw mode with fixed size
perchmode=raw perchsize=2000
```

**Характеристики:**
- Образ фиксированного размера с файловой системой ext4 внутри
- Предсказуемое и постоянное использование диска
- Работает на любой файловой системе
- Размер задается при создании
- **Размер по умолчанию:** 1000MB, если не указан
- **Применение:** Переносимые сессии, квоты на хранение, предсказуемое выделение места

---

<a id="session-metadata-and-compatibility"></a>
## 🗂️ Метаданные сессии и совместимость

<a id="session-metadata-formats"></a>
### **Форматы метаданных сессии**

**Формат по умолчанию (session.conf):**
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

**Формат JSON (если доступен jq):**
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

> **Примечание:** MiniOS автоматически определяет, доступен ли `jq`, и использует формат JSON, если возможно, иначе возвращается к традиционному формату conf.

<a id="compatibility-checking"></a>
### **Проверка совместимости**

MiniOS автоматически проверяет совместимость сессий:

- **Несовпадение версии** — создается новая сессия, если версия MiniOS отличается
- **Несовпадение редакции** — создается новая сессия, если редакция отличается (standard/toolbox/ultra)
- **Несовпадение Union FS** — создается новая сессия, если отличается файловая система объединения (aufs/overlayfs)
- **Смена режима** — создается новая сессия при изменении режима хранения

<a id="warning-system"></a>
### **Система предупреждений**

При выборе несовместимых сессий MiniOS отображает предупреждения:
- Предупреждения о несовместимости версий
- Уведомления о различии редакций
- Проблемы совместимости с union filesystem
- Возможность продолжить на свой страх и риск

---

<a id="advanced-session-configuration"></a>
## 🎯 Расширенная настройка сессий

<a id="custom-session-locations"></a>
### **Пользовательские расположения сессий**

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
### **Управление размером сессии**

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
### **Автоматическое управление сессиями**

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
## 🛠️ Устранение неполадок сессий

<a id="common-issues"></a>
### **Распространённые проблемы**

<a id="session-not-found"></a>
#### **Сессия не найдена**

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
#### **Проблемы с правами доступа**

```bash
<a id="check-directory-permissions"></a>
# Check directory permissions
ls -ld /minios/changes/

<a id="verify-filesystem-mount-options"></a>
# Verify filesystem mount options
mount | grep changes
```

<a id="storage-mode-failures"></a>
#### **Сбои в режиме хранения**

```bash
<a id="native-mode-falls-back-to-dynfilefs-automatically"></a>
# Native mode falls back to dynfilefs automatically
<a id="check-system-logs-for-details"></a>
# Check system logs for details
sudo minios-session status
sudo minios-session info  # Show filesystem compatibility
```

<a id="session-recovery"></a>
### **Восстановление сессии**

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
### **Очистка сессий**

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
## 📊 Лучшие практики работы с сессиями

<a id="choosing-storage-modes"></a>
### **Выбор режимов хранения**

- **Нативный режим:** используйте, если MiniOS находится на POSIX-файловой системе (ext4, btrfs, xfs) — максимальная производительность
- **DynFileFS режим:** подходит для файловых систем FAT32, NTFS, exFAT — автоматическое управление пространством
- **Raw режим:** используйте, если нужен фиксированный размер на любой файловой системе — предсказуемое использование диска

<a id="size-planning"></a>
### **Планирование размера**

- **Малые сессии:** 1–2 ГБ для базовых изменений конфигурации
- **Разработка:** 4–8 ГБ для рабочих сред разработки
- **Высокая нагрузка:** 8 ГБ и более для установки большого количества ПО

<a id="session-management"></a>
### **Управление сессиями**

- Регулярно очищайте устаревшие сессии
- Используйте описательные имена сессий при ручном управлении
- Контролируйте использование дискового пространства
- Держите хотя бы одну проверенную сессию для восстановления

<a id="performance-optimization"></a>
### **Оптимизация производительности**

- По возможности используйте нативный режим для максимальной производительности
- Размещайте хранилище сессий на быстрых устройствах
- Рассмотрите использование SSD для часто используемых сессий

---
