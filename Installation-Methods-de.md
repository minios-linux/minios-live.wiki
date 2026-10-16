<a id="installation-methods"></a>
# Installationsmethoden

MiniOS ist ein Live-First-Betriebssystem. Die Installation von MiniOS bedeutet in der Regel, das modulare Live-System auf ein Wechseldatenträger oder eine andere Festplatte zu bringen. Das Schreiben oder Kopieren von MiniOS auf einen USB-Stick ist daher bereits eine Installationsmethode und nicht nur eine Vorbereitung für eine spätere Installation.

Es gibt zwei grundlegende Installationsfamilien:

- **Live-Installation** behält den MiniOS-Modulstapel, die Konfiguration zur Bootzeit, Sitzungs-Persistenz und MiniOS-Verwaltungs-Workflows bei. Das Schreiben von Rohabbildern, dateibasierte Installation, Ventoy und der Live-Modus des MiniOS-Installationsprogramms bieten jeweils Möglichkeiten, das MiniOS-Live-System auszuführen.
- **Native Installation** ist eine optionale Umwandlung, die durch das [MiniOS-Installationsprogramm](MiniOS-Installer-de) durchgeführt wird. Sie erstellt aus dem gewählten MiniOS-Abbild ein konventionelles Debian-Desktop-System, wobei die Desktop-Umgebung, das visuelle Erscheinungsbild und die Standardanwendungen erhalten bleiben, während die MiniOS-spezifische Software für die Live-Architektur entfernt wird.

<a id="download-and-verify-the-iso"></a>
## ISO herunterladen und verifizieren

Laden Sie eine ISO von der [offiziellen Website](https://minios.dev), der offiziellen [GitHub Releases-Seite](https://github.com/minios-linux/minios-live/releases) oder von [SourceForge](https://sourceforge.net/projects/minios-linux/) herunter. Überprüfen Sie die Datei, bevor Sie sie auf ein Gerät schreiben; siehe [Downloads verifizieren](Verifying-Downloads-de).

<a id="install-minios-to-removable-media"></a>
## MiniOS auf Wechseldatenträger installieren

Wählen Sie die Methode entsprechend dem gewünschten Layout auf dem Zielgerät:

| Ergebnis | Methode | Was Sie erhalten |
|---|---|---|
| Normales beschreibbares Dateisystem, das auch MiniOS bootet | [Rufus](Rufus-de) im ISO-Modus oder [manuelle dateibasierte Installation](Manual-File-Based-Installation-de) | MiniOS-Dateien und Bootloader auf einem normalen Dateisystem; verbleibender Speicherplatz bleibt für normale Dateien nutzbar |
| Multiboot-Gerät mit MiniOS-Persistenzunterstützung | [Ventoy](Ventoy-de) | Ventoy-Datenpartition für ISO-Dateien plus MiniOS-Unterstützung für persistente Sitzungen |
| Verwaltete modulare MiniOS-Installation | [MiniOS-Installationsprogramm](MiniOS-Installer-de) im **Live**-Modus | MiniOS-Modullayout mit optionalem persistentem Speicher, konfiguriert durch das Installationsprogramm |
| Exakte Block-für-Block-Kopie des veröffentlichten ISOs | [Rufus](Rufus-de) im DD-Modus, [Balena Etcher](Balena-Etcher-de), [Laufwerksprogramm](Drive-Utility-de) oder [`dd`](dd-de) | Das ISO-Blocklayout exakt; einfach und vorhersehbar, aber das Ziel verhält sich nicht mehr wie ein normales universelles Flash-Laufwerk |

::: danger Rohabbild-Schreiben überschreibt das Ziellayout
Rufus DD-Modus, Etcher, Laufwerksprogramm-Abbildschreiben und `dd` ersetzen das bestehende Blocklayout des Geräts. Überprüfen Sie das Zielmodell und die Kapazität und sichern Sie wichtige Daten, bevor Sie beginnen. Diese Warnung gilt nicht für Rufus ISO-Modus, Ventoy oder eine dateibasierte Installation.
:::

<a id="boot-the-live-session"></a>
## Live-Sitzung starten

1. Starten Sie den Computer neu und öffnen Sie das Firmware-Bootmenü.
2. Wählen Sie das USB-Gerät oder ein anderes bootfähiges Medium aus.
3. Starten Sie MiniOS und prüfen Sie, ob Speicher, Netzwerk und Eingabegeräte wie erwartet funktionieren.

Firmware-Einstellungen variieren je nach Computer. Ein MiniOS-Abbild kann über BIOS oder UEFI booten; das Ziel einer späteren Installation mit dem MiniOS-Installationsprogramm ist nicht auf MBR beschränkt.

Verwenden Sie [Bootmodi](Boot-Modes-de) als maßgebliche Anleitung für das Live-Boot-Verhalten. Wenn beim frühen Booten das Abbild oder seine Module nicht gefunden werden, siehe [Initrd-Systemerkennung](System-Discovery-de).

<a id="choose-an-installed-layout"></a>
## Wählen Sie ein installiertes Layout

Starten Sie aus der Live-Sitzung [MiniOS-Installationsprogramm](MiniOS-Installer-de) wenn Sie das System auf einem anderen USB-Laufwerk, einer SSD oder Festplatte installieren möchten.

- **Live-Modus** bewahrt den komprimierten Modul-Stack, das MiniOS-Boot-Layout, MiniOS-Verwaltungstools und optional die Sitzungs-Persistenz. Wählen Sie diese Option, wenn Sie MiniOS selbst auf dem Ziellaufwerk haben möchten.
- **Native Modus** entpackt das gewählte Abbild in ein herkömmliches, beschreibbares Debian-Desktop-System. Das Zielsystem behält die Desktop-Umgebung, das visuelle Erscheinungsbild und die Standardanwendungen der gewählten Edition, während die MiniOS Live-Laufzeitumgebung und die live-spezifische Verwaltungssoftware entfernt werden. Das installierte System verwendet ein klassisches Debian-initramfs, einen Bootloader, Kernel-Pakete und den üblichen Paketverwaltungs-Workflow.

::: warning Die native Installation verwendet ein anderes Systemmodell
Die prägende MiniOS-Architektur ist das modulare Live-System, das in [Über MiniOS](About-MiniOS-de). Der Native Modus erhält das gewohnte MiniOS-Desktop-Erlebnis, einschließlich des visuellen Erscheinungsbilds, der Desktop-Umgebung und der Standardanwendungen, wandelt das System jedoch in eine klassische Debian-Installation um. MiniOS-spezifische Tools für Sitzungen, Module, modulare Kernel und andere Live-Workflows werden entfernt, da diese Funktionen nicht mehr benötigt werden. Wählen Sie eine Live-Installation, wenn Sie den vollständigen Funktionsumfang von MiniOS wünschen.
:::

Live-Persistenz kann auf dem Ziel entweder durch das MiniOS-Installationsprogramm vorab erstellt oder während des frühen Bootvorgangs vorbereitet werden. Details zum Verhalten finden Sie in [Initrd-Persistenz](Persistence-Internals-de). Nach der nativen Umwandlung ist dies nicht mehr anwendbar.

Der Installer unterstützt BIOS/MBR-, UEFI/MBR- und UEFI/GPT-Layouts. Die automatische Live-Installation auf die gesamte Festplatte verwendet MBR mit BIOS- und UEFI-Boot-Unterstützung; Festplatten ab 2 TiB erfordern ausdrücklich die Auswahl von UEFI/GPT. BIOS auf GPT wird nicht unterstützt. Native und bestehende Tabellen-Workflows haben eigene Richtlinien. Siehe [Verwendung des MiniOS-Installationsprogramms](MiniOS-Installer-de) für Hinweise zu Platzierung, Dateisystem, Persistenz und Partitionsgrenzen.
