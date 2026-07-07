<a id="getting-started-with-minios"></a>
# Erste Schritte mit MiniOS 🌟

Willkommen bei MiniOS – hier treffen die Flexibilität und Portabilität von Linux auf Komfort und Benutzerfreundlichkeit. Wenn Sie neu bei MiniOS sind, hilft Ihnen dieser umfassende Leitfaden beim Einstieg und dabei, das Beste aus Ihrem Betriebssystem herauszuholen.

<a id="step-1-choose-the-right-minios-edition"></a>
## Schritt 1: Die richtige MiniOS Edition wählen 📦

MiniOS bietet drei Haupteditionen, die jeweils für bestimmte Anwendungsfälle optimiert sind:

- **🚀 Standard** – Das zuverlässige Arbeitstier für alltägliche Aufgaben
- **🧰 Toolbox** – Das Power-User-Werkzeugset mit erweiterten System-Tools
- **⚡ Ultra** – All-in-One-Paket mit vollständigem Funktionsumfang

Detaillierte Beschreibungen der Funktionen und enthaltenen Software jeder Edition finden Sie unter [Über MiniOS](About-MiniOS-de).

**Download-Optionen:**
- **Offizielle Webseite**: [minios.dev](https://minios.dev) – Übersicht aller Editionen und Direktdownloads
- **GitHub Releases**: [Neueste Releases](https://github.com/minios-linux/minios-live/releases) – Alle Versionen und Release Notes

Eine detaillierte Übersicht der in jeder Edition enthaltenen Pakete finden Sie in der [Paketliste](Packages-de).

<a id="step-2-create-a-bootable-usb-drive"></a>
## Schritt 2: Einen bootfähigen USB-Stick erstellen 🔌

**Empfohlene Installationsmethoden:**

<a id="windows"></a>
### 🖥️ **Windows**

- **[Rufus](Rufus-de)** ⭐ – Einfach und zuverlässig
- **[Balena Etcher](Balena-Etcher-de)** ⭐ – Plattformübergreifende GUI
- **[Ventoy](Ventoy-de)** ⭐ – Multi-Boot-Unterstützung

<a id="linux"></a>
### 🐧 **Linux**

- **[dd-Befehl](dd-de)** ⭐ – Schnelles Kommandozeilen-Tool
- **[Balena Etcher](Balena-Etcher-de)** ⭐ – Benutzerfreundliche GUI

<a id="macos"></a>
### 🍎 **macOS**

- **[Balena Etcher](Balena-Etcher-de)** ⭐ – Einfache GUI
- **[dd-Befehl](dd-de)** ⭐ – Integriertes Terminal-Tool

<a id="from-minios"></a>
### 🏠 **Von MiniOS aus**

- **[MiniOS Installer](MiniOS-Installer-de)** – Integriertes grafisches Tool

**Weitere Methoden:** [UNetbootin](UNetbootin-de), [Laufwerks-Utility](Drive-Utility-de), [Originalmethode](Original-Method-de)

<a id="drive-size-requirements"></a>
### Anforderungen an die Laufwerksgröße

- **Standard (787 MB)**: mindestens 2 GB
- **Toolbox (1,2 GB)**: mindestens 4 GB
- **Ultra (1,7 GB)**: mindestens 4 GB
- **Empfohlene Größe**: 8 GB oder mehr für komfortables Arbeiten mit Persistenz

**Wichtige Hinweise:**
- Jeder obenstehende Link enthält eine detaillierte Schritt-für-Schritt-Anleitung
- Empfohlene Methoden (⭐) sind auf Zuverlässigkeit und Benutzerfreundlichkeit getestet
- Wählen Sie die Methode, die am besten zu Ihrem Betriebssystem und Erfahrungsstand passt

<a id="step-3-boot-and-explore"></a>
## Schritt 3: Starten und Entdecken 🖥️

Nach dem Booten vom USB-Stick entdecken Sie die MiniOS-Desktopumgebung:

**Wichtige Funktionen zum Kennenlernen:**
- Anwendungsmenü (untere linke Leiste)
- Systemeinstellungen und Präferenzen
- Dateimanager (Thunar)
- Vorgebundene Anwendungen (Browser, Office-Paket, Tools)
- Desktop-Anpassungsoptionen

Die Standard-Desktopumgebung ist XFCE und bietet eine ausgewogene Kombination aus Funktionen und Performance.

<a id="step-4-system-configuration"></a>
## Schritt 4: Systemkonfiguration 🌐

**Konfigurieren Sie Sprache, Tastatur, Zeitzone und weitere Einstellungen:**

<a id="using-minios-configurator-recommended"></a>
### 🔧 **Mit dem MiniOS Konfigurator** (Empfohlen)

**Zugriff:** Anwendungsmenü → System → MiniOS konfigurieren

**Wichtige Einstellungen, die Sie vornehmen können:**
- **🌍 Sprache & Gebietsschema**: System-Sprache festlegen (z. B. `en_US.UTF-8`, `ru_RU.UTF-8`, `pt_BR.UTF-8`)
- **⏰ Zeitzone**: Ihre Zeitzone einstellen (z. B. `Europe/Berlin`, `America/New_York`, `Asia/Tokyo`)
- **⌨️ Tastatur**: Layouts und Umschaltoptionen festlegen (z. B. `us,ru` mit `Alt+Shift`-Wechsel)
- **👤 Benutzer-Einstellungen**: Benutzername, vollständigen Namen und Gruppen ändern
- **🔐 Passwörter**: Sichere Passwörter für Benutzer- und Root-Konto setzen
- **🖥️ System**: Hostname konfigurieren, Dienste aktivieren/deaktivieren
- **🔧 Erweitert**: Bootoptionen und Systemverhalten

**So funktioniert's:**
1. Öffnen Sie den MiniOS Konfigurator über das Systemmenü
2. Navigieren Sie durch die Tabs, um verschiedene Bereiche zu konfigurieren
3. Änderungen vornehmen und speichern
4. **Neustart, um Änderungen zu übernehmen** – Einstellungen werden nach dem Neustart aktiv und bleiben erhalten

**Technischer Hinweis:** Der MiniOS Konfigurator bearbeitet die Datei `/etc/live/config.conf`, die die Hauptkonfigurationsdatei von MiniOS ist und das Systemverhalten beim Boot steuert. Ausführliche Informationen zu den Konfigurationsparametern finden Sie im [Konfigurationsdatei](Configuration-File-de)-Leitfaden.

<a id="alternative-command-line-configuration"></a>
### 💻 **Alternative: Konfiguration per Kommandozeile**

**Sofort wirksame Änderungen:**
```bash
<a id="set-system-locale-for-current-session"></a>
# Set system locale for current session
sudo localectl set-locale LANG=en_US.UTF-8

<a id="set-keyboard-layout-with-switching"></a>
# Set keyboard layout with switching
sudo localectl set-x11-keymap us,ru pc105 ,dvorak grp:alt_shift_toggle

<a id="set-timezone"></a>
# Set timezone
sudo timedatectl set-timezone Europe/Berlin

<a id="change-user-password"></a>
# Change user password
passwd live
```

**Für dauerhafte Änderungen über Neustarts hinweg:** Verwenden Sie den MiniOS Konfigurator oder bearbeiten Sie `/etc/live/config.conf` direkt.

<a id="additional-configuration-options"></a>
### 📋 **Weitere Konfigurationsmöglichkeiten**

- **Direktes Bearbeiten der Datei**: `/etc/live/config.conf` manuell editieren (für fortgeschrittene Nutzer)
- **Setup beim Booten**: [Boot-Parameter](Boot-Parameters-de) nutzen, um das System vor dem Start zu konfigurieren
- **Konfigurationsdatei-Leitfaden**: Siehe [Konfigurationsdatei](Configuration-File-de) für eine ausführliche Referenz zu config.conf
- **Vorinstallation**: Vor der Installation mit dem [MiniOS Installer](MiniOS-Installer-de) konfigurieren

**Wichtig:** Änderungen an `/etc/live/config.conf` (über den MiniOS Konfigurator oder manuell) erfordern einen Neustart, um wirksam zu werden. Kommandozeilentools wie `localectl` und `timedatectl` setzen Änderungen sofort um, diese bleiben aber ohne korrekte Konfiguration nach einem Neustart nicht erhalten.

<a id="step-5-software-installation"></a>
## Schritt 5: Softwareinstallation 🔄

MiniOS bietet verschiedene Möglichkeiten, Software zu installieren:

<a id="apt-package-manager"></a>
### 📦 **APT Paketmanager**

Klassische Debian-Paketverwaltung – nutzen Sie `man apt` für eine ausführliche Befehlsreferenz.

<a id="module-system"></a>
### 🔄 **Modulsystem**

Erweiterte SquashFS-Module für persistente Software – siehe [Module erstellen](Creating-Modules-de)-Leitfaden.

**Wichtiger Unterschied:** APT-Installationen benötigen Persistenz, um Neustarts zu überstehen, während Module automatisch persistent sind.

<a id="step-6-data-persistence"></a>
## Schritt 6: Datenpersistenz 💾

**Gute Nachricht:** MiniOS richtet die Datenpersistenz während der Installation automatisch ein! Ihre Dateien, Einstellungen und Softwareinstallationen werden automatisch gespeichert.

<a id="how-it-works"></a>
### So funktioniert es

- **Automatische Einrichtung**: Alle Installationsmethoden erstellen automatisch Persistenz
- **Intelligente Erkennung**: Das System wählt den optimalen Persistenzmodus für Ihr Laufwerks-Dateisystem
- **Portabel**: Ihre Daten reisen mit dem USB-Stick mit

<a id="advanced-configuration"></a>
### Erweiterte Konfiguration

Für eine individuelle Persistenz-Einrichtung siehe den ausführlichen [Konfigurationsdatei](Configuration-File-de)-Leitfaden und die [Boot-Parameter](Boot-Parameters-de)-Referenz.

<a id="step-7-security-setup"></a>
## Schritt 7: Sicherheitseinrichtung 🔐

<a id="default-accounts"></a>
### 👤 **Standardkonten**

- **Benutzer**: `live` / `evil`
- **Root**: `root` / `toor`

<a id="important-security-steps"></a>
### 🔒 **Wichtige Sicherheitsschritte**

1. **Passwörter sofort ändern** – Standard-Zugangsdaten sind öffentlich bekannt
2. **Starke, eindeutige Passwörter** für alle Konten verwenden

<a id="password-configuration-methods"></a>
### Methoden zur Passwortkonfiguration

- **🔧 Empfohlen**: Nutzen Sie den **MiniOS Konfigurator** (Anwendungsmenü → System → MiniOS konfigurieren → Benutzer-Tab)
- **💻 Kommandozeile**: `passwd live` und `sudo passwd root`
- **📋 Erweitert**: Siehe [Security Hardening](Security-Hardening-de) für eine detaillierte Sicherheitskonfiguration

⚠️ **Verwenden Sie niemals Standard-Zugangsdaten auf vernetzten Systemen!**

<a id="step-8-customization-advanced-topics"></a>
## Schritt 8: Anpassung & Fortgeschrittene Themen 🛠️

<a id="basic-customization"></a>
### 🎨 **Grundlegende Anpassung**

- Desktop-Themes und Hintergründe über die Einstellungen
- Panel-Layout und Anwendungsvorlieben
- Tastenkombinationen und Systemeinstellungen

<a id="advanced-configuration-1"></a>
### 🚀 **Erweiterte Konfiguration**

- **Boot-Parameter**: [Vollständige Referenz](Boot-Parameters-de) zur Systemoptimierung
- **Performance**: [Optimierungsleitfaden](Performance-Optimization-de) für mehr Geschwindigkeit
- **Hardware**: [Kompatibilitätsleitfaden](Hardware-Compatibility-de) für Gerätesupport

<a id="power-user-features"></a>
### 🔧 **Power-User-Funktionen**

- **Eigene Builds**: [MiniOS erstellen](Building-MiniOS-de) aus dem Quellcode
- **Modulerstellung**: [Erweiterte Module](Creating-Modules-de) entwickeln
- **ISO-Neubau**: [Live-System neu verpacken](Rebuilding-ISO-de) als bootfähige ISO
- **Kernel-Updates**: [Kernel-Management](Kernel-Management-de)-Leitfaden

<a id="getting-help-community-resources"></a>
## Hilfe & Community-Ressourcen 💬

<a id="documentation"></a>
### 📚 **Dokumentation**

- **Offizielle Webseite**: [minios.dev](https://minios.dev) – Neueste Nachrichten und Downloads
- **Alle Anleitungen**: In dieser Dokumentationssammlung verfügbar

<a id="support-issues"></a>
### 🐛 **Support & Probleme**

- **Fehlermeldungen**: [GitHub Issues](https://github.com/minios-linux/minios-live/issues)
- **Quellcode**: [GitHub Repository](https://github.com/minios-linux/minios-live)

<a id="learning-more"></a>
### 📖 **Mehr erfahren**

- **Debian-Dokumentation**: [www.debian.org/doc](https://www.debian.org/doc/) – Da MiniOS auf Debian basiert
- **Linux-Grundlagen**: Allgemeine Linux-Tutorials gelten auch für MiniOS

<a id="welcome-to-minios"></a>
## Willkommen bei MiniOS! 🎉

Sie haben nun alles, was Sie für den Einstieg mit MiniOS benötigen. Das System vereint die Leistung von Linux mit portabler Flexibilität – ideal für Systemrettung, mobiles Arbeiten oder den täglichen Einsatz.

**Nächste Schritte:** Edition auswählen, USB-Stick erstellen und loslegen! 🚀
