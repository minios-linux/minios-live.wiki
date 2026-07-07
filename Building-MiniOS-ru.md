<a id="building-minios"></a>
# Сборка MiniOS

В этом руководстве описан полный процесс сборки MiniOS, включая сборку системы, разработку модулей и расширенные параметры конфигурации.

<a id="overview"></a>
## Обзор

MiniOS использует модульную систему сборки, где операционная система формируется из отдельных модулей в формате SquashFS. Каждый модуль содержит определённые программные пакеты или компоненты, которые загружаются поочерёдно для создания полной системы.

<a id="getting-started"></a>
## Начало работы

<a id="prerequisites"></a>
### Требования

- Последняя версия Debian или Ubuntu для сборки
- Достаточно места на диске (рекомендуется: 20ГБ+ свободного пространства)
- Интернет-соединение для загрузки пакетов
- Необходимые пакеты перечислены в `linux-live/prerequisites.list`

<a id="installing-prerequisites"></a>
### Установка зависимостей

Файл `prerequisites.list` использует формат condinapt с условными маркерами. Установите необходимые пакеты вручную:

```bash
sudo apt-get update
sudo apt-get install sudo binutils debootstrap squashfs-tools xz-utils lz4 zstd xorriso mtools rsync curl
sudo apt-get install grub-efi-amd64-bin grub-pc-bin
```

Либо используйте condinapt для обработки списка зависимостей, если он доступен в вашей системе.

<a id="build-tools"></a>
## Инструменты сборки

MiniOS предоставляет два основных инструмента для сборки:

<a id="minios-cmd-recommended"></a>
### minios-cmd (рекомендуется)

Утилита командной строки, упрощающая настройку и запуск сборки. Предлагает удобный интерфейс для задания различных параметров:

- Целевая дистрибуция (buster, bookworm, trixie и др.)
- Архитектура (amd64, i386)
- Окружение рабочего стола (core, flux, xfce, lxqt)
- Вариант пакетов (minimum, standard, toolbox, ultra)
- Параметры ядра
- Настройки локали и часового пояса

**Использование:**
```bash
<a id="build-with-default-configuration"></a>
# Build with default configuration
minios-cmd -d bookworm -a amd64 -de xfce -pv standard

<a id="build-with-custom-options"></a>
# Build with custom options
minios-cmd -d bookworm -a amd64 -de xfce -pv toolbox -c zstd -l en_US -tz "Europe/Prague"
```

Подробную информацию смотрите в [документации minios-cmd](https://github.com/minios-linux/minios-live/blob/master/docs/minios-cmd.md).

<a id="minios-live-advanced"></a>
### minios-live (для продвинутых пользователей)

Основной скрипт сборки, который организует пошаговый процесс:

- Подготовка среды сборки
- Установка базовой системы
- Интеграция выбранного окружения рабочего стола
- Создание файловой системы SquashFS
- Настройка процесса загрузки
- Генерация загрузочного ISO-образа

**Использование:**
```bash
<a id="complete-build"></a>
# Complete build
./minios-live -

<a id="specific-stages"></a>
# Specific stages
./minios-live build-bootstrap
./minios-live build-chroot - build-live
```

Подробную информацию смотрите в [документации minios-live](https://github.com/minios-linux/minios-live/blob/master/docs/minios-live.md).

<a id="project-structure"></a>
## Структура проекта

Система сборки MiniOS организована следующим образом:

```plaintext
minios-live/
├── linux-live/                 # Core scripts and build libraries
│   ├── bootfiles/              # Files and templates for booting (GRUB, ISOLINUX, EFI, etc.)
│   ├── environments/           # Environment descriptions and settings
│   ├── initramfs/              # Scripts for creating initramfs
│   ├── scripts/                # Module scripts and templates
│   ├── build-initramfs         # Script for separate initramfs build
│   ├── build.conf              # Main build configuration file
│   ├── condinapt               # Script/tool for working with package lists
│   ├── install-chroot          # Script for installing into the chroot environment
│   ├── minioslib               # Core Bash function library
│   └── prerequisites.list      # List of required packages for installation on the host for building
├── tools/                      # Auxiliary build scripts
├── minios-cmd                  # CLI utility for setting build parameters
└── minios-live                 # Main script for building MiniOS
```

<a id="build-process"></a>
## Процесс сборки

Процесс сборки выполняется в определённой последовательности этапов:

```mermaid
flowchart TD
    Start([Start Build]) --> Choice{Choose Tool}

    Choice -->|Easy Setup| A([minios-cmd<br/>Configure Parameters])
    Choice -->|Advanced Control| B([minios-live<br/>Direct Execution])

    A --> A1[Generate build.conf]
    A1 --> B

    B --> PreCheck{🌐 Internet Check<br/>Network Required}
    PreCheck -->|❌ No Internet| NetworkFail[❌ Build Cannot Start<br/>• Check network connection<br/>• Verify DNS resolution<br/>• Configure proxy if needed]
    PreCheck -->|✅ Connected| C1

    NetworkFail --> PreCheck

    C1[build-bootstrap<br/>📦 Create Base System<br/>• Run debootstrap<br/>• Install core packages<br/>• Setup chroot environment]

    C1 --> C2[build-chroot<br/>🔧 Configure System<br/>• Install base packages<br/>• Configure settings<br/><br/>]

    C2 --> C3[build-live<br/>🗜️ Create Core SquashFS<br/>• Compress base system<br/>• Create 00-core.sb module<br/>• Prepare live environment]

    C3 --> C4[build-modules<br/>📚 Build Environment Modules<br/>• Process linked modules<br/>• Create SquashFS files<br/>• Apply conditional packages]

    C4 --> C5[build-boot<br/>🥾 Prepare Boot System<br/>• Setup GRUB & ISOLINUX<br/>• Create initramfs<br/>• Configure boot parameters]

    C5 --> C6[build-config<br/>⚙️ Generate Boot Configs<br/>• Create menu entries<br/>• Configure live options<br/><br/>]

    C6 --> C7[build-iso<br/>💿 Create Final ISO<br/>• Combine all components<br/>• Generate bootable image<br/><br/>]

    C7 --> Success([✅ Final ISO Ready<br/>📁 build/iso/])

    %% Alternative paths
    C1 -.->|Skip to specific stage| C4
    C3 -.->|Rebuild modules only| C4
    C4 -.->|Update boot only| C5
    C6 -.->|Repack ISO only| C7

    %% Error handling
    C1 --> Error1{Bootstrap Failed?}
    Error1 -->|Yes| Fix1[Check network<br/>Verify repositories<br/>Install prerequisites<br/><br/>]
    Error1 -->|No| C2
    Fix1 --> C1

    C4 --> Error2{Module Build Failed?}
    Error2 -->|Yes| Fix2[Check package availability<br/>Verify conditions<br/>Review install scripts<br/><br/>]
    Error2 -->|No| C5
    Fix2 --> C4

    %% Styling
    classDef processBox fill:#e1f5fe,stroke:#0277bd,stroke-width:2px
    classDef choiceBox fill:#fff3e0,stroke:#f57c00,stroke-width:2px
    classDef errorBox fill:#ffebee,stroke:#d32f2f,stroke-width:2px
    classDef successBox fill:#e8f5e8,stroke:#388e3c,stroke-width:2px
    classDef criticalBox fill:#fce4ec,stroke:#c2185b,stroke-width:3px

    class C1,C2,C3,C4,C5,C6,C7 processBox
    class Choice,PreCheck,Error1,Error2 choiceBox
    class Fix1,Fix2 errorBox
    class Success successBox
    class NetworkFail criticalBox
```

<a id="build-stages-explained"></a>
### Описание этапов сборки

1. **`build-bootstrap`** — создание минимальной базовой системы с помощью debootstrap
2. **`build-chroot`** — установка пакетов и настройка системы в chroot-окружении
3. **`build-live`** — создание основного образа SquashFS с ядром системы
4. **`build-modules`** — сборка дополнительных модулей SquashFS для дополнительного ПО
5. **`build-boot`** — подготовка файлов загрузчика и ядра
6. **`build-config`** — генерация файлов конфигурации загрузки
7. **`build-iso`** — создание финального загрузочного ISO-образа

<a id="build-options"></a>
### Параметры сборки

<a id="complete-system-build"></a>
#### Полная сборка системы

```bash
<a id="full-automated-build"></a>
# Full automated build
./minios-live -
<a id="or"></a>
# or
./minios-live build-bootstrap - build-iso
```

<a id="incremental-builds"></a>
#### Инкрементальная сборка

```bash
<a id="run-only-bootstrap-stage"></a>
# Run only bootstrap stage
./minios-live build-bootstrap

<a id="run-from-chroot-to-live-stages"></a>
# Run from chroot to live stages
./minios-live build-chroot - build-live

<a id="run-from-modules-to-completion"></a>
# Run from modules to completion
./minios-live build-modules -

<a id="build-only-iso-from-existing-data"></a>
# Build only ISO from existing data
./minios-live build-iso
```

<a id="configuration-system"></a>
## Система конфигурации

<a id="build-configuration-files"></a>
### Файлы конфигурации сборки

<a id="main-configuration-linux-livebuildconf"></a>
#### Основная конфигурация: `linux-live/build.conf`

Это основной конфигурационный файл, который определяет:
- **Настройки дистрибуции**: целевая дистрибуция (buster, bookworm, trixie, sid)
- **Архитектура**: amd64, i386, i386-pae (только для bookworm и ниже; trixie и sid поддерживают только amd64)
- **Окружение рабочего стола**: core, flux, xfce, lxqt
- **Вариант пакетов**: minimum, standard, toolbox, ultra
- **Сжатие**: xz, lzo, gz, lz4, zstd
- **Параметры ядра**: тип, поддержка AUFS, компиляция DKMS
- **Настройки локали**: язык, часовой пояс, раскладка клавиатуры

<a id="runtime-configuration-miniosbuildconf"></a>
#### Конфигурация во время сборки: `minios_build.conf`

Генерируется автоматически в процессе сборки и содержит параметры, специфичные для среды chroot.

<a id="package-variants"></a>
### Варианты пакетов

MiniOS поддерживает разные варианты пакетов, определяющие, какое ПО будет включено:

- **minimum**: только необходимые пакеты
- **standard**: стандартные приложения рабочего стола
- **toolbox**: инструменты для разработки и расширенные утилиты
- **ultra**: полный набор программ с дополнительными приложениями

Выбор пакетов управляется с помощью условных маркеров в файлах `packages.list`:
```
<a id="install-only-in-toolbox-and-ultra-variants"></a>
# Install only in toolbox and ultra variants
firefox +pv=toolbox +pv=ultra

<a id="install-only-in-minimum-variant"></a>
# Install only in minimum variant
basic-tool +pv=minimum
```

<a id="module-system"></a>
## Система модулей

<a id="module-structure"></a>
### Структура модулей

Система сборки использует пронумерованную структуру модулей, расположенных в `linux-live/scripts/`:

```
00-core/          # Base system packages
01-kernel/        # Linux kernel
02-firmware/      # Hardware firmware
03-gui-base/      # Basic GUI libraries
04-xfce-desktop/  # Desktop environment
05-apps/          # Desktop applications
10-example/       # Example module template
```

<a id="module-components"></a>
### Компоненты модуля

Каждая директория модуля содержит:

- **`packages.list`**: список пакетов для установки с условными маркерами
- **`install`**: bash-скрипт, выполняемый при сборке модуля
- **`rootcopy-install/`**: файлы, копируемые в систему во время сборки
- **`rootcopy-postinstall/`**: файлы, копируемые после установки пакетов
- **`skip_conditions.conf`**: условия для пропуска сборки модуля
- **`patches/`**: патчи, применяемые до сборки (недоступно для 00-core)

<a id="example-module-template"></a>
### Пример шаблона модуля

Модуль **`10-example/`** служит шаблоном для создания новых модулей. Он содержит:

- Полный `packages.list` с примерами условных маркеров
- Базовый скрипт `install`, демонстрирующий правильное использование condinapt
- Примеры директорий `rootcopy-install/` и `rootcopy-postinstall/`
- Комментарии с документацией по каждому компоненту

**Для создания нового модуля**: скопируйте директорию `10-example` и измените её под свои задачи:
```bash
cp -r linux-live/scripts/10-example linux-live/scripts/06-my-module
```

Этот шаблон используется на протяжении всей документации и является лучшей отправной точкой для пользовательских модулей.

<a id="environment-based-module-loading"></a>
### Загрузка модулей на основе среды

Система модулей работает через конфигурации окружений в `linux-live/environments/`. Каждая директория окружения содержит символьные ссылки на модули, которые должны быть включены для данного рабочего стола и варианта пакетов.

<a id="available-environments"></a>
#### Доступные окружения

```bash
linux-live/environments/
├── core/          # Core system (no desktop)
├── flux/          # Flux desktop environment
├── lxqt/          # LXQt desktop environment
├── xfce/          # XFCE desktop environment
└── xfce-debug/    # XFCE with debug modules
```

Каждая директория окружения содержит символьные ссылки на директории модулей в `linux-live/scripts/`:

```bash
<a id="example-xfce-environment"></a>
# Example: XFCE environment
linux-live/environments/xfce/
├── 01-kernel -> ../../scripts/01-kernel
├── 02-firmware -> ../../scripts/02-firmware
├── 03-gui-base -> ../../scripts/03-gui-base
├── 04-xfce-desktop -> ../../scripts/04-xfce-desktop
├── 05-apps -> ../../scripts/05-apps
└── 06-firefox -> ../../scripts/10-firefox
```

<a id="building-modules"></a>
#### Сборка модулей

Для сборки модулей используйте команду `build-modules`:

```bash
<a id="build-all-unbuilt-modules-for-the-current-environment"></a>
# Build all unbuilt modules for the current environment
./minios-live build-modules

<a id="this-will-build-all-modules-that"></a>
# This will build all modules that:
<a id="1-are-linked-in-the-current-environment-directory"></a>
# 1. Are linked in the current environment directory
<a id="2-havent-been-built-yet"></a>
# 2. Haven't been built yet
<a id="3-meet-the-skip-conditions-if-any"></a>
# 3. Meet the skip conditions (if any)
```

<a id="module-install-scripts"></a>
### Скрипты установки модулей

Скрипт `install` в каждом модуле:
- Подключает `/minioslib` для общих функций
- Подключает `/minios_build.conf` для параметров сборки
- Настраивает debconf для автоматической конфигурации пакетов
- Выполняет пользовательскую настройку и модификацию файлов
- Использует цвета консоли для форматирования вывода

Пример структуры:
```bash
#!/bin/bash
set -e          # exit on error
set -o pipefail # exit on pipeline error
set -u          # treat unset variable as error

. /minioslib
. /minios_build.conf

SCRIPT_DIR="$(dirname "$(readlink -f "$0")")"
console_colors

<a id="debconf-pre-configurations"></a>
# Debconf pre-configurations
DEBCONF_SETTINGS=(
    "package-name package-name/option boolean true"
)

<a id="apply-debconf-settings"></a>
# Apply debconf settings
for SETTING in "${DEBCONF_SETTINGS[@]}"; do
    echo "${SETTING}" | debconf-set-selections -v
done

<a id="custom-installation-and-configuration-logic"></a>
# Custom installation and configuration logic
<a id="section"></a>
# ...
```

<a id="package-management-with-condinapt"></a>
## Управление пакетами с помощью CondinAPT

CondinAPT — это система условной установки пакетов в MiniOS, которая выбирает пакеты в зависимости от параметров сборки, таких как окружение рабочего стола, дистрибуция и вариант пакетов.

<a id="basic-usage"></a>
### Основное использование

Каждый модуль содержит файл `packages.list` с условными спецификациями пакетов:

```bash
<a id="basic-syntax-examples"></a>
# Basic syntax examples
package-name                    # Always install
package-name +pv=toolbox       # Install only for toolbox variant
package-name +de=xfce          # Install only for XFCE desktop
package-name -pv=minimum       # Install except for minimum variant
preferred-pkg || fallback-pkg  # Try first, use second if unavailable
```

<a id="using-condinapt-in-module-scripts"></a>
### Использование CondinAPT в скриптах модулей

Стандартное использование в скриптах установки модулей:

```bash
<a id="load-minios-library-and-install-packages"></a>
# Load MiniOS library and install packages
. /minioslib || exit 1
/linux-live/condinapt \
    -l "$CWD/packages.list" \
    -c /linux-live/build.conf \
    -m /linux-live/condinapt.map
```

<a id="complete-documentation"></a>
### Полная документация

Для подробной документации по CondinAPT, включая расширенный синтаксис, фильтры, очереди приоритетов, режимы отладки и реальные примеры, смотрите: **[CondinAPT.md](CondinAPT-ru)**

<a id="common-condition-filters"></a>
### Часто используемые фильтры условий

- `+pv=variant` — вариант пакетов (minimum, standard, toolbox, ultra)
- `+d=distribution` — дистрибуция (bookworm, trixie, jammy, noble)
- `+de=desktop` — окружение рабочего стола (core, flux, xfce, lxqt)
- `+da=architecture` — архитектура (amd64, i386)
- `+dt=type` — тип дистрибуции (debian, ubuntu)

<a id="building-your-first-iso"></a>
## Сборка первого ISO-образа

<a id="quick-start"></a>
### Быстрый старт

1. **Клонируйте репозиторий и подготовьте окружение:**
```bash
git clone https://github.com/minios-linux/minios-live.git
cd minios-live
```

2. **Установите зависимости:**
```bash
sudo apt-get update
sudo apt-get install sudo binutils debootstrap squashfs-tools xz-utils lz4 zstd xorriso mtools rsync grub-efi-amd64-bin grub-pc-bin
```

3. **Соберите с помощью minios-cmd (рекомендуется):**
```bash
./minios-cmd -d bookworm -a amd64 -de xfce -pv standard
```

4. **Или соберите с помощью minios-live:**
```bash
./minios-live -
```

<a id="customizing-your-build"></a>
### Кастомизация сборки

1. **Скопируйте и отредактируйте конфигурацию:**
```bash
cp linux-live/build.conf linux-live/build-custom.conf
<a id="edit-build-customconf-with-your-preferences"></a>
# Edit build-custom.conf with your preferences
```

2. **Соберите с пользовательской конфигурацией:**
```bash
BUILD_CONF=linux-live/build-custom.conf ./minios-live -
```

<a id="advanced-customization"></a>
## Расширенная настройка

<a id="creating-custom-environments"></a>
### Создание пользовательских окружений

Вы можете создавать полностью новые окружения рабочего стола, создавая новую директорию окружения и настраивая соответствующие модули. Пример создания окружения GNOME:

1. **Создайте директорию окружения:**
```bash
mkdir -p linux-live/environments/gnome
```

2. **Создайте базовый модуль рабочего стола (04-gnome-desktop):**
```bash
<a id="start-with-the-example-template-for-a-clean-base"></a>
# Start with the example template for a clean base
cp -r linux-live/scripts/10-example linux-live/scripts/04-gnome-desktop

<a id="configure-gnome-specific-packages"></a>
# Configure GNOME-specific packages
cat > linux-live/scripts/04-gnome-desktop/packages.list << EOF
<a id="base-gnome-desktop-packages"></a>
# Base GNOME desktop packages
gdm3
gnome-shell
gnome-session
gnome-settings-daemon
gnome-control-center
nautilus
gnome-terminal

<a id="standard-gnome-applications"></a>
# Standard GNOME applications
gnome-calculator +pv=standard +pv=toolbox +pv=ultra
gnome-text-editor +pv=standard +pv=toolbox +pv=ultra
eog +pv=standard +pv=toolbox +pv=ultra
evince +pv=standard +pv=toolbox +pv=ultra

<a id="additional-gnome-tools"></a>
# Additional GNOME tools
gnome-tweaks +pv=toolbox +pv=ultra
gnome-extensions-app +pv=toolbox +pv=ultra
dconf-editor +pv=toolbox +pv=ultra
EOF

<a id="create-a-custom-install-script-for-gnome-specific-configuration"></a>
# Create a custom install script for GNOME-specific configuration
cat > linux-live/scripts/04-gnome-desktop/install << 'EOF'
#!/bin/bash
set -e
set -o pipefail
set -u

. /minioslib
. /minios_build.conf

SCRIPT_DIR="$(dirname "$(readlink -f "$0")")"

<a id="install-packages-using-condinapt"></a>
# Install packages using condinapt
/condinapt -l "${SCRIPT_DIR}/packages.list" -c "${SCRIPT_DIR}/minios_build.conf" -m "${SCRIPT_DIR}/condinapt.conf"
if [ $? -ne 0 ]; then
    echo "Failed to install packages."
    exit 1
fi

<a id="set-gnome-as-default-session"></a>
# Set GNOME as default session
echo 'gnome' > /etc/skel/.dmrc
echo '[Desktop]' > /etc/skel/.dmrc
echo 'Session=gnome' >> /etc/skel/.dmrc

EOF
chmod +x linux-live/scripts/04-gnome-desktop/install
```

3. **Создайте модуль приложений GNOME (05-gnome-apps):**
```bash
cp -r linux-live/scripts/10-example linux-live/scripts/05-gnome-apps

cat > linux-live/scripts/05-gnome-apps/packages.list << EOF
<a id="gnome-applications"></a>
# GNOME Applications
gnome-software +pv=standard +pv=toolbox +pv=ultra
gnome-system-monitor +pv=standard +pv=toolbox +pv=ultra
gnome-disk-utility +pv=standard +pv=toolbox +pv=ultra
gnome-screenshot +pv=standard +pv=toolbox +pv=ultra
gnome-calendar +pv=toolbox +pv=ultra
gnome-weather +pv=toolbox +pv=ultra
gnome-maps +pv=ultra
rhythmbox +pv=toolbox +pv=ultra
totem +pv=toolbox +pv=ultra
EOF

<a id="create-a-custom-install-script-for-gnome-applications"></a>
# Create a custom install script for GNOME applications
cat > linux-live/scripts/05-gnome-apps/install << 'EOF'
#!/bin/bash
set -e
set -o pipefail
set -u

. /minioslib
. /minios_build.conf

SCRIPT_DIR="$(dirname "$(readlink -f "$0")")"

<a id="install-packages-using-condinapt-1"></a>
# Install packages using condinapt
/condinapt -l "${SCRIPT_DIR}/packages.list" -c "${SCRIPT_DIR}/minios_build.conf" -m "${SCRIPT_DIR}/condinapt.conf"
if [ $? -ne 0 ]; then
    echo "Failed to install packages."
    exit 1
fi

<a id="configure-default-applications-for-gnome"></a>
# Configure default applications for GNOME
mkdir -p /etc/skel/.config

<a id="set-default-applications"></a>
# Set default applications
cat > /etc/skel/.config/mimeapps.list << 'MIME_EOF'
[Default Applications]
text/plain=gnome-text-editor.desktop
image/jpeg=eog.desktop
image/png=eog.desktop
application/pdf=evince.desktop
video/mp4=totem.desktop
audio/mpeg=rhythmbox.desktop
MIME_EOF

EOF
chmod +x linux-live/scripts/05-gnome-apps/install
```

4. **Свяжите модули с окружением GNOME:**
```bash
<a id="link-base-system-modules-same-for-all-environments"></a>
# Link base system modules (same for all environments)
ln -s ../../scripts/01-kernel linux-live/environments/gnome/01-kernel
ln -s ../../scripts/02-firmware linux-live/environments/gnome/02-firmware
ln -s ../../scripts/03-gui-base linux-live/environments/gnome/03-gui-base

<a id="link-gnome-specific-modules"></a>
# Link GNOME-specific modules
ln -s ../../scripts/04-gnome-desktop linux-live/environments/gnome/04-gnome-desktop
ln -s ../../scripts/05-gnome-apps linux-live/environments/gnome/05-gnome-apps

<a id="link-additional-modules-as-needed"></a>
# Link additional modules as needed
ln -s ../../scripts/10-firefox linux-live/environments/gnome/06-firefox
```

5. **Настройте сборку для окружения GNOME:**
```bash
<a id="copy-and-modify-build-configuration"></a>
# Copy and modify build configuration
cp linux-live/build.conf linux-live/build-gnome.conf
sed -i 's/DESKTOP_ENVIRONMENT=".*"/DESKTOP_ENVIRONMENT="gnome"/' linux-live/build-gnome.conf
sed -i 's/PACKAGE_VARIANT=".*"/PACKAGE_VARIANT="standard"/' linux-live/build-gnome.conf

<a id="build-the-gnome-system"></a>
# Build the GNOME system
BUILD_CONF=linux-live/build-gnome.conf ./minios-live -
```

<a id="environment-structure-best-practices"></a>
### Рекомендации по структуре окружения

При создании пользовательских окружений:

- **Базовые модули** (01-03): обычно одинаковы для всех окружений
- **Модуль рабочего стола** (04): содержит основные пакеты и настройки рабочего стола
- **Модуль приложений** (05): приложения, специфичные для рабочего стола
- **Дополнительные модули** (06+): дополнительное программное обеспечение

**Конвенция именования модулей:**
- Используйте формат `04-{desktop}-desktop` для основного модуля рабочего стола
- Используйте `05-{desktop}-apps` или `05-apps` для приложений
- Дополнительные модули нумеруйте по порядку (06, 07, 08 и т.д.)

**Конфигурационные особенности:**
- Для каждого окружения необходимы соответствующие условия пропуска в модулях
- Пакеты, специфичные для окружения, должны использовать условия `+de={environment}`
- Тестируйте тщательно с разными вариантами пакетов (minimum, standard, toolbox, ultra)

<a id="adding-custom-modules"></a>
### Добавление пользовательских модулей

1. **Создайте новый модуль на основе шаблона:**
```bash
cp -r linux-live/scripts/10-example linux-live/scripts/06-custom-module
```

2. **Отредактируйте packages.list:**
```bash
<a id="edit-linux-livescripts06-custom-modulepackageslist"></a>
# Edit linux-live/scripts/06-custom-module/packages.list
<a id="add-your-packages-with-appropriate-conditional-markers"></a>
# Add your packages with appropriate conditional markers
```

3. **Настройте скрипт установки:**
```bash
<a id="edit-linux-livescripts06-custom-moduleinstall"></a>
# Edit linux-live/scripts/06-custom-module/install
<a id="add-custom-configuration-and-setup-commands"></a>
# Add custom configuration and setup commands
```

4. **Свяжите модуль с вашим окружением:**
```bash
ln -s ../../scripts/06-custom-module linux-live/environments/xfce/06-custom-module
```

5. **Соберите модули:**
```bash
./minios-live build-modules
```

<a id="troubleshooting"></a>
## Поиск и устранение неисправностей

<a id="common-issues"></a>
### Частые проблемы

1. **Сборка не запускается — требуется подключение к интернету:**
   - **Проблема**: `minios-live` при запуске обязательно проверяет наличие интернет-соединения
   - **Решение**: Убедитесь, что интернет-соединение стабильно перед запуском сборки
   - **Проверка**: Проверьте разрешение DNS: `nslookup deb.debian.org`
   - **Прокси**: Настройте параметры прокси, если находитесь за корпоративным файерволом
   - **Примечание**: Без доступа к интернету сборка невозможна

2. **Сборка прерывается на этапе bootstrap:**
   - Проверьте доступность репозиториев целевого дистрибутива
   - Убедитесь, что все необходимые зависимости установлены
   - Тест: `wget -q --spider http://deb.debian.org`

3. **Ошибки сборки модулей:**
   - Проверьте наличие пакетов в целевом дистрибутиве
   - Проверьте синтаксис условных маркеров
   - Проверьте скрипт установки на наличие ошибок

4. **Отсутствуют пакеты:**
   - Проверьте условия condinapt
   - Убедитесь в правильности названий пакетов для целевого дистрибутива
   - Проверьте настройки вариантов пакетов

5. **Проблемы с загрузкой:**
   - Проверьте конфигурацию GRUB
   - Проверьте генерацию ядра и initramfs
   - Проверьте файлы загрузчика

<a id="debug-mode"></a>
### Режим отладки

Включите вывод отладочной информации, установив уровень подробности в конфигурации сборки:

**Вариант 1: Изменить build.conf**
```bash
<a id="edit-linux-livebuildconf-and-set"></a>
# Edit linux-live/build.conf and set:
VERBOSITY_LEVEL=2   # Very verbose output with detailed tracing
<a id="or-1"></a>
# or
VERBOSITY_LEVEL=1   # Verbose output (default)
<a id="or-2"></a>
# or
VERBOSITY_LEVEL=0   # Minimal output
```

**Вариант 2: Создать собственный конфиг с отладочными настройками**
```bash
cp linux-live/build.conf linux-live/build-debug.conf
sed -i 's/VERBOSITY_LEVEL=.*/VERBOSITY_LEVEL=2/' linux-live/build-debug.conf

<a id="enable-additional-debug-options"></a>
# Enable additional debug options
sed -i 's/DEBUG_SSH_KEYS="false"/DEBUG_SSH_KEYS="true"/' linux-live/build-debug.conf
sed -i 's/DEBUG_SET_ROOT_PASSWORD="false"/DEBUG_SET_ROOT_PASSWORD="true"/' linux-live/build-debug.conf

<a id="build-with-debug-configuration"></a>
# Build with debug configuration
BUILD_CONF=linux-live/build-debug.conf ./minios-live -
```

**Уровни подробности:**
- `0`: Минимальный вывод — только основные сообщения
- `1`: Подробный вывод — стандартная информация о сборке (по умолчанию)
- `2`: Очень подробный вывод — детальная трассировка с включённой отладкой bash

<a id="log-files"></a>
### Файлы журналов

Логи сборки сохраняются в:
- `build/log/` — Общие логи сборки

<a id="getting-help"></a>
### Получение помощи

- Ознакомьтесь с [официальной вики](https://github.com/minios-linux/minios-live/wiki)
- Просмотрите существующие задачи на GitHub
- Присоединяйтесь к сообществу на форуме [minios.dev](https://minios.dev)

<a id="related-documentation"></a>
## Связанная документация

- **[Создание модулей](Creating-Modules-ru)** — Узнайте, как создавать собственные SquashFS-модули с дополнительным ПО
- **[Пересборка ISO](Rebuilding-ISO-ru)** — Перепакуйте вашу работающую live-систему в загрузочный ISO с помощью `sb2iso`
- **[CondinAPT](CondinAPT-ru)** — Поймите, как работает система условного управления пакетами, используемая при сборке
