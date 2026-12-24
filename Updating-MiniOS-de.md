<a id="updating-minios"></a>
# Aktualisierung von MiniOS

Wie Sie aktualisieren, hängt davon ab, wie MiniOS installiert wurde. Beide Typen können von einem USB-Laufwerk oder einer internen Festplatte gestartet werden.

- **Klassisch (nativ)**: Das System startet von einem gewöhnlichen, beschreibbaren Root-Dateisystem. Aktualisieren Sie Pakete mit APT.
- **Modular (Live)**: Das System startet von komprimierten `.sb` Modulen. Sie können Pakete innerhalb einer Sitzung aktualisieren oder ein neues Image installieren, um zur Version MiniOS zu wechseln.

Wenn Sie sich nicht sicher sind, führen Sie `findmnt -no FSTYPE /` aus. Unter MiniOS weist `aufs` oder `overlay` normalerweise auf ein Live-System hin. Ein Root-Dateisystem wie `ext4` oder `btrfs` weist normalerweise auf eine klassische Installation hin. Eine Live-Sitzung, die in einem Verzeichnis gespeichert ist, kann im Session Manager auch als `native` bezeichnet werden. Diese Bezeichnung beschreibt, wie Änderungen gespeichert werden, nicht den Installationstyp.

<a id="classic-native-installation-update-with-apt"></a>
## Classic-Installation (Native): mit APT aktualisieren

**Sie müssen kein neues ISO herunterladen, das Image ersetzen oder das System neu installieren.** Eine Native-Installation startet mit einem beschreibbaren Root-Dateisystem und verwendet das MiniOS nicht mehr. Führen Sie Folgendes aus:

```bash
sudo apt update
sudo apt upgrade
```

APT installiert verfügbare Updates für Ihre installierten Pakete aus den aktivierten Paketquellen. Prüfen Sie die vorgeschlagenen Änderungen, bevor Sie sie bestätigen. Wenn ein neueres MiniOS Anwendungen enthält, die bei Ihnen nicht installiert sind, installieren Sie die gewünschten Anwendungen separat. **Für routinemäßige Updates einer Native-Installation können Sie es dabei belassen.**

<a id="live-update-packages-in-one-session"></a>
## Live: Pakete in einer Sitzung aktualisieren

In einer Live-Sitzung können Sie dieselben APT-Befehle ausführen. Aktualisierte Dateien haben Vorrang vor den Dateien in den schreibgeschützten Modulen und belegen Speicherplatz in der beschreibbaren Ebene. Speichern Sie die Sitzung, damit die Änderungen nach einem Neustart erhalten bleiben. In einer neuen Sitzung werden weiterhin die Pakete aus den ursprünglichen Modulen verwendet.

<a id="live-move-to-a-new-minios-release"></a>
## Live: auf eine neue Version von MiniOS umsteigen

MiniOS unterstützt kein direktes Upgrade einer modularen Installation. Wenn Sie die APT-Quellen ändern und `dist-upgrade` ausführen, werden die Module und Bootdateien nicht ersetzt. Kopieren Sie kein neues `minios/`-Verzeichnis über das alte. Am sichersten wechseln Sie zu einer neuen Version, indem Sie diese auf einem zweiten Laufwerk installieren und Ihre Dateien übertragen. Löschen Sie keine Daten auf dem alten Laufwerk, bevor Sie das neue getestet haben.

<a id="1-save-your-work-on-the-old-system"></a>
### 1. Arbeit auf dem alten System sichern

Führen Sie auf einem modularen Live-System vor dem Herunterfahren diese Befehle aus, um Release, Edition und aktuelle Sitzung zu dokumentieren:

```bash
cat /etc/minios-release
sudo minios-session running
sudo minios-session list
```

1. Kopieren Sie Ihre Dokumente und alle wichtigen versteckten Dateien, etwa Browserprofile und SSH-Schlüssel, auf ein anderes Gerät. Berücksichtigen Sie auch Dateien außerhalb Ihres Home-Verzeichnisses oder auf separaten Partitionen. Öffnen Sie einige Dateien aus der Sicherung, um sie zu überprüfen.
2. Notieren Sie, welche Anwendungen Sie installiert haben. Sichern Sie Ihre benutzerdefinierten Module, deren Build-Rezepte und alle Änderungen an `minios/config.conf` oder am Bootmenü als Referenz.
3. Wenn Sie mit RAM arbeiten, speichern Sie Ihre Änderungen vor dem Herunterfahren. Verwenden Sie in einer SquashFS-Sitzung **Jetzt speichern**. Der Session Manager kann SquashFS-Sitzungen nicht exportieren. Sichern Sie beim Ventoy Persistence Plugin das abgetrennte Persistence-Image und seine Ventoy-Konfiguration separat.

::: warning Bevor Sie einen älteren DynFileFS-Container öffnen
Fahren Sie das alte System herunter und sichern Sie den **gesamten abgetrennten Container**, einschließlich aller Bestandteile. Beim ersten schreibbaren Einhängen eines Containers im Format 400 oder 500 kann dieser direkt in das Format 600 konvertiert werden. Ältere Tools können ihn anschließend nicht mehr öffnen. Bei einer ungeraden Aufteilungsgröße in MiB wird die Konvertierung verweigert. Kopieren Sie Ihre Dateien stattdessen mit dem alten System heraus.
:::

Wenn Sie eine Sitzung migrieren möchten, führen Sie den unten beschriebenen Export aus, **bevor Sie das alte Laufwerk wiederverwenden**. Wenn Sie nur ein USB-Laufwerk haben, erstellen Sie eine [vollständige Sicherung des Geräts](Backing-Up-MiniOS-de) von einem anderen System aus. Beim Schreiben der neuen ISO kann das gesamte Laufwerk gelöscht werden, einschließlich Sitzungen und gewöhnlicher Dateien.

<a id="2-install-and-test-the-new-release"></a>
### 2. Neue Version installieren und testen

1. Prüfe die [Hardwarekompatibilität](Hardware-Compatibility-de) und wähle eine Edition und Architektur aus. Lade das ISO-Image und die passende `.iso.sha256`Datei aus derselben [Release von MiniOS](https://github.com/minios-linux/minios-live/releases). [Überprüfe den Download](Verifying-Downloads-de) vor dem Schreiben des Images auf das Laufwerk.
2. Trenne das alte Laufwerk und das Backup, bevor du das neue Laufwerk beschreibst. Prüfe Modell und Kapazität des Ziellaufwerks. Wähle eine [Installationsmethode](Installation-Methods-de). Um nummerierte Sitzungen und `.sb`Module beizubehalten, wähle **Live** in [MiniOS-Installationsprogramm](MiniOS-Installer-de) und verwende beschreibbaren Speicher.
3. Starte das neue Laufwerk mit **Ohne Speichern starten**. Führe `cat /etc/minios-release` aus und prüfe, ob Version und Edition mit dem ausgewählten Image übereinstimmen. Teste Anzeige, Netzwerk, Sound und den Zugriff auf deine Laufwerke. Änderungen, die du in diesem temporären Start vornimmst, gehen verloren.
4. Starte neu und wähle **Neue Sitzung beginnen** aus. Erstelle eine Testdatei in deinem Home-Verzeichnis, speichere bei Bedarf die Sitzung und starte dann erneut in derselben Sitzung. Prüfe, ob die Datei noch vorhanden ist, bevor du deine Daten wiederherstellst.

<a id="3-restore-your-files-and-applications"></a>
### 3. Dateien und Anwendungen wiederherstellen

Beginnen Sie mit Ihren persönlichen Dateien. Installieren Sie die Anwendungen auf dem neuen System erneut, schließen Sie sie und stellen Sie nur die Einstellungen wieder her, die Sie benötigen. Stellen Sie beispielsweise ein Browserprofil wieder her, anstatt alles von `~/.config`. Dieser Ansatz funktioniert auch dann, wenn die alte Sitzung nicht kompatibel ist.

Übernehmen Sie einzelne Änderungen an Boot- und Konfigurationseinstellungen für die neuen Dateien. Verwenden Sie Kernel, initramfs und Basismodule aus derselben Version. Starten Sie den Computer neu, bevor Sie das alte Laufwerk außer Betrieb nehmen, und lassen Sie dabei nur das neue Laufwerk angeschlossen. Öffnen Sie Ihre Dokumente, überprüfen Sie Ihre Anwendungen und vergewissern Sie sich, dass neue Änderungen nach einem Neustart erhalten bleiben.

<a id="optional-recover-a-saved-session"></a>
## Optional: eine gespeicherte Sitzung wiederherstellen

Wenn Sie mehr als einzelne Dateien benötigen, versuchen Sie es mit einer **Kopie**. Behalten Sie die neue Sitzung als Fallback. Für diese Schritte benötigen Sie den Session Manager und eine unterstützte, inaktive Sitzung.

Wählen Sie auf dem alten Laufwerk **Ohne Speichern starten** (in älteren Versionen **Neu starten** genannt). Prüfen Sie die Sitzungsnummer noch einmal:

```bash
sudo minios-session list
```

Das folgende Beispiel exportiert Sitzung 3 auf ein separates Laufwerk, das unter `/media/live/BACKUP` eingehängt ist. Ersetzen Sie die Nummer und den Einhängepunkt durch Ihre eigenen Angaben.

```bash
sudo minios-session export 3 /media/live/BACKUP/session-3.tar.zst
```

Das Archiv enthält **unverschlüsselte Dateien**, auch wenn für die Sitzung LUKS verwendet wurde. Schützen Sie die Sicherung. Beim Import wird standardmäßig eine unverschlüsselte Sitzung erstellt. Wenn Sie eine Verschlüsselung benötigen, wählen Sie LUKS wie unter [Sitzungen und Persistenz](Sessions-and-Persistence-de) ausdrücklich beschrieben aus.

Starten Sie vom neuen Laufwerk, hängen Sie die Sicherung ein und versuchen Sie einen normalen Import:

```bash
sudo minios-session import /media/live/BACKUP/session-3.tar.zst
```

Wenn sich Version, Edition oder Union-Dateisystem unterscheiden, kann der normale Import das Archiv ablehnen. Sie können stattdessen die oben beschriebene Methode zur Wiederherstellung einzelner Dateien verwenden. Um das Archiv trotz der Abweichung in einer separaten Sitzung auszuprobieren, verwenden Sie:

```bash
sudo minios-session import /media/live/BACKUP/session-3.tar.zst --auto-convert
```

`--auto-convert` wählt einen geeigneten Speichermodus aus. Dabei wird die Software in der Sitzung **nicht** aktualisiert. Notieren Sie sich die bei Erfolg angezeigte Sitzungsnummer der **neuen** Sitzung. Starten Sie neu, öffnen Sie **Gespeicherte Sitzung auswählen** und wählen Sie diese Nummer aus. Wenn eine Inkompatibilitätswarnung angezeigt wird, können Sie zur Liste zurückkehren oder die importierte Kopie zurücksetzen:

- **Zurücksetzen, Daten behalten** entfernt systemseitig installierte Anwendungen und setzt die allgemeinen Systemeinstellungen zurück. Wählen Sie diese Option, wenn Sie nicht sicher sind, ob die alten Einstellungen noch gelten.
- **Zurücksetzen, Einstellungen behalten** entfernt systemseitig installierte Anwendungen, behält aber die Systemeinstellungen bei. Verwenden Sie diese Option nur, wenn Sie sicher sind, dass die Einstellungen noch gelten.

Bei beiden Optionen bleiben `/home` und `/root`, Konten, Passwörter und persönliche Einstellungen erhalten. Für das Zurücksetzen muss genügend Speicherplatz für eine zweite Kopie der beibehaltenen Daten vorhanden sein. Wenn die alten Einstellungen Probleme verursachen, starten Sie die neue Sitzung und stellen Sie Dateien gezielt wieder her.

<a id="updating-live-modules-and-the-kernel"></a>
## Live-Module und Kernel aktualisieren

Sie können einzelne benutzerdefinierte Module ersetzen, ohne die MiniOS-Version zu ändern. Erstellen Sie Module neu, die Paketdatensätze für das Zielsystem enthalten. Kombinieren Sie keine veraltete `dpkg` Statusdatei mit paketweisen Datensätzen. Testen Sie Module, die nur Daten enthalten, einzeln. Weitere Informationen finden Sie unter [Module verwalten](Managing-Modules-de).

Bei einem Kernel-Update im laufenden Betrieb müssen das Kernelmodul, `vmlinuz` und das initramfs zusammen bleiben. Die Installation eines `linux-image` Pakets mit APT in einer Live-Sitzung aktualisiert nicht den Kernel, den der Bootloader startet. Folgen Sie den Anweisungen unter [Kernel verwalten](Managing-Kernels-de).
