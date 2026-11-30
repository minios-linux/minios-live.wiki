<a id="minios-applications"></a>
# MiniOS Anwendungen

MiniOS bietet grafische und Kommandozeilen-Tools für Konfiguration, Installation, Sitzungen, Module, Kernel, Software und Image-Remastering. Diese Werkzeuge sind auf die modulare Live-Architektur ausgerichtet, wie sie in [Über MiniOS](About-MiniOS-de).

<a id="availability"></a>
## Verfügbarkeit

Die verfügbaren Tools hängen von den Paketen ab, die im MiniOS-Image enthalten sind. Prüfen Sie ein laufendes Live-System mit `dpkg-query`, oder prüfen Sie die Image-Module und [Paketmanifeste](Package-and-Edition-Contents-de).

Unter Flux bedeutet ein Menüeintrag nicht unbedingt, dass die zugehörige Anwendung bereits installiert ist. Bei Tools wie Installer und Configurator bietet der Starter an, das fehlende Paket bei der ersten Verwendung zu installieren.

Bei einer nativen Installation bleibt das vertraute MiniOS-Desktop-Erlebnis erhalten – mit seiner visuellen Identität, der ausgewählten Desktop-Umgebung und den üblichen Anwendungen –, nicht jedoch die speziell für die Live-Architektur entwickelte Verwaltungssoftware von MiniOS. Sitzungen, `.sb` Module, die modulare Kernelverwaltung und ähnliche Abläufe kommen nicht mehr zum Einsatz. Stattdessen verwendet das installierte System die üblichen Debian-Werkzeuge für Pakete, Kernel, Konfiguration und Bootloader.

<a id="graphical-tools"></a>
## Grafische Werkzeuge

| Aufgabe | Werkzeug | Anwendungsbereich | Dokumentation |
|---|---|---|---|
| MiniOS Boot- und Sitzungseinstellungen bearbeiten | **MiniOS-Konfigurator** | Für das MiniOS Live-Konfigurationsmodell. Schreibt Einstellungen für einen späteren Live-Start und nimmt keine sofortige Änderung am laufenden System vor. | [MiniOS-Konfigurator](Preconfiguring-MiniOS-de) |
| MiniOS auf ein anderes Laufwerk übertragen | **MiniOS-Installationsprogramm** | Wird aus einer MiniOS Live-Session ausgeführt. Im Live-Modus bleibt die vollständige MiniOS Live-Umgebung erhalten; im nativen Modus wird ein klassischer Debian-Desktop erstellt und die für den Live-Betrieb bestimmte MiniOS-spezifische Software entfernt. | [MiniOS-Installationsprogramm](MiniOS-Installer-de) |
| Persistente Sitzungen erstellen, auswählen, einbinden, vergrößern, speichern, zurückgewinnen, verschlüsseln oder entfernen | **MiniOS-Sitzungsmanager** | Nur für MiniOS Live-Systeme. Unterstützte RAM-basierte Sitzungen können auf das ursprüngliche Medium geschrieben werden, getrennte LUKS-Passphrasen geändert und inaktive Containersitzungen für den Dateizugriff eingebunden werden. | [Sitzungsverwaltung](Sessions-and-Persistence-de) |
| MiniOS Kernel paketieren, aktivieren, prüfen oder entfernen | **MiniOS-Kernelmanager** | Nur für MiniOS modulare Live-Systeme. Die Paketierung aus dem Repository kann auch kompatible Treiber aus dem kuratierten MiniOS DKMS-Katalog hinzufügen. | [Kernelverwaltung](Managing-Kernels-de) |
| Anwendungen installieren oder Anwendungs-Module aus Katalog-Rezepten erstellen | **MiniOS-App-Store** | Für MiniOS Live-Systeme. Modul-Builds können auf Rezept- oder expliziter Build-Basis erfolgen; Rezepte können eine Lizenzbestätigung erfordern. | [MiniOS-App-Store](Installing-Software-de) |
| Ein vorhandenes MiniOS-Abbild über ein geführtes Projekt remastern | **MiniOS-Abbildersteller** | Verwendet die laufende Sitzung, ein ISO oder optische Medien. Die Sitzungsaufnahme erfordert die laufende Sitzung als Quelle mit vollständigem Quell- und aktivem externen Modul-Set; für separat ausgewählte ISO-/optische Quellen ist sie nicht verfügbar. | [MiniOS-Abbildersteller](Creating-Custom-MiniOS-Images-de) |
| Module inspizieren, erstellen, aktivieren und auswählen`.sb` | **MiniOS-Modulmanager** | Nur für MiniOS Live-Systeme; Modulerstellung und Aktivierung zur Laufzeit hängen vom geschichteten`.sb`Root-Modell ab. | [MiniOS-Modulmanager](Managing-Modules-de) |
| Festplattenabbilder schreiben/lesen, Speicher formatieren oder ein Gerät löschen | **Laufwerksprogramm** | Allgemeines Speicher-Tool, enthalten in MiniOS. Das Schreiben von Rohabbildern führt keine verwaltete Bereitstellung wie das MiniOS-Installationsprogramm durch. | [Laufwerksprogramm](Drive-Utility-de) |
| Installierte Dokumentation offline durchsuchen | **MiniOS-Hilfe** | Nativer GTK-Viewer für ein vorkompiliertes Dokumentationspaket; benötigt zur Laufzeit weder Webseite, WebKit noch Netzwerkverbindung. | [MiniOS Dokumentation](Home-de) |
| Die lokalisierte Einführung beim ersten Start anzeigen | **MiniOS Willkommen** | Lokale, browserbasierte Willkommensseite mit Mio, Projektlinks, Hilfe, Community und Support-Hinweisen. Sie bietet Einführung und Orientierung, ist aber kein Systemkonfigurator. | [Schnellstart](Quick-Start-de) |

<a id="command-line-tools"></a>
## Kommandozeilen-Tools

Die meisten grafischen Tools verfügen über ein öffentliches Gegenstück oder Backend für die Kommandozeile. Das zentrale Manifest fordert `minios-tools` für jede Edition und `minios-image-compose`, `minios-deploy`, `minios-kernel` sowie `minios-session` für Nicht-Minimum-Varianten an, unabhängig von den grafischen Desktop-Tools. Flux verwendet die `minimum`-Variante und fordert diese vier zugehörigen Backends standardmäßig nicht an. Prüfen Sie die tatsächlich installierten Pakete; Abhängigkeiten und eigene Images können zusätzliche Tools enthalten, die nicht im Manifest aufgeführt sind.

<a id="deployment-and-sessions"></a>
### Bereitstellung und Sitzungen

| Aufgabe | Werkzeug | Geltungsbereich | Dokumentation |
|---|---|---|---|
| Zielplatten auflisten, einen Bereitstellungsplan anzeigen oder MiniOS nicht-interaktiv installieren | **`minios-deploy`** | Wird aus einer MiniOS Live-Session ausgeführt. Die Installation erfordert Root-Rechte und eine explizite Bestätigung; im nativen Modus, sofern unterstützt, wird ein klassischer Debian-Desktop aus dem gewählten Image erstellt. | [Kommandozeilen-Bereitstellung](MiniOS-Installer-de#command-line-deployment); `man minios-deploy` |
| Persistente Sitzungen erstellen, aktivieren, speichern, einbinden, vergrößern, zurückfordern, Verschlüsselungsdaten ändern, exportieren, importieren oder entfernen | **`minios-session`** | Erfordert Root-Rechte und ein MiniOS Live-System mit kompatiblem Persistenzspeicher. RAM-gestütztes Speichern, getrennte Einbindungen und backend-spezifische Operationen sind durch Fähigkeiten begrenzt. | [Sitzungsbefehle Referenz](Sessions-and-Persistence-de#command-reference); `man minios-session` |

<a id="kernels-and-images"></a>
### Kernel und Images

| Aufgabe | Werkzeug | Geltungsbereich | Dokumentation |
|---|---|---|---|
| Kernel auflisten, paketieren, aktivieren, prüfen oder entfernen | **`minios-kernel`** | Erfordert Root-Rechte und eine modulare MiniOS Live-Installation mit beschreibbarem MiniOS Root. | [`minios-kernel` CLI](Managing-Kernels-de#command-line-reference); `man minios-kernel` |
| Vorhandene MiniOS Inhaltsstruktur per Skript oder Automatisierung remastern | **`minios-image-compose`** | Arbeitet mit MiniOS Live-Image-Inhalten und erzeugt ein bootfähiges ISO. | [ISO-Images per Kommandozeile zusammensetzen](Creating-Custom-MiniOS-Images-de#composing-minios-iso-images-from-the-command-line); `man minios-image-compose` |

<a id="module-workflows"></a>
### Modul-Workflows

| Aufgabe | Werkzeug | Geltungsbereich | Dokumentation |
|---|---|---|---|
| Module inspizieren und laufende oder nächste Modulsets verwalten | **`sb`** | Die Modulanalyse funktioniert auch außerhalb einer laufenden MiniOS-Sitzung. Laufende und nächste Moduloperationen erfordern ein MiniOS Live-Modul-Layout; Änderungen benötigen Root-Rechte. | [Module inspizieren und extrahieren](Managing-Modules-de#inspect-and-extract-modules); [laufende und nächste Module verwalten](Managing-Modules-de#manage-running-and-next-boot-modules); `man sb` |
| Ein Modul aus Repository-Paketen oder lokalen `.deb` Dateien erstellen | **`apt2sb`** | Erfordert Root-Rechte und eine unterstützte MiniOS Live-Session. Pakete werden in einer isolierten Build-Umgebung installiert, nicht im laufenden Root. | [Modul aus Paketen erstellen](Managing-Modules-de#create-a-module-from-packages); `man apt2sb` |
| Ein Modul durch Ausführen eines Installationsskripts erstellen | **`script2sb`** | Erfordert Root-Rechte und eine unterstützte MiniOS Live-Session. Das Skript läuft nicht-interaktiv in einer isolierten Build-Umgebung. | [Modul aus Skript erstellen](Managing-Modules-de#create-a-module-from-a-script); `man script2sb` |
| Ein Modul interaktiv in einer vorbereiteten Umgebung erstellen | **`chroot2sb`** | Erfordert Root-Rechte und eine unterstützte MiniOS Live-Session. Verwenden Sie diese Option, wenn die Installation Rückfragen oder manuelle Änderungen erfordert. | [Modul interaktiv erstellen](Managing-Modules-de#create-a-module-interactively); `man chroot2sb` |
| Zwischen einem Verzeichnisbaum und einem `.sb` Modul konvertieren | **`dir2sb`**, **`sb2dir`** | Normale Konvertierung ist ohne Root-Rechte möglich und kann außerhalb einer Live-Session erfolgen. Für eine originalgetreue Extraktion und erneute Paketierung mit ursprünglichen Besitzern und Spezialdateien ist Root erforderlich; grafische Workflows fordern Administratorrechte an. | [Modul erstellen](Managing-Modules-de#create-a-module-from-a-directory) oder [extrahieren](Managing-Modules-de#inspect-and-extract-modules) eines Moduls; `man dir2sb`, `man sb2dir` |
| Änderungen aus der beschreibbaren Session-Schicht in ein Modul übernehmen | **`savechanges`** | Erfordert Root-Rechte und eine laufende MiniOS Live-Session mit unterstütztem beschreibbarem Backend. | [Aktuelle Sitzungsänderungen übernehmen](Managing-Modules-de#capture-current-session-changes); `man savechanges` |

<a id="storage-workflows"></a>
### Speicher-Workflows

| Aufgabe | Werkzeug | Geltungsbereich | Dokumentation |
|---|---|---|---|
| Festplatten-Images lesen oder schreiben, ein Gerät formatieren oder Speicher löschen | **`driveutility-read`**, **`driveutility-write`**, **`driveutility-format`**, **`driveutility-wipe`** | Allgemeine Festplattenoperationen. Löschen unterstützt Controller-Erase, Discard und Host-Overwrite, sofern das Gerät und die erforderlichen Tools dies unterstützen. Zerstörerische Vorgänge erfordern in der Regel Root-Rechte. | [Laufwerksprogramm](Drive-Utility-de); `man driveutility-read`, `man driveutility-write`, `man driveutility-format`, `man driveutility-wipe` |

Für Änderungen an Quellpaketlisten, Kernel, Boot-Artefakten oder der gesamten Modulkette verwenden Sie bitte stattdessen das Quell-Buildsystem und nicht eines der Image-Remastering-Tools. Siehe [Build von MiniOS](Building-MiniOS-de).
