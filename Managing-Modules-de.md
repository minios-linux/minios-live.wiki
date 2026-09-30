<a id="managing-modules"></a>
# Module verwalten

Der MiniOS-Modulmanager ist die grafische Anwendung zum Anzeigen, Erstellen und Verwalten von MiniOS-Modulen im Format `.sb`. Es gibt zwei Arbeitsbereiche: **Module** zur Systemzusammenstellung und **Erstellen** zum Anlegen neuer Module.

Sie können ihn über das Anwendungsmenü starten oder mit:

```bash
minios-module-manager
```

Die Anwendung selbst läuft unter Ihrem Desktop-Benutzer. Administratorrechte werden nur abgefragt, wenn eine angeforderte Aktion diese benötigt.

<a id="running-now-and-next-boot"></a>
## Aktuell laufend und beim nächsten Start

Der Arbeitsbereich Module bietet zwei getrennte Ansichten:

- **Aktuell laufend** ist die geordnete Menge von Modulen, die derzeit das Live-System bilden.
- **Nächster Start** ist die geordnete Menge, die von den aktuellen MiniOS-Startregeln ausgewählt wird.

Eine Änderung in einer Ansicht ändert die andere nicht stillschweigend. Zum Beispiel betrifft **Für diese Sitzung aktivieren** nur das laufende System, während **Zum nächsten Start hinzufügen** ein Modul in den dauerhaften Modulspeicher kopiert, ohne es jetzt zu aktivieren.

Die maßgeblichen Startzeit-Regeln, einschließlich Kandidatenquellen-Tiers, exakter Basename-Ersetzung, numerischer Reihenfolge sowie Filterung durch `load=`, `noload=` und `bext=`, finden Sie unter [Initrd-Modulladen](Module-Loading-de). Dort wird auch erklärt, warum "Aktuell laufend" und "Nächster Start" voneinander abweichen können.

Laufzeit-Aktivierung und -Deaktivierung sind nur verfügbar, wenn das Root-Dateisystem aktuell AUFS verwendet. Sie stehen auf einem OverlayFS-Root nicht zur Verfügung, selbst wenn der Kernel AUFS unterstützt. Basismodule können über die Anwendung nicht deaktiviert werden.

Änderungen für den nächsten Start sind nur möglich, wenn MiniOS geeigneten dauerhaften, beschreibbaren Modulspeicher findet. Basismodule sowie Module auf schreibgeschützten oder flüchtigen Speichern können nicht entfernt werden. Startfilter wie `load`, `noload` und `bext` bestimmen weiterhin, welche Module ausgewählt werden.

<a id="inspecting-a-module"></a>
## Modul untersuchen

Wählen Sie ein Modul aus, um dessen Quelltext, komprimierte Größe und Dateisystem-Inhalte anzuzeigen. Wenn die zugehörige Datei verfügbar ist, **In Ordner extrahieren** erstellt ein neues Verzeichnis mit den Moduldateien.

Für die Inspektion sind keine Administratorrechte erforderlich. **In Ordner extrahieren** fordert eine Administrator-Authentifizierung an, um Eigentümer, Berechtigungen und spezielle Dateien beizubehalten. Beim Extrahieren werden niemals vorhandene Ziele überschrieben oder das Quellmodul verändert.

Sie können auch eine lokale `.sb`-Datei aus dem Dateimanager öffnen. Das Öffnen einer Datei dient nur zur Inspektion; sie wird weder aktiviert noch zu Next Boot hinzugefügt.

<a id="creating-a-module"></a>
## Ein Modul erstellen

Der Arbeitsbereich "Erstellen" verwendet einen **Konfigurieren**, **Überprüfen**, **Ausführen**, und **Ergebnis**-Ablauf. Ein erfolgreich erstelltes Modul bleibt als Datei am Ausgabespeicherort erhalten. Es wird nicht aktiviert und nicht automatisch zu Next Boot hinzugefügt.

Verfügbare Methoden sind:

- **Pakete** installiert Repository-Pakete und ausgewählte lokale `.deb`-Dateien einschließlich Abhängigkeiten in einer isolierten MiniOS Build-Umgebung. Für die Paketinstallation ist eine Administrator-Authentifizierung erforderlich.
- **Installationsskript** führt ein überprüftes Skript ohne interaktives Terminal aus. Ein optionaler Seed-Ordner kann Anfangsdateien bereitstellen. Das Skript läuft mit Administratorrechten, wird aber nicht im resultierenden Modul gespeichert.
- **Interaktives Chroot** öffnet eine temporäre Root-Shell im eingebetteten Terminal. Geben Sie `exit` ein, wenn Sie fertig sind, und erstellen Sie dann das Modul, öffnen Sie die Shell erneut oder verwerfen Sie die Änderungen. Das Schließen oder Verwerfen der Sitzung verändert das laufende System nicht.
- **Ordner** verpackt den Inhalt eines vorhandenen Verzeichnisses. Das Quellverzeichnis selbst wird nicht in das Modul verschachtelt. Der grafische Ablauf fordert Administratorrechte an, um geschützte Dateien zu lesen und Dateisystemattribute zu erhalten; das Quellverzeichnis bleibt unverändert. Extrahierte Ordner mit beibehaltenem Eigentum werden automatisch erkannt und behalten ihre Eigentümer. Für einen älteren extrahierten Ordner ohne Ursprungsnachweis wählen Sie **Quell-Eigentümer beibehalten** falls die Eigentümer erhalten bleiben müssen.
- **Aktuelle Sitzungsänderungen** erfasst berechtigte Dateien und Löschungen aus der aktuellen beschreibbaren Sitzungsschicht. Es verwendet die Standard-MiniOS `savechanges`-Richtlinie, die Protokolle, Caches, Bootdaten und temporäre Laufzeitpfade auslässt. Das Lesen der vollständigen beschreibbaren Schicht erfordert Administratorrechte.

Wählen Sie für jeden Ablauf einen neuen Ausgabepfad. Vorhandene Dateien werden nie überschrieben. Fortschritt und Backend-Diagnosen bleiben während eines Vorgangs sichtbar, und die Erfassung der aktuellen Sitzung kann abgebrochen werden.

Für andere Ordner ändert der Standard-Ordner-Workflow gewöhnliche Benutzer- und Gruppen-IDs (1000–60000) außerhalb von `/home` und `/opt`, in root, behält System-IDs bei und macht Standard-Top-Level-Verzeichnisse root-owned. Eigentum, das bei einer früheren nicht privilegierten Extraktion verloren ging, kann mit dieser Option nicht wiederhergestellt werden.

Aktuelle Sitzungsänderungen sind für die bequeme Standard-Erfassung gedacht, nicht zur Überprüfung aller enthaltenen Pfade. Eine laufende beschreibbare Schicht kann persönliche oder vertrauliche Daten enthalten. Für explizite `exact`, `clean` oder pfadbasierte Datenschutzrichtlinien verwenden Sie den Kommandozeilen-`savechanges`-Ablauf, wie beschrieben unter [Aktuelle Sitzungsänderungen erfassen](Managing-Modules-de#capture-current-session-changes).

<a id="drag-and-drop"></a>
## Drag & Drop

Drag & Drop dient nur zum Ausfüllen eines Eingabefelds oder zum Öffnen der Inspektion:

- Ein Modul öffnet dessen Details.
- `.deb`-Dateien werden zu Pakete hinzugefügt.
- Ein Verzeichnis wird für Ordner ausgewählt.
- Eine andere reguläre Datei wird als Installationsskript ausgewählt.

Das Ablegen eines Elements führt keinen Code aus und ändert weder Aktuell laufend noch Nächster Start.

<a id="related-documentation"></a>
## Zugehörige Dokumentation

- [Module erstellen](Managing-Modules-de#creating-modules)
- [Initrd-Modulladen](Module-Loading-de)
- [Boot-Modi](Boot-Modes-de)
- [ISO-Images über die Kommandozeile erstellen](Creating-Custom-MiniOS-Images-de#composing-minios-iso-images-from-the-command-line)
- [Boot-Parameter](Boot-Parameters-de)

<a id="creating-modules"></a>
## Module erstellen

MiniOS-Module sind schreibgeschützte SquashFS-Dateisystem-Images, die üblicherweise mit der Endung `.sb` benannt werden. Beim Systemstart ordnet MiniOS die ausgewählten Module zu einem geschichteten Root-Dateisystem an. Dateien in einer höher priorisierten Ebene können Dateien aus niedrigeren Ebenen ergänzen oder überdecken. Diese modulare Live-Pipeline ist Teil der charakteristischen MiniOS-Architektur, wie in [Über MiniOS](About-MiniOS-de) und [Boot-Modi](Boot-Modes-de) beschrieben. Nach der nativen Umwandlung wird das geschichtete `.sb`-Root durch ein herkömmliches, beschreibbares Debian-Dateisystem ersetzt. Die MiniOS-Modulverwaltungssoftware wird entfernt, da die Modul-Workflows nicht mehr gelten, während die gewählte Desktop-Umgebung und normale Anwendungen als gewöhnliche Pakete installiert bleiben.

Diese Anleitung dokumentiert die aktuellen MiniOS Tools-Kommandozeilen-Workflows. Für die grafische Anwendung siehe [MiniOS-Modulmanager](Managing-Modules-de). Für den vollständigen Image-Bauprozess und die Systemarchitektur siehe [Bau von MiniOS](Building-MiniOS-de). Die beim Bau von MiniOS verwendeten Paketlisten sind in der [CondinAPT-Dokumentation](CondinAPT-de) beschrieben.

<a id="safety-and-privilege-boundaries"></a>
### Sicherheits- und Privilegiengrenzen

Nicht jede Modul-Operation erfordert Root-Rechte:

| Aktion | Rechte |
|---|---|
| Aktuelle oder nächste Boot-Module auflisten mit `sb` | Ohne Root |
| Modul untersuchen mit `sb inspect` | Ohne Root |
| Normale Kommandozeilen-`dir2sb` und `sb2dir`-Konvertierung | Ohne Root |
| Eigentum beibehalten oder spezielle Dateien bei der Konvertierung erlauben | Root |
| Bauen mit `apt2sb`, `script2sb` oder `chroot2sb` | Root |
| Sitzung erfassen mit `savechanges` | Root |
| Aktivieren, deaktivieren, zu Next Boot hinzufügen oder aus Next Boot entfernen | Root |

Die Builder verwenden eine isolierte Union und installieren keine Pakete oder Skriptänderungen im laufenden Root. Auch die Erstellung aktiviert das Ergebnis nicht und wählt es nicht für den nächsten Boot aus.

Die grafischen Abläufe "Ordner" und "In Ordner extrahieren" fordern Administratorrechte an, um geschützte Dateien zu verarbeiten und Dateisystemattribute zu erhalten.

Aktuelle Konverter und Builder verwenden eine No-Replace-Publikation. Ein bereits vorhandenes Ziel, auch symbolische Links, wird nicht überschrieben. Wählen Sie einen neuen Ausgabepfad oder entfernen Sie das alte Ziel explizit selbst.

Verwenden Sie die `--help`-Ausgabe jedes Befehls als Referenz für die installierte Version. Die Standard-Komprimierungsoptionen des Builders sind `zstd` (Standard), `gzip`, `lzo` und `xz`; `dir2sb` unterstützt außerdem `lz4`.

<a id="module-names-and-filter-levels"></a>
### Modulnamen und Filterebenen

Namen beginnen häufig mit einer Zahl wie `06-browser.sb`, da die Schichtreihenfolge die Konfliktlösung beeinflusst. Ein Modul sollte Pfade relativ zum System-Root enthalten, wie `usr/bin/example`, und nicht ein zusätzliches Verzeichnis, das diesen Baum enthält.

Für die genauen Kandidatenquellen-Tiers, das Verhalten bei Basename-Kollisionen, die numerische Reihenfolge und die Semantik von `bext=`, `load=` und `noload=` siehe [Initrd-Modulladen](Module-Loading-de). Verwenden Sie insbesondere einen eindeutigen Basename, es sei denn, das Modul soll gezielt den gleichnamigen Slot aus einer früheren Quell-Tier ersetzen.

Die Option `--level LEVEL` auf `apt2sb`, `script2sb` und `chroot2sb` begrenzt die Basisschichten, die zum Aufbau der Build-Union verwendet werden. Mit `--level 3` werden nummerierte Schichten bis `03` verwendet und höher nummerierte Schichten herausgefiltert. Das kann ein Modul weniger abhängig von optionalen höheren Schichten machen, führt aber dazu, dass mehr Abhängigkeiten im Ergebnis enthalten sind.

<a id="create-a-module-from-packages"></a>
### Modul aus Paketen erstellen

`apt2sb` installiert Repository-Pakete oder lesbare lokale `.deb`-Dateien in ein privates Build-Union und erfasst das Ergebnis. Erfordert eine unterstützte MiniOS-Live-Sitzung und Root.

```bash
sudo apt2sb install chromium chromium-sandbox
sudo apt2sb install -y --level 3 -n 06-browser.sb chromium chromium-sandbox
sudo apt2sb install -y --no-install-recommends ./example_amd64.deb -n 06-example.sb
```

Ohne `--name` wird der Ausgabename vom ersten Paket abgeleitet. Nützliche APT-Optionen sind `--install-recommends`, `--no-install-recommends`, `--install-suggests`, `--no-install-suggests`, `--allow-downgrades` und `--target-release RELEASE`. Die Target-Release-Option gilt nur für `install`.

Um Upgrades bereits installierter Pakete zu erfassen:

```bash
sudo apt2sb upgrade -y -n upgrades.sb
```

<a id="create-a-module-from-a-script"></a>
### Ein Modul aus einem Skript erstellen

`script2sb` kopiert ein Installationsskript in ein privates Chroot, macht es ausführbar, führt es als root ohne interaktives Terminal aus, entfernt es anschließend und erfasst die resultierenden Änderungen am Dateisystem. Bei einem Fehler wird kein Modul erstellt.

```bash
sudo script2sb --script ./install-example.sh -n 06-example.sb
sudo script2sb --script ./install-example.sh --directory ./seed-root --level 3 -n 06-example.sb
```

Optional `--directory DIR` kopiert vor dem Ausführen des Skripts alle Quellinhalte, einschließlich versteckter Dateien, in das Modul-Root. Strukturieren Sie das Seed-Verzeichnis als Dateisystembaum:

```text
seed-root/
`-- usr/
    `-- share/
        `-- applications/
            `-- example.desktop
```

Überprüfen Sie das Skript, bevor Sie es ausführen. Es läuft mit Administratorrechten und kann beliebige Befehle ausführen. Verwenden Sie `chroot2sb` stattdessen, wenn bei der Installation Eingaben oder manuelle Arbeit erforderlich sind.

<a id="create-a-module-interactively"></a>
### Ein Modul interaktiv erstellen

`chroot2sb` erstellt ein privates Build-Union und öffnet darin eine Root-Shell. Installieren Sie Pakete oder bearbeiten Sie Dateien; beenden Sie die Shell, um die Änderungen zu übernehmen:

```bash
sudo chroot2sb --level 3 -n 06-custom.sb
sudo chroot2sb --directory ./seed-root -c xz -n 06-custom.sb
```

Befehle, die in der Shell eingegeben werden, werden beim Laden des Moduls nicht erneut ausgeführt; das Modul ist ein Schnappschuss des resultierenden Dateisystemzustands. Die Shell-Historie wird entfernt. Wird kein Name angegeben, wird ein Name mit aktuellem Datum und Uhrzeit generiert.

Das aufgeteilte `prepare`, `shell`, `finish` und `cancel` Lebenszyklusmodell existiert für geschützte grafische Frontends. Für die normale Terminalnutzung verwenden Sie den oben gezeigten interaktiven Einzelbefehl.

<a id="create-a-module-from-a-directory"></a>
### Modul aus Verzeichnis erstellen

`dir2sb` verpackt den Inhalt eines vorbereiteten Verzeichnisses in ein neues Modul. Beide Operanden sind erforderlich:

```bash
dir2sb my-app-root 06-my-app.sb
dir2sb --comp xz my-app-root 06-my-app-xz.sb
```

Die normale Konvertierung erfolgt ohne Root-Rechte. Die Quelle bleibt unverändert, gewöhnliche Benutzer- und Gruppen-IDs (1000–60000) werden außerhalb von `/home` und `/opt`, zu root geändert, System-IDs bleiben erhalten und Standard-Top-Level-Verzeichnisse werden root-owned. Geräte-Knoten, Sockets und FIFOs werden abgelehnt, das Ziel wird nie überschrieben. `--keep-ownership` behält alle Quell-Eigentümer und `--allow-special` erlaubt spezielle Dateien; beides erfordert Root.

`sb2dir` schreibt `.minios-module-origin.json` in das extrahierte Verzeichnis. Wenn beim Extrahieren das Eigentum erhalten blieb, `dir2sb` erkennt diesen Nachweis und behält beim erneuten Verpacken automatisch Eigentümer und spezielle Dateien bei; der Nachweis selbst wird nicht in das neue Modul übernommen. Ein Verzeichnis, das ohne Eigentumserhalt extrahiert wurde, kann nicht erneut verpackt werden, da die ursprünglichen Eigentümer nicht mehr bekannt sind. Extrahieren Sie das ursprüngliche Modul stattdessen erneut mit den privilegierten Optionen.

<a id="capture-current-session-changes"></a>
### Änderungen der aktuellen Sitzung erfassen

`savechanges` liest die maßgebliche beschreibbare Schicht einer laufenden MiniOS-Sitzung aus. Root-Rechte sind erforderlich, da diese Schicht root-exklusive Dateien enthalten kann. Der Standardpfad für Änderungen wird automatisch erkannt:

```bash
sudo savechanges session-changes.sb
sudo savechanges --comp xz session-changes-xz.sb
```

Ohne `--profile`, lässt die historische MiniOS-Richtlinie leere Verzeichnisse, Caches, Protokolle, Bootdaten, Laufzeitpfade, Pseudodateisysteme sowie ausgewählte Sitzungs- und Systemdateien aus. Das ist praktisch für die herkömmliche Modulerstellung, stellt aber kein ausdrückliches Datenschutzversprechen dar.

Die expliziten Profile sind:

- `exact` bewahrt alle darstellbaren Änderungen, einschließlich Benutzerdaten, Protokolle, Caches, Identitätsdateien, Zugangsdaten und unterstützte Löschmetadaten. Nicht unterstützte Dateisystemobjekte werden abgelehnt, statt sie stillschweigend zu verlieren.
- `clean` verwendet eine enge, softwareorientierte Pfad-Positivliste. Es schließt Home- und Root-Daten, Protokolle, Caches, Identitäten, Netzwerkkonfiguration, Zugangsdaten, beliebige Systemkonfigurationen und `/usr/local` aus. Das reduziert das Datenschutzrisiko, kann aber nicht garantieren, dass eine zugelassene Softwaredatei keine Geheimnisse enthält.
- `selected` enthält nur geprüfte relative Pfade aus einer Inventar- und Auswahldatei. Explizite Ausschlüsse haben Vorrang. Dieses Profil ist geeignet, wenn das Modul nur einen kontrollierten Teil der Sitzungsänderungen enthalten soll.

Beispiele:

```bash
sudo savechanges --profile exact exact-session.sb
sudo savechanges --profile clean --comp xz software-session.sb
sudo savechanges --inventory-json session-inventory.json
sudo savechanges --profile selected --selection selection.json selected-session.sb
```

Eine Auswahldatei hat diese strikte JSON-Struktur:

```json
{
  "product_kind": "minios-session-selection",
  "schema_version": 1,
  "include_paths": ["etc/default", "opt/my-app"],
  "exclude_paths": ["opt/my-app/private"]
}
```

Pfade sind normalisiert, nicht leer und relativ zum Änderungs-Root. Erstellen und prüfen Sie zuerst das Inventar; jede Aufnahme muss mit den Inventardaten übereinstimmen. Das Inventar enthält Metadaten wie Pfad, Typ, Kategorie, Sensitivität und Größe, liest oder speichert aber keine Dateiinhalte, Symlink-Ziele oder Geheimwerte. Ausgaben und Inventare im expliziten Profil sind Modus `0600`; Module mit Legacy-Policy sind Modus `0644`.

Die Sitzungsaufnahme kann unterstützte Dateilöschungen und Verzeichnis-Opazität für das aktive AUFS- oder OverlayFS-Backend beibehalten. Laufzeit-Mounts, verschachtelte Dateisysteme, Union-Verwaltung und die Ausgabe selbst werden ausgeschlossen. Ein vorhandenes Ziel wird nie ersetzt.

<a id="inspect-and-extract-modules"></a>
### Module inspizieren und extrahieren

Ein Modul inspizieren, ohne es einzubinden oder zu extrahieren:

```bash
sb inspect 06-example.sb
sb inspect 06-example.sb --json
```

Die Inspektion ist ohne Root-Rechte möglich und funktioniert auch außerhalb einer laufenden MiniOS-Sitzung.

Ein Modul in ein neues Verzeichnis extrahieren:

```bash
sb2dir 06-example.sb example-root
```

Die normale Extraktion ist ohne Root-Rechte möglich und verändert die Quelle nicht. Das Zielverzeichnis darf nicht existieren. Spezielle Dateien werden abgelehnt, es sei denn, `--allow-special` mit ausreichenden Rechten angefordert wird.

Für ein Verzeichnis, das originalgetreu wiederverpackt werden kann, extrahieren Sie mit Administratorrechten und behalten Eigentümer sowie spezielle Dateien bei:

```bash
sudo sb2dir --keep-ownership --allow-special 06-example.sb example-root
```

Die Extraktion zeichnet den Ursprung des Moduls in `.minios-module-origin.json` im neuen Verzeichnis auf. Eine Extraktion ohne Eigentumserhalt vermerkt, dass das Eigentum nicht erhalten wurde; ein solches Verzeichnis kann nicht an `dir2sb` zurückgegeben werden. Bewahren Sie den Ursprungsnachweis bei einer privilegierten Extraktion bis zum erneuten Verpacken auf.

Von aktuellen `sb2dir` erzeugte Verzeichnisse sind normale Verzeichnisse. `rmsbdir` , `sb rm` und `sb rmdir` sind veraltete Kompatibilitätsbefehle, die das Entfernen immer verweigern; sie führen weder ein Unmount noch ein rekursives Löschen durch. Überprüfen Sie einen extrahierten Pfad und dessen Inhalt, bevor Sie ihn mit Standard-Dateisystemwerkzeugen entfernen.

<a id="manage-running-and-next-boot-modules"></a>
### Laufende und nächste Boot-Module verwalten

Running Now und Next Boot sind unabhängige Zusammenstellungen. Siehe [Union-Erstellung und Laufzeitaktivierung](Module-Loading-de#union-construction) für die Boot-/Laufzeit-Grenze und warum die beiden Listen unterschiedlich sein können.

Listen Sie die tatsächlich die aktuelle AUFS- oder OverlayFS-Root zusammensetzenden Module von niedrigster zu höchster Priorität auf:

```bash
sb list
sb list --json
```

Listen Sie die durch die aktuellen Boot-Regeln ausgewählten Module auf:

```bash
sb next-boot
sb next-boot --json
```

Diese Abfragen sind ohne Root-Rechte möglich. Die maßgeblichen [Kandidaten-Tier- und Ersetzungsregeln](Module-Loading-de#candidate-tiers) bestimmen, welche Quelle für jeden Next Boot-Basename verwendet wird.

So machen Sie ein Benutzermodul beim nächsten Boot verfügbar:

```bash
sudo sb next-boot add 50-extra.sb
```

MiniOS verwendet geeignetes dauerhaftes beschreibbares Speichermedium, bereitet die Kopie vor und validiert sie und veröffentlicht sie atomar, ohne ein vorhandenes Modul zu ersetzen. Der Dateiname muss die aktuellen Boot-Filter erfüllen. Entfernen Sie ein ausgewähltes Benutzermodul anhand seines exakten Basenamens:

```bash
sudo sb next-boot remove 50-extra.sb
```

Das Entfernen wird für Basismodule sowie für Module auf schreibgeschützten oder flüchtigen Quellen verweigert.

Die Laufzeitaktivierung ist ein separater, nur für die Sitzung gültiger Vorgang:

```bash
sudo sb activate 50-extra.sb
sudo sb deactivate 50-extra.sb
```

Aktivierung und Deaktivierung funktionieren nur, wenn `/` aktuell eine AUFS-Union ist. Sie sind auf OverlayFS nicht verfügbar, und Kernel-AUFS-Unterstützung allein reicht nicht aus. Keiner der Befehle ändert Next Boot.

Der Kompatibilitäts-Konverter-Dispatcher benötigt beide Operanden:

```bash
sudo sb conv my-app-root 06-my-app.sb
sudo sb conv 06-my-app.sb example-root
```

Direkte `dir2sb` und `sb2dir`-Verwendung ist vorzuziehen, da die normale Konvertierung ohne Root-Rechte möglich ist.

<a id="related-documentation-1"></a>
### Verwandte Dokumentation

- [MiniOS-Modulmanager](Managing-Modules-de)
- [Initrd-Modulladen](Module-Loading-de)
- [Boot-Modi](Boot-Modes-de)
- [ISO-Images neu erstellen](Creating-Custom-MiniOS-Images-de)
- [Bau von MiniOS](Building-MiniOS-de)
- [Boot-Parameter](Boot-Parameters-de)
