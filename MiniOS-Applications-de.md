<a id="minios-applications"></a>
# MiniOS Anwendungen

MiniOS bietet grafische und Kommandozeilen-Tools für Konfiguration, Installation, Sitzungen, Module, Kernel, Software und Image-Remastering. Diese Tools sind auf der modularen Live-Architektur aufgebaut, wie in [Über MiniOS](About-MiniOS-de) beschrieben.

<a id="availability"></a>
## Verfügbarkeit

Die verfügbaren Tools hängen von den in das MiniOS Image eingebundenen Paketen ab. Überprüfen Sie ein laufendes Live-System mit `dpkg-query` oder inspizieren Sie die Imagemodule und die [Paketlisten](Package-and-Edition-Contents-de).

Eine native Installation bewahrt das gewohnte MiniOS Desktop-Erlebnis – das visuelle Erscheinungsbild, die gewählte Desktop-Umgebung und die üblichen Anwendungen – übernimmt jedoch nicht die MiniOS-spezifische Verwaltungssoftware, die für die Live-Architektur entwickelt wurde. Sitzungen, `.sb` Module, modulare Kernelverwaltung und ähnliche Workflows entfallen, sodass das installierte System stattdessen die normalen Debian-Tools für Pakete, Kernel, Konfiguration und Bootloader verwendet.

<a id="graphical-tools"></a>
## Grafische Tools

| Aufgabe | Tool | Geltungsbereich | Dokumentation |
|---|---|---|---|
| MiniOS Boot- und Sitzungseinstellungen bearbeiten | **MiniOS-Konfigurator** | Für das MiniOS Live-Konfigurationsmodell. Schreibt Einstellungen für einen späteren Live-Start und konfiguriert das laufende System nicht sofort um. | [MiniOS-Konfigurator](Preconfiguring-MiniOS-de) |
| MiniOS auf eine andere Festplatte übertragen | **MiniOS-Installationsprogramm** | Läuft aus einer MiniOS Live-Sitzung. Im Live-Modus bleibt die vollständige MiniOS Live-Umgebung erhalten; im nativen Modus wird ein konventioneller Debian-Desktop erstellt und die für den Live-Betrieb gedachte MiniOS-spezifische Software entfernt. | [MiniOS-Installationsprogramm](MiniOS-Installer-de) |
| Persistente Sitzungen erstellen, auswählen, vergrößern, speichern oder entfernen | **MiniOS-Sitzungsmanager** | Nur für MiniOS Live-Systeme. | [Sitzungsverwaltung](Sessions-and-Persistence-de) |
| MiniOS Kernel paketieren, aktivieren, inspizieren oder entfernen | **MiniOS-Kernelmanager** | Nur für MiniOS modulare Live-Systeme. | [Kernelverwaltung](Managing-Kernels-de) |
| Anwendungen installieren oder Anwendungs-Module aus Katalog-Rezepten bauen | **MiniOS-App-Store** | MiniOS Live-Systeme. Wählen Sie Modul- oder direkte Systeminstallation; die Persistenz bestimmt, ob direkte Änderungen einen Neustart überstehen. | [MiniOS-App-Store](Installing-Software-de) |
| Ein bestehendes MiniOS Image über ein geführtes Projekt remastern | **MiniOS-Abbildersteller** | Arbeitet mit MiniOS Live-Image-Inhalten aus der laufenden Live-Sitzung, einer ISO oder optischen Medien. Erstellt ein weiteres Live-ISO. | [MiniOS-Abbildersteller](Creating-Custom-MiniOS-Images-de) |
| `.sb` Module inspizieren, erstellen, aktivieren und auswählen | **MiniOS-Modulmanager** | Nur für MiniOS Live-Systeme; Modulkombination und Aktivierung zur Laufzeit hängen vom geschichteten `.sb` Root-Modell ab. | [MiniOS-Modulmanager](Managing-Modules-de) |
| Eine MiniOS ISO auf ein USB-Laufwerk schreiben | **Laufwerksprogramm** | Generisches Festplatten-Image-Tool, das mit MiniOS enthalten ist. Erstellt bootfähige Medien; führt jedoch keine verwaltete Bereitstellung wie das MiniOS-Installationsprogramm durch. | [Laufwerksprogramm](Drive-Utility-de) |
| Installierte Dokumentation offline durchsuchen | **MiniOS-Hilfe** | Liest die mitgelieferte Dokumentation ohne Netzwerkverbindung. | [MiniOS Dokumentation](Home-de) |

<a id="command-line-tools"></a>
## Kommandozeilen-Tools

Die meisten grafischen Tools verfügen über ein öffentliches Kommandozeilen-Pendant oder Backend. Diese Befehle werden entweder im selben Paket wie die grafische Anwendung oder in einem erforderlichen Begleitpaket ausgeliefert. Das gemeinsame Core-Manifest enthält `minios-tools` und `minios-image-compose`. Die anderen Befehle richten sich nach der Verfügbarkeit der jeweiligen grafischen Pakete. Ihre tatsächliche Präsenz in einem bestimmten installierten System oder Image muss jeweils direkt überprüft werden.

<a id="deployment-and-sessions"></a>
### Bereitstellung und Sitzungen

| Aufgabe | Werkzeug | Umfang | Dokumentation |
|---|---|---|---|
| Ziel-Datenträger auflisten, einen Bereitstellungsplan anzeigen oder MiniOS automatisiert installieren | **`minios-deploy`** | Wird aus einer MiniOS Live-Session ausgeführt. Die Installation erfordert Root-Rechte und eine explizite Bestätigung; im nativen Modus (sofern unterstützt) wird aus dem gewählten Abbild ein klassischer Debian-Desktop erstellt. | [Bereitstellung per Kommandozeile](MiniOS-Installer-de#command-line-deployment); `man minios-deploy` |
| Persistente Sitzungen erstellen, aktivieren, speichern, vergrößern, exportieren, importieren oder entfernen | **`minios-session`** | Erfordert Root-Rechte und ein MiniOS Live-System mit kompatiblem Persistenzspeicher. | [Befehlsreferenz für Sitzungen](Sessions-and-Persistence-de#command-reference); `man minios-session` |

<a id="kernels-and-images"></a>
### Kernel und Abbilder

| Aufgabe | Werkzeug | Umfang | Dokumentation |
|---|---|---|---|
| Kernel auflisten, paketieren, aktivieren, inspizieren oder entfernen | **`minios-kernel`** | Erfordert Root-Rechte und eine modulare MiniOS Live-Installation mit beschreibbarem MiniOS Root. | [`minios-kernel` CLI](Managing-Kernels-de#method-2-using-minios-kernel-cli); `man minios-kernel` |
| Einen bestehenden MiniOS Inhaltbaum per Skript oder Automatisierung neu erstellen | **`minios-image-compose`** | Arbeitet mit MiniOS Live-Abbild-Inhalten und erstellt ein bootfähiges ISO. | [ISO-Abbilder per Kommandozeile erstellen](Creating-Custom-MiniOS-Images-de#composing-minios-iso-images-from-the-command-line); `man minios-image-compose` |

<a id="module-workflows"></a>
### Modul-Workflows

| Aufgabe | Werkzeug | Geltungsbereich | Dokumentation |
|---|---|---|---|
| Module inspizieren und laufende oder nächste Modul-Sets verwalten | **`sb`** | Die Modul-Inspektion funktioniert auch außerhalb einer laufenden MiniOS-Sitzung. Für laufende und nächste Boot-Vorgänge wird ein MiniOS Live-Modul-Layout benötigt; Änderungen erfordern Root-Rechte. | [Module inspizieren und extrahieren](Managing-Modules-de#inspect-and-extract-modules); [laufende und nächste Boot-Module verwalten](Managing-Modules-de#manage-running-and-next-boot-modules); `man sb` |
| Ein Modul aus Repository-Paketen oder lokalen`.deb` Dateien erstellen | **`apt2sb`** | Erfordert Root-Rechte und eine unterstützte MiniOS Live-Sitzung. Pakete werden in eine isolierte Build-Umgebung installiert, nicht ins laufende System. | [Modul aus Paketen erstellen](Managing-Modules-de#create-a-module-from-packages); `man apt2sb` |
| Ein Modul durch Ausführen eines Installationsskripts erstellen | **`script2sb`** | Erfordert Root-Rechte und eine unterstützte MiniOS Live-Sitzung. Das Skript wird nicht-interaktiv in einer isolierten Build-Umgebung ausgeführt. | [Modul aus Skript erstellen](Managing-Modules-de#create-a-module-from-a-script); `man script2sb` |
| Ein Modul interaktiv in einer vorbereiteten Umgebung erstellen | **`chroot2sb`** | Erfordert Root-Rechte und eine unterstützte MiniOS Live-Sitzung. Verwenden Sie diese Option, wenn die Installation Eingaben oder manuelle Änderungen erfordert. | [Modul interaktiv erstellen](Managing-Modules-de#create-a-module-interactively); `man chroot2sb` |
| Zwischen einem Verzeichnisbaum und einem`.sb` Modul konvertieren | **`dir2sb`**, **`sb2dir`** | Die normale Konvertierung ist ohne Root-Rechte möglich und kann außerhalb einer Live-Sitzung erfolgen. Für eine exakte Extraktion und erneute Verpackung mit Original-Besitzern und speziellen Dateien sind Root-Rechte erforderlich; grafische Workflows fordern eine Administrator-Authentifizierung an. | [Erstellen](Managing-Modules-de#create-a-module-from-a-directory) oder [extrahieren](Managing-Modules-de#inspect-and-extract-modules) eines Moduls; `man dir2sb`, `man sb2dir` |
| Geeignete Änderungen aus der beschreibbaren Sitzungsschicht in ein Modul übernehmen | **`savechanges`** | Erfordert Root-Rechte und eine laufende MiniOS Live-Sitzung mit einem unterstützten beschreibbaren Backend. | [Aktuelle Sitzungsänderungen übernehmen](Managing-Modules-de#capture-current-session-changes); `man savechanges` |

<a id="storage-workflows"></a>
### Speicher-Workflows

| Aufgabe | Tool | Geltungsbereich | Dokumentation |
|---|---|---|---|
| Festplatten-Images lesen oder schreiben, ein Gerät formatieren oder ein Gerät überschreiben | **`driveutility-read`**, **`driveutility-write`**, **`driveutility-format`**, **`driveutility-wipe`** | Generische Festplattenoperationen. Schreiben, Formatieren und Löschen sind destruktiv und erfordern normalerweise Root-Rechte. | [Laufwerksprogramm](Drive-Utility-de); `man driveutility-read`, `man driveutility-write`, `man driveutility-format`, `man driveutility-wipe` |

Für Änderungen an Quellpaketlisten, Kernel, Boot-Artefakten oder der gesamten Modulkette nutzen Sie stattdessen das Quell-Buildsystem und nicht eines der Image-Remastering-Tools. Siehe [MiniOS bauen](Building-MiniOS-de).
