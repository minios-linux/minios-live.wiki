<a id="moving-from-minios-511-or-600604-to-605"></a>
# Wechsel von MiniOS 5.1.1 oder 6.0.0–6.0.4 auf 6.0.5

Wie du aktualisierst, hängt vom Installationsmodus ab – auch wenn du von einer internen Festplatte startest.

<a id="classic-native-installation-update-with-apt"></a>
## Klassische (Native-)Installation: Aktualisierung mit APT

**Du musst keine neue ISO-Datei herunterladen, das Image austauschen oder das System neu installieren.** Eine Native-Installation startet mit einem beschreibbaren Root-Dateisystem und verwendet das MiniOS-Image nicht mehr. Führe Folgendes aus:

```bash
sudo apt update
sudo apt upgrade
```

APT installiert verfügbare Updates für installierte Pakete aus den aktivierten Repositories. Anwendungen, die der ISO-Datei 6.0.5 hinzugefügt wurden, werden nicht automatisch installiert, nur weil sie im Image enthalten sind. Installiere gewünschte Anwendungen separat. **Wenn du Native verwendest, bist du hier fertig.**

<a id="modular-live-installation-move-to-a-new-image"></a>
## Modulare Live-Installation: auf ein neues Image umsteigen

Wenn Sie von `.sb`-Modulen starten, können Sie direkt auf **6.0.5** wechseln. Sie müssen die dazwischenliegenden Versionen nicht installieren. Am sichersten ist es, 6.0.5 auf einen zweiten USB-Stick zu schreiben, eine neue Sitzung zu starten und Ihre Dateien zu übertragen. Löschen Sie das alte Laufwerk erst, wenn Sie das neue getestet haben.

Ein unterstütztes Upgrade direkt im laufenden System ist nicht möglich, auch nicht von 6.0.4. `apt upgrade` ändert Pakete im aktuellen System. Die schreibgeschützten MiniOS-Module und die Bootdateien werden dadurch nicht ersetzt. Kopieren Sie das neue `minios/`-Verzeichnis nicht über das alte.

<a id="1-save-your-work-on-the-old-system"></a>
## 1. Arbeit im alten System sichern

Führe auf einem modularen Live-System vor dem Herunterfahren diese Befehle aus, um deine Version, Edition und aktuelle Sitzung zu notieren:

```bash
cat /etc/minios-release
sudo minios-session running
sudo minios-session list
```

1. Kopiere deine Dokumente und wichtige versteckte Dateien, etwa Browserprofile und SSH-Schlüssel, auf ein anderes Gerät. Berücksichtige auch Dateien außerhalb deines Home-Verzeichnisses oder auf separaten Partitionen. Öffne einige Dateien aus der Sicherung, um sie zu überprüfen.
2. Notiere, welche Anwendungen du installiert hast. Sichere deine eigenen Module, die zugehörigen Build-Rezepte und alle Änderungen an `minios/config.conf` oder am Bootmenü als Referenz.
3. Wenn du mit RAM arbeitest, speichere Änderungen vor dem Herunterfahren. Verwende in einer SquashFS-Sitzung **Jetzt speichern**. Session Manager kann SquashFS-Sitzungen nicht exportieren. Sichere beim Ventoy Persistence Plugin das getrennte Persistence-Image und dessen Ventoy-Konfiguration separat.

::: warning Bevor du einen 5.1.1-Container mit DynFileFS in MiniOS 6 öffnest
Fahre das alte System herunter und sichere den **gesamten getrennten Container**, einschließlich aller Teile. Beim ersten beschreibbaren Einbinden eines Containers im Format 400 oder 500 kann dieser direkt auf Format 600 konvertiert werden. Ältere Tools können ihn anschließend nicht mehr öffnen. Ist die Größe der Aufteilung eine ungerade Anzahl MiB, wird die Konvertierung abgelehnt. Verwende stattdessen das alte System, um deine Dateien herauszukopieren.
:::

Wenn du eine Sitzung migrieren möchtest, schließe den unten beschriebenen Export ab, **bevor du den alten Stick wiederverwendest**. Wenn du nur einen USB-Stick hast, erstelle auf einem anderen System eine [Sicherung des gesamten Geräts](Backing-Up-MiniOS-de). Beim Schreiben der neuen ISO-Datei kann der gesamte Stick gelöscht werden, einschließlich Sitzungen und gewöhnlicher Dateien.

<a id="2-install-and-test-605"></a>
## 2. Installieren und 6.0.5 testen

1. Laden Sie das ISO-Image und die passende `.iso.sha256`Datei aus der [MiniOS Version 6.0.5](https://github.com/minios-linux/minios-live/releases/tag/v6.0.5). [Überprüfen Sie den Download](Verifying-Downloads-de) anhand des tatsächlichen Dateinamens von 6.0.5. Prüfen Sie bei älteren 32-Bit-Rechnern die [Hardwarekompatibilität](Hardware-Compatibility-de): Debian 13 i386 erfordert SSE2.
2. Trennen Sie das alte Laufwerk und das Backup, bevor Sie auf das neue Laufwerk schreiben. Prüfen Sie Modell und Kapazität des Ziellaufwerks. Wählen Sie eine [Installationsmethode](Installation-Methods-de). Um nummerierte Sitzungen und `.sb`Module beizubehalten, wählen Sie **Live** in [MiniOS-Installationsprogramm](MiniOS-Installer-de) und verwenden Sie beschreibbaren Speicher.
3. Starten Sie für eine Live-Installation das neue Laufwerk mit **Ohne Speichern starten**. Prüfen Sie `cat /etc/minios-release` auf `VERSION="6.0.5"`. Testen Sie Anzeige, Netzwerk, Sound und den Zugriff auf Ihre Laufwerke. Änderungen, die Sie während dieses temporären Starts vornehmen, gehen verloren.
4. Starten Sie neu und wählen Sie **Neue Sitzung beginnen**. Erstellen Sie eine Testdatei in Ihrem Home-Verzeichnis, speichern Sie bei Bedarf die Sitzung und starten Sie dann erneut in derselben Sitzung. Prüfen Sie, ob die Datei noch vorhanden ist, bevor Sie Ihre Daten wiederherstellen.

<a id="3-restore-your-files-and-applications"></a>
## 3. Dateien und Anwendungen wiederherstellen

Für **5.1.1**, beginnen Sie mit persönlichen Dateien. Installieren Sie die Anwendungen auf 6.0.5 neu, schließen Sie sie und stellen Sie nur die benötigten Einstellungen wieder her. Stellen Sie beispielsweise ein Browserprofil wieder her, anstatt alle `~/.config` zu ersetzen. Für **6.0.0–6.0.4**, funktioniert dieselbe Vorgehensweise auch dann, wenn die alte Sitzung als inkompatibel gekennzeichnet ist.

Übernehmen Sie einzelne Änderungen an Boot- und Konfigurationseinstellungen erneut für die neuen Dateien. Verwenden Sie den Kernel, die initramfs und die Basismodule von 6.0.5 gemeinsam. Erstellen Sie benutzerdefinierte Module mit Paketdatensätzen für das neue System neu: Mischen Sie keine veraltete `dpkg`-Statusdatei mit Datensätzen einzelner Pakete. Testen Sie Module, die nur Daten enthalten, einzeln. Weitere Informationen finden Sie unter [Module verwalten](Managing-Modules-de).

<a id="optional-recover-a-saved-session"></a>
## Optional: gespeicherte Sitzung wiederherstellen

Wenn Sie mehr als einzelne Dateien wiederherstellen müssen, testen Sie dies zunächst mit einer **Kopie**. Bewahren Sie die neu gestartete Sitzung 6.0.5 als Rückfalloption auf. Für diese Schritte benötigen Sie Session Manager und eine unterstützte, inaktive Sitzung.

Wählen Sie auf dem alten Laufwerk **Neu starten** in Version 5.1.1 oder **Ohne Speichern starten** in Version 6.0.x. Überprüfen Sie die Sitzungsnummer noch einmal:

```bash
sudo minios-session list
```

Im folgenden Beispiel wird Sitzung 3 auf ein separates Laufwerk exportiert, das unter `/media/live/BACKUP` eingehängt ist. Ersetzen Sie die Nummer und den Einhängepunkt durch Ihre eigenen Werte.

```bash
sudo minios-session export 3 /media/live/BACKUP/session-3.tar.zst
```

Das Archiv enthält **unverschlüsselte Dateien**, auch wenn für die Sitzung LUKS verwendet wurde. Schützen Sie die Sicherung. Beim Import wird standardmäßig eine unverschlüsselte Sitzung erstellt. Wenn Sie eine Verschlüsselung benötigen, wählen Sie LUKS ausdrücklich aus, wie unter [Sitzungen und Persistenz](Sessions-and-Persistence-de) beschrieben.

Starten Sie vom neuen Laufwerk, hängen Sie die Sicherung ein und versuchen Sie einen normalen Import:

```bash
sudo minios-session import /media/live/BACKUP/session-3.tar.zst
```

Wenn sich Version, Edition oder Union-Dateisystem unterscheiden, kann der normale Import das Archiv ablehnen. Sie können stattdessen die oben beschriebene Methode zur Wiederherstellung einzelner Dateien verwenden. Um das Archiv trotz der Abweichung in einer separaten Sitzung auszuprobieren, verwenden Sie:

```bash
sudo minios-session import /media/live/BACKUP/session-3.tar.zst --auto-convert
```

`--auto-convert` wählt einen geeigneten Speichermodus aus. Die Software in der Sitzung wird **nicht** aktualisiert. Notieren Sie sich die bei Erfolg angezeigte Nummer der **neuen** Sitzung. Starten Sie neu, öffnen Sie **Gespeicherte Sitzung auswählen** und wählen Sie diese Nummer aus. Wenn eine Inkompatibilitätswarnung angezeigt wird, können Sie zur Liste zurückkehren oder die importierte Kopie zurücksetzen:

- **Zurücksetzen, Daten behalten** entfernt systemseitig installierte Anwendungen und setzt gewöhnliche Systemeinstellungen zurück. Diese Option empfiehlt sich beim Wechsel von Version 5.1.1.
- **Zurücksetzen, Einstellungen behalten** entfernt systemseitig installierte Anwendungen, behält aber die Systemeinstellungen bei. Verwenden Sie diese Option nur, wenn Sie sicher sind, dass die Einstellungen weiterhin gültig sind.

Bei beiden Optionen bleiben `/home`, `/root`, Konten, Passwörter und persönliche Einstellungen erhalten. Für das Zurücksetzen wird genügend Speicherplatz für eine zweite Kopie der beibehaltenen Daten benötigt. Wenn alte Einstellungen Probleme verursachen, starten Sie die neue Sitzung und stellen Sie Dateien gezielt wieder her.

Bevor Sie das alte Laufwerk außer Betrieb nehmen, starten Sie den Rechner noch einmal neu, während nur das neue Laufwerk angeschlossen ist. Öffnen Sie Ihre Dokumente, überprüfen Sie Ihre Anwendungen und vergewissern Sie sich, dass neue Änderungen einen Neustart überstehen.
