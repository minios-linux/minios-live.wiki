<a id="building-minios"></a>
# MiniOS erstellen

Diese Anleitung beschreibt den vollständigen Prozess zum Erstellen von MiniOS, einschließlich System-Builds, Modulentwicklung und erweiterten Konfigurationsoptionen.

<a id="overview"></a>
## Übersicht

MiniOS verwendet ein modulares Build-System, bei dem das Betriebssystem aus einzelnen Modulen im SquashFS-Format zusammengesetzt wird. Jedes Modul enthält spezifische Softwarepakete oder Komponenten und wird in einer festgelegten Reihenfolge geladen, um das vollständige System zu bilden.

<a id="getting-started"></a>
## Erste Schritte

<a id="prerequisites"></a>
### Voraussetzungen

- Neueste Version von Debian oder Ubuntu zum Erstellen
- Ausreichend freier Speicherplatz (empfohlen: 20GB+)
- Internetverbindung zum Herunterladen von Paketen
- Benötigte Pakete, aufgelistet in `linux-live/prerequisites.list`

<a id="installing-prerequisites"></a>
### Installation der Voraussetzungen

Die Datei `prerequisites.list` verwendet das condinapt-Format mit bedingten Markierungen. Installieren Sie die benötigten Pakete manuell:

```bash
sudo apt-get update
sudo apt-get install sudo binutils debootstrap squashfs-tools xz-utils lz4 zstd xorriso mtools rsync curl
sudo apt-get install grub-efi-amd64-bin grub-pc-bin
```

Alternativ können Sie condinapt verwenden, um die Voraussetzungenliste zu verarbeiten, falls dies auf Ihrem System verfügbar ist.

<a id="build-tools"></a>
## Build-Tools

MiniOS stellt zwei Hauptwerkzeuge für den Build-Prozess bereit:

<a id="minios-cmd-recommended"></a>
### minios-cmd (Empfohlen)

Ein Kommandozeilen-Tool, das die Konfiguration und den Start des Build-Prozesses vereinfacht. Es bietet eine benutzerfreundliche Oberfläche zur Einstellung verschiedener Build-Parameter:

- Ziel-Distribution (buster, bookworm, trixie, etc.)
- Architektur (amd64, i386)
- Desktop-Umgebung (core, flux, xfce, lxqt)
- Paketvariante (minimum, standard, toolbox, ultra)
- Kernel-Optionen
- Locale- und Zeitzoneneinstellungen

**Verwendung:**
```bash
<a id="build-with-default-configuration"></a>
# Build with default configuration
minios-cmd -d bookworm -a amd64 -de xfce -pv standard

<a id="build-with-custom-options"></a>
# Build with custom options
minios-cmd -d bookworm -a amd64 -de xfce -pv toolbox -c zstd -l en_US -tz "Europe/Prague"
```

Detaillierte Informationen zur Nutzung finden Sie in der [minios-cmd Dokumentation](https://github.com/minios-linux/minios-live/blob/master/docs/minios-cmd.md).

<a id="minios-live-advanced"></a>
### minios-live (Fortgeschritten)

Das zentrale Build-Skript, das den schrittweisen Build-Prozess steuert:

- Aufbau der Build-Umgebung
- Installation des Basissystems
- Integration der gewählten Desktop-Umgebung
- Erstellung des SquashFS-Dateisystems
- Konfiguration des Boot-Prozesses
- Generierung des bootfähigen ISO-Abbilds

**Verwendung:**
```bash
<a id="complete-build"></a>
# Complete build
./minios-live -

<a id="specific-stages"></a>
# Specific stages
./minios-live build-bootstrap
./minios-live build-chroot - build-live
```

Detaillierte Informationen zur Nutzung finden Sie in der [minios-live Dokumentation](https://github.com/minios-linux/minios-live/blob/master/docs/minios-live.md).

<a id="project-structure"></a>
## Projektstruktur

Das MiniOS-Build-System ist wie folgt organisiert:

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
## Build-Prozess

Der Build-Prozess folgt einer strukturierten Abfolge von Phasen:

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
### Erklärung der Build-Phasen

1. **`build-bootstrap`** – Erstellt das minimale Basissystem mit debootstrap
2. **`build-chroot`** – Installiert Pakete und konfiguriert das System in der chroot-Umgebung
3. **`build-live`** – Erstellt das Haupt-SquashFS-Image mit dem Kernsystem
4. **`build-modules`** – Baut zusätzliche SquashFS-Module für weitere Software
5. **`build-boot`** – Bereitet Bootloader- und Kernel-Dateien vor
6. **`build-config`** – Generiert Boot-Konfigurationsdateien
7. **`build-iso`** – Erstellt das finale bootfähige ISO-Abbild

<a id="build-options"></a>
### Build-Optionen

<a id="complete-system-build"></a>
#### Komplettes System-Build

```bash
<a id="full-automated-build"></a>
# Full automated build
./minios-live -
<a id="or"></a>
# or
./minios-live build-bootstrap - build-iso
```

<a id="incremental-builds"></a>
#### Inkrementelle Builds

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
## Konfigurationssystem

<a id="build-configuration-files"></a>
### Build-Konfigurationsdateien

<a id="main-configuration-linux-livebuildconf"></a>
#### Hauptkonfiguration: `linux-live/build.conf`

Dies ist die primäre Konfigurationsdatei, die Folgendes definiert:
- **Distributions-Einstellungen**: Ziel-Distribution (buster, bookworm, trixie, sid)
- **Architektur**: amd64, i386, i386-pae (nur bookworm und älter; trixie und sid unterstützen nur amd64)
- **Desktop-Umgebung**: core, flux, xfce, lxqt
- **Paketvariante**: minimum, standard, toolbox, ultra
- **Kompression**: xz, lzo, gz, lz4, zstd
- **Kernel-Einstellungen**: Typ, AUFS-Unterstützung, DKMS-Kompilierung
- **Locale-Einstellungen**: Sprache, Zeitzone, Tastaturbelegung

<a id="runtime-configuration-miniosbuildconf"></a>
#### Laufzeitkonfiguration: `minios_build.conf`

Wird während des Build-Prozesses automatisch generiert und enthält laufzeitspezifische Einstellungen für die chroot-Umgebung.

<a id="package-variants"></a>
### Paketvarianten

MiniOS unterstützt verschiedene Paketvarianten, die bestimmen, welche Software enthalten ist:

- **minimum**: Nur essentielle Pakete
- **standard**: Standard-Desktop-Anwendungen
- **toolbox**: Entwicklungswerkzeuge und erweiterte Utilities
- **ultra**: Vollständige Software-Suite mit zusätzlichen Anwendungen

Die Paketauswahl wird mithilfe von bedingten Markierungen in den `packages.list`-Dateien gesteuert:
```
<a id="install-only-in-toolbox-and-ultra-variants"></a>
# Install only in toolbox and ultra variants
firefox +pv=toolbox +pv=ultra

<a id="install-only-in-minimum-variant"></a>
# Install only in minimum variant
basic-tool +pv=minimum
```

<a id="module-system"></a>
## Modulsystem

<a id="module-structure"></a>
### Modulstruktur

Das Build-System verwendet eine nummerierte Modulstruktur, die sich in `linux-live/scripts/` befindet:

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
### Modulkomponenten

Jedes Modulverzeichnis enthält:

- **`packages.list`**: Liste der zu installierenden Pakete mit bedingten Markierungen
- **`install`**: Bash-Skript, das während des Modul-Builds ausgeführt wird
- **`rootcopy-install/`**: Dateien, die während des Builds ins System kopiert werden
- **`rootcopy-postinstall/`**: Dateien, die nach der Paketinstallation kopiert werden
- **`skip_conditions.conf`**: Bedingungen zum Überspringen des Modul-Builds
- **`patches/`**: Vor dem Build angewendete Patches (nicht verfügbar für 00-core)

<a id="example-module-template"></a>
### Beispiel-Modulvorlage

Das **`10-example/`** Modul dient als Vorlage zur Erstellung neuer Module. Es enthält:

- Eine vollständige `packages.list` mit Beispielen für bedingte Markierungen
- Ein einfaches `install`-Skript, das die korrekte Verwendung von condinapt zeigt
- Beispielverzeichnisse `rootcopy-install/` und `rootcopy-postinstall/`
- Dokumentationskommentare, die jede Komponente erklären

**Um ein neues Modul zu erstellen:** Kopieren Sie das Verzeichnis `10-example` und passen Sie es nach Ihren Bedürfnissen an:
```bash
cp -r linux-live/scripts/10-example linux-live/scripts/06-my-module
```

Diese Vorlage wird in dieser Dokumentation verwendet und bietet den besten Ausgangspunkt für eigene Module.

<a id="environment-based-module-loading"></a>
### Modul-Laden basierend auf Umgebungen

Das Modulsystem funktioniert über Umgebungskonfigurationen in `linux-live/environments/`. Jedes Umgebungsverzeichnis enthält symbolische Links zu den Modulen, die für die jeweilige Desktop-Umgebung und Paketvariante eingebunden werden sollen.

<a id="available-environments"></a>
#### Verfügbare Umgebungen

```bash
linux-live/environments/
├── core/          # Core system (no desktop)
├── flux/          # Flux desktop environment
├── lxqt/          # LXQt desktop environment
├── xfce/          # XFCE desktop environment
└── xfce-debug/    # XFCE with debug modules
```

Jedes Umgebungsverzeichnis enthält symbolische Links zu Modulverzeichnissen in `linux-live/scripts/`:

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
#### Module bauen

Um Module zu bauen, verwenden Sie den Befehl `build-modules`:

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
### Modul-Installationsskripte

Das `install`-Skript in jedem Modul:
- Lädt `/minioslib` für gemeinsame Funktionen
- Lädt `/minios_build.conf` für die Build-Konfiguration
- Setzt debconf-Auswahlen für die automatisierte Paketkonfiguration
- Führt individuelle Konfigurationen und Dateianpassungen durch
- Verwendet Konsolenfarben für die Ausgabeformatierung

Beispielstruktur:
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
## Paketverwaltung mit CondinAPT

CondinAPT ist das System von MiniOS für die bedingte Paketinstallation und steuert die Paketauswahl basierend auf Build-Parametern wie Desktop-Umgebung, Distribution und Paketvariante.

<a id="basic-usage"></a>
### Grundlegende Verwendung

Jedes Modul enthält eine `packages.list`-Datei mit bedingten Paketspezifikationen:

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
### Verwendung von CondinAPT in Modulskripten

Standardmäßige Nutzung in Modul-Installationsskripten:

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
### Vollständige Dokumentation

Umfassende CondinAPT-Dokumentation inklusive erweiterter Syntax, Filter, Prioritätswarteschlangen, Debug-Modi und Praxisbeispielen finden Sie unter: **[CondinAPT.md](CondinAPT-de)**

<a id="common-condition-filters"></a>
### Häufige Bedingungsfilter

- `+pv=variant` – Paketvariante (minimum, standard, toolbox, ultra)
- `+d=distribution` – Distribution (bookworm, trixie, jammy, noble)
- `+de=desktop` – Desktop-Umgebung (core, flux, xfce, lxqt)
- `+da=architecture` – Architektur (amd64, i386)
- `+dt=type` – Distributionstyp (debian, ubuntu)

<a id="building-your-first-iso"></a>
## Erstes ISO erstellen

<a id="quick-start"></a>
### Schnellstart

1. **Repository klonen und vorbereiten:**
```bash
git clone https://github.com/minios-linux/minios-live.git
cd minios-live
```

2. **Voraussetzungen installieren:**
```bash
sudo apt-get update
sudo apt-get install sudo binutils debootstrap squashfs-tools xz-utils lz4 zstd xorriso mtools rsync grub-efi-amd64-bin grub-pc-bin
```

3. **Build mit minios-cmd (empfohlen):**
```bash
./minios-cmd -d bookworm -a amd64 -de xfce -pv standard
```

4. **Oder Build mit minios-live:**
```bash
./minios-live -
```

<a id="customizing-your-build"></a>
### Build anpassen

1. **Konfiguration kopieren und bearbeiten:**
```bash
cp linux-live/build.conf linux-live/build-custom.conf
<a id="edit-build-customconf-with-your-preferences"></a>
# Edit build-custom.conf with your preferences
```

2. **Build mit eigener Konfiguration:**
```bash
BUILD_CONF=linux-live/build-custom.conf ./minios-live -
```

<a id="advanced-customization"></a>
## Erweiterte Anpassung

<a id="creating-custom-environments"></a>
### Eigene Umgebungen erstellen

Sie können komplett neue Desktop-Umgebungen erstellen, indem Sie ein neues Umgebungsverzeichnis anlegen und die passenden Module konfigurieren. Beispiel für die Erstellung einer GNOME-Umgebung:

1. **Umgebungsverzeichnis erstellen:**
```bash
mkdir -p linux-live/environments/gnome
```

2. **Basis-Desktop-Modul erstellen (04-gnome-desktop):**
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

3. **GNOME-Anwendungsmodul erstellen (05-gnome-apps):**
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

4. **Module mit der GNOME-Umgebung verknüpfen:**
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

5. **Build für GNOME-Umgebung konfigurieren:**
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
### Best Practices für die Umgebungsstruktur

Beim Erstellen eigener Umgebungen gilt:

- **Basismodule** (01–03): In der Regel in allen Umgebungen identisch
- **Desktop-Modul** (04): Enthält die Kernpakete und Konfiguration der Desktop-Umgebung
- **Apps-Modul** (05): Desktop-spezifische Anwendungen
- **Optionale Module** (06+): Zusätzliche Softwarepakete

**Namenskonvention für Module:**
- Verwenden Sie das Format `04-{desktop}-desktop` für das Haupt-Desktop-Modul
- Verwenden Sie `05-{desktop}-apps` oder `05-apps` für Anwendungen
- Nummerieren Sie weitere Module fortlaufend (06, 07, 08, usw.)

**Konfigurationshinweise:**
- Jede Umgebung benötigt passende Skip-Bedingungen in den Modulen
- Desktop-spezifische Pakete sollten `+de={environment}`-Bedingungen nutzen
- Testen Sie gründlich mit verschiedenen Paketvarianten (minimum, standard, toolbox, ultra)

<a id="adding-custom-modules"></a>
### Eigene Module hinzufügen

1. **Neues Modul mit der Vorlage erstellen:**
```bash
cp -r linux-live/scripts/10-example linux-live/scripts/06-custom-module
```

2. **Die packages.list bearbeiten:**
```bash
<a id="edit-linux-livescripts06-custom-modulepackageslist"></a>
# Edit linux-live/scripts/06-custom-module/packages.list
<a id="add-your-packages-with-appropriate-conditional-markers"></a>
# Add your packages with appropriate conditional markers
```

3. **Das Installationsskript anpassen:**
```bash
<a id="edit-linux-livescripts06-custom-moduleinstall"></a>
# Edit linux-live/scripts/06-custom-module/install
<a id="add-custom-configuration-and-setup-commands"></a>
# Add custom configuration and setup commands
```

4. **Das Modul mit Ihrer Umgebung verknüpfen:**
```bash
ln -s ../../scripts/06-custom-module linux-live/environments/xfce/06-custom-module
```

5. **Module bauen:**
```bash
./minios-live build-modules
```

<a id="troubleshooting"></a>
## Fehlerbehebung

<a id="common-issues"></a>
### Häufige Probleme

1. **Build startet nicht – Internetverbindung erforderlich:**
   - **Problem**: `minios-live` führt beim Start einen obligatorischen Internetverbindungs-Check durch
   - **Lösung**: Stellen Sie vor dem Start des Builds eine stabile Internetverbindung sicher
   - **Prüfung**: DNS-Auflösung testen: `nslookup deb.debian.org`
   - **Proxy**: Proxy-Einstellungen konfigurieren, falls Sie sich hinter einer Unternehmensfirewall befinden
   - **Hinweis**: Der Build kann ohne Internetzugang nicht fortgesetzt werden

2. **Build schlägt beim Bootstrap fehl:**
   - Überprüfen, ob die Ziel-Repositorys der Distribution verfügbar sind
   - Sicherstellen, dass alle Voraussetzungen installiert sind
   - Test: `wget -q --spider http://deb.debian.org`

3. **Fehler beim Modul-Build:**
   - Paketverfügbarkeit in der Ziel-Distribution prüfen
   - Syntax der Bedingungsmarker überprüfen
   - Installationsskript auf Fehler kontrollieren

4. **Fehlende Pakete:**
   - Condinapt-Bedingungen prüfen
   - Paketnamen für die Ziel-Distribution verifizieren
   - Einstellungen der Paketvarianten überprüfen

5. **Boot-Probleme:**
   - GRUB-Konfiguration prüfen
   - Kernel- und initramfs-Erstellung verifizieren
   - Bootloader-Dateien kontrollieren

<a id="debug-mode"></a>
### Debug-Modus

Aktivieren Sie die Debug-Ausgabe, indem Sie das Detaillevel in Ihrer Build-Konfiguration einstellen:

**Option 1: build.conf bearbeiten**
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

**Option 2: Eigene Konfiguration mit Debug-Einstellungen erstellen**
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

**Detailstufen:**
- `0`: Minimale Ausgabe – nur essentielle Meldungen
- `1`: Ausführliche Ausgabe – Standard-Build-Informationen (Standard)
- `2`: Sehr ausführliche Ausgabe – detailliertes Tracing mit aktiviertem Bash-Debugging

<a id="log-files"></a>
### Logdateien

Build-Logs werden gespeichert unter:
- `build/log/` – Allgemeine Build-Protokolle

<a id="getting-help"></a>
### Hilfe erhalten

- Das [offizielle Wiki](https://github.com/minios-linux/minios-live/wiki) durchsuchen
- Bestehende Issues auf GitHub prüfen
- Der Community im Forum auf [minios.dev](https://minios.dev) beitreten

<a id="related-documentation"></a>
## Verwandte Dokumentation

- **[Module erstellen](Creating-Modules-de)** – Erfahren Sie, wie Sie eigene SquashFS-Module mit zusätzlicher Software erstellen
- **[ISO neu erstellen](Rebuilding-ISO-de)** – Ihr laufendes Live-System mit `sb2iso` in eine bootfähige ISO umwandeln
- **[CondinAPT](CondinAPT-de)** – Das bedingte Paketmanagementsystem für Builds verstehen
