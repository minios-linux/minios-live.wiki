<a id="troubleshooting"></a>
# Fehlerbehebung

Beginnen Sie mit Beobachtung und reversiblen Tests. Partitionieren, formatieren, reparieren Sie kein Dateisystem, löschen Sie keine Sitzung und ersetzen Sie keine Boot-Dateien nur, um zu prüfen, ob es hilft. Sichern Sie zuerst wichtige Daten.

<a id="first-checks"></a>
## Erste Überprüfungen

1. [Heruntergeladene Abbilddatei verifizieren](Verifying-Downloads-de).
2. Starten Sie **Ohne Speichern starten**. Wenn das Problem verschwindet, untersuchen Sie die persistente Sitzung oder deren Konfiguration statt des Basis-Abbilds.
3. Entfernen Sie benutzerdefinierte Boot-Parameter und Modulfiter, sofern sie nicht zur Reproduktion des Problems erforderlich sind.
4. Probieren Sie einen anderen USB-Anschluss und, wenn möglich, ein anderes bekannt funktionierendes Gerät oder einen anderen Computer.
5. Notieren Sie den ersten Fehler und den exakten Eintrag im Boot-Menü, nicht nur die zuletzt angezeigte Meldung.
6. Prüfen Sie [Hardware-Kompatibilität](Hardware-Compatibility-de) , wenn dasselbe verifizierte Abbild auf einem Rechner fehlschlägt, aber auf einem anderen funktioniert.

<a id="the-device-does-not-reach-the-minios-boot-menu"></a>
## Das Gerät erreicht das MiniOS Boot-Menü nicht

Ermitteln Sie zuerst, wie das MiniOS-Gerät erstellt wurde.

- Bei einem roh geschriebenen Abbild (`dd`, Etcher, Rufus DD-Modus oder Laufwerksprogramm-Abbildschreiben) reparieren Sie keine einzelnen Boot-Dateien. Ist die Kopie beschädigt, schreiben Sie das gesamte Gerät aus einem verifizierten Abbild neu.
- Bei einer dateibasierten MiniOS-Installation erstellen Sie das bootfähige Layout mit derselben dokumentierten Installationsmethode neu, anstatt GRUB-, Syslinux- oder EFI-Dateien aus einer anderen Version zu kopieren.
- Ventoy besitzt eigenen Bootloader und eigenes Layout. Installieren Sie keinen MiniOS-Bootloader über ein Ventoy-Gerät; verwenden Sie stattdessen das [Ventoy](Ventoy-de)-Verfahren.
- Nach einer nativen Konvertierung verwendet das Ziel einen konventionellen Debian-Bootloader und ein Standard-Dateisystemlayout. Die MiniOS-Desktop-Oberfläche kann erhalten bleiben, aber die MiniOS-Live-Infrastruktur und live-spezifische Werkzeuge sind nicht mehr vorhanden. Sichern Sie wiederherstellbare Daten, bevor Sie die Debian-Bootloader-Reparatur oder Neuinstallation entsprechend BIOS/UEFI und Partitionierung durchführen.

Wenn ein neu erstelltes Gerät weiterhin nicht im Firmware-Boot-Menü erscheint, prüfen Sie den Firmware-Modus, Secure-Boot-Unterstützung der gewählten Architektur, USB-Anschluss/-Gerät und [Hardware-Kompatibilität](Hardware-Compatibility-de).

<a id="the-minios-boot-menu-appears-but-startup-fails"></a>
## Das MiniOS Boot-Menü erscheint, aber der Start schlägt fehl

Entfernen Sie zuerst optionale Parameter. Verwenden Sie `debug` und `timing` , wenn mehr Ausgaben während des frühen Bootvorgangs benötigt werden. `rd.break` dient zur erweiterten initramfs-Analyse, nicht zur Reparatur.

Wenn MiniOS seine Quelle nicht findet, siehe [Systemerkennung](System-Discovery-de). In einer initramfs-Shell sind folgende schreibgeschützte Informationen hilfreich:

```sh
cat /proc/cmdline
blkid
cat /proc/net/dev
findmnt
cat /var/log/livedbg
```

Ein temporäres `from=askdisk` kann helfen, das Gerät zu identifizieren, das tatsächlich MiniOS-Daten enthält. Danach verwenden Sie die dokumentierte `from=`-Syntax, anstatt Gerätenamen zu raten.

Für PXE- oder HTTP-ISO-Start siehe [Netzwerk-Boot](Network-Boot-de). Netzwerk im frühen Boot ist unabhängig vom NetworkManager der laufenden Sitzung.

<a id="module-or-root-union-failures"></a>
### Modul- oder Root-Union-Fehler

Siehe [Modul-Ladevorgang](Module-Loading-de) für die tatsächlichen Regeln zur Modulauswahl und -reihenfolge. Insbesondere gilt:

- `load=` und `noload=` können essentielle Basis- oder Kernelmodule ausschließen; `noload=` gewinnt, wenn beide zutreffen;
- Kandidaten mit demselben Basisnamen belegen denselben Ersetzungsplatz;
- eine `.sb`-Dateiendung beweist nicht, dass die Datei ein gültiges SquashFS-Abbild ist;
- der laufende Kernel muss zum abgestimmten MiniOS-Kernelmodul und den Boot-Dateien passen.

Nach erfolgreichem Booten inspizieren Sie den aktuellen Zustand, ohne ihn zu verändern:

```bash
cat /proc/cmdline
sb list
sb next-boot
findmnt -no FSTYPE,OPTIONS /
findmnt -R /run/initramfs 2>/dev/null
```

<a id="display-problems"></a>
## Anzeigeprobleme

Bei schwarzem Bildschirm, unbrauchbarer Auflösung oder einer Display-Manager-Schleife:

1. Probieren Sie den `text` Boot-Parameter. Eine funktionierende Konsole grenzt Grafik-/Desktop-Probleme von früheren Boot-Fehlern ab.
2. Entfernen Sie manuell gesetzte `xorg-driver` oder `xorg-resolution`-Parameter.
3. Testen Sie **Ohne Speichern starten**, um eine persistente Anzeige-Konfiguration auszuschließen.
4. Notieren Sie GPU und Treiber mit `lspci -nnk`.
5. Untersuchen Sie `journalctl -b -p warning` und `dmesg --level=err,warn`.

Für virtuelle Maschinen siehe [Virtualisierung](Virtualization-de).

<a id="network-problems"></a>
## Netzwerkprobleme

Normale kabelgebundene und WLAN-Verbindungen werden über NetworkManager verwaltet; siehe [Netzwerk](Networking-de).

Ermitteln Sie zuerst, ob das Interface existiert:

```bash
ip link
ip address
ip route
nmcli device status
nmcli connection show
```

- Wenn kein Interface vorhanden ist, notieren Sie `lspci -nnk` oder `lsusb` und suchen Sie nach Firmware- oder Treiberfehlern in `dmesg`.
- Existiert das Interface, aber es gibt keine Adresse, unterscheiden Sie Verbindungs-/DHCP-Probleme von fehlender Hardware-Unterstützung.
- Existiert eine Adresse, testen Sie das Gateway, dann eine IP-Adresse und anschließend einen DNS-Namen, um Link-, Routing- und DNS-Fehler zu unterscheiden.
- Der Boot-Parameter `ip=` gehört zum frühen Netzwerk-Boot und konfiguriert keine persistente NetworkManager-Verbindung. Siehe [Netzwerk-Boot](Network-Boot-de).

<a id="persistence-problems"></a>
## Persistenzprobleme

Starten Sie **Ohne Speichern starten** , bevor Sie einen verdächtigen Persistenzspeicher verändern. Reparieren oder löschen Sie keine einzige Sitzungskopie, solange sie aktiv ist.

Prüfen Sie, was MiniOS aktuell erkennt:

```bash
sudo minios-session list
sudo minios-session running
sudo minios-session active
sudo minios-session status
sudo minios-session info
```

Überprüfen Sie den gewählten Boot-Modus, verfügbaren Schreibplatz, Dateisystem- und Sitzungs-Kompatibilität. Die detaillierten Auswahlregeln finden Sie unter [Sitzungen und Persistenz](Sessions-and-Persistence-de) und [Persistenz-Interna](Persistence-Internals-de).

Ist eine wichtige, nicht laufende `native`, `dynfilefs`, `dynblk`, `vmdk`- oder `raw`-Sitzung noch lesbar, auch in verschlüsselter Form, die entsperrt werden kann, exportieren Sie sie **bevor** Sie mit dem Speicher experimentieren:

```bash
sudo minios-session export <id> /path/to/session.tar.zst
```

Kann der Sitzungsmanager die Sitzung weder lesen noch exportieren, beenden Sie alle Schreibvorgänge auf die Quelle und sichern Sie eine Offline-Kopie des betroffenen Speichers, bevor Sie fortfahren. Bei einer getrennten DynBlk-Sitzung bieten `dynblk inspect /path/to/volume000.db --metadata-only` und `dynblk check /path/to/volume000.db` schreibgeschützte Formatdiagnosen; führen Sie diese nicht auf einem noch eingebundenen Volume aus. MiniOS definiert kein universelles manuelles Verfahren zum Wiederaufbau von DynFileFS-Segmenten, zur Rekonstruktion von DynBlk-Backings, zur Reparatur eines inneren Dateisystems oder zur Wiederherstellung von Sitzungsmetadaten. Eine solche Wiederherstellung ist dateisystem-/container-spezifisch und sollte nur an einer Kopie erfolgen, wenn der Wert der Daten dies rechtfertigt.

Siehe [Backup von MiniOS](Backing-Up-MiniOS-de) für unterstützte Backup- und Sitzungsimport-Workflows.

<a id="storage-and-free-space-problems"></a>
## Speicher- und Platzprobleme

Untersuchen Sie Geräte und Einbindungen, ohne Änderungen vorzunehmen:

```bash
lsblk -o NAME,SIZE,TYPE,FSTYPE,LABEL,UUID,MOUNTPOINTS,MODEL
findmnt
df -hT
df -ih
```

Ein volles Dateisystem kann fehlerhafte Paketoperationen, unvollständige Sitzungs-Sicherungen und andere Folgefehler verursachen. Geben Sie Speicherplatz frei, indem Sie bekannte Daten erst nach Bestätigung des richtigen Dateisystems verschieben oder löschen. Verwenden Sie den MiniOS-Sitzungsmanager für Sitzungs-Löschungen, statt nummerierte Sitzungsverzeichnisse manuell zu entfernen.

Wenn `LIVE_APT_CACHE=volatile`, prüfen Sie auch `findmnt -T /var/cache/apt/archives` und `df -h /var/cache/apt/archives`: Der Archivbereich ist ein begrenztes RAM-Dateisystem und ein großer Download kann ihn füllen, auch wenn auf dem USB-Gerät noch Platz ist. Mit `LIVE_LOG_STORAGE=volatile`, besitzt die normale `/var/log` einen separaten 32 MiB RAM-Grenzwert. Wird einer der Bereiche voll, schreibt MiniOS diese Dateien nicht automatisch auf das USB-Gerät. Siehe [Leistung](Performance-de#reduce-cache-and-log-writes-with-perch).

Dateisystemreparatur ist keine generische MiniOS-Operation. Ist das Dateisystem selbst beschädigt, binden Sie es aus, sichern Sie wichtige Daten oder ein Abbild und verwenden Sie ein für dieses Dateisystem und Speichermedium geeignetes Reparaturverfahren.

<a id="package-changes-and-system-updates"></a>
## Paketänderungen und Systemaktualisierungen

Wenn Probleme nach APT-Paketänderungen auftraten, beachten Sie, dass eine Live-Persistenzsitzung Dateien aus den schreibgeschützten MiniOS-Modulen überschreiben kann. Testen Sie **Ohne Speichern starten**, um mit dem ursprünglichen Modulsatz zu vergleichen. Siehe [Aktualisierung von MiniOS](Updating-MiniOS-de) für den Unterschied zwischen APT-Wartung und dem Wechsel von MiniOS-Releases.

<a id="collecting-logs"></a>
## Protokolle sammeln

Nützliche Informationen umfassen:

```bash
uname -a
cat /etc/os-release
journalctl -b
journalctl -b -p warning
dmesg
lsblk -f
lspci -nnk
lsusb
```

Bei wiederholten Boot-Fehlern auf beschreibbaren MiniOS-Medien `EXPORT_LOGS=true` in `config.conf` exportiert Boot-Protokolle unter `minios/log/`. Siehe [config.conf](config.conf-de).

In einer intakten dauerhaften `perch`-Sitzung werden die beiden obligatorischen Startprotokolle unabhängig von `LIVE_LOG_STORAGE` bereits gespeichert:

```bash
sudo ls -l /var/log/minios/minios-boot.log*
sudo ls -l /var/log/live/config.log*
sudo cat /run/initramfs/minios-persistence/boot-state
findmnt -T /var/log
findmnt -T /var/log/minios
```

Die `.1`, `.2` und `.3`-Versionen sind frühere Starts. Die normale `/var/log`-Einbindung kann `tmpfs` sein, während `/var/log/minios` und `/var/log/live` auf dem Persistenzspeicher verbleiben. Bei SquashFS liegen diese Protokolle ebenfalls unter `minios/changes/<session-id>/boot-logs/`, außerhalb von `changes.sb` ; sie bleiben erhalten, selbst wenn der Shutdown-Snapshot fehlschlägt. Eine fehlgeschlagene oder nicht-dauerhafte `perch`-Aktivierung hat kein garantiertes persistentes Protokollziel. Mit `LIVE_LOG_STORAGE=volatile`, `journalctl -b` und andere normale Protokolle sind nur für den **aktuellen** Boot-Vorgang verfügbar. Aktivieren Sie detaillierte `minios-update-*`-Traces mit `LIVE_CONFIG_DEBUG=true` nur bei Bedarf; normale Fehler werden trotzdem gemeldet.

Entfernen Sie Zugangsdaten, private Schlüssel, WLAN-Passwörter und andere vertrauliche Informationen, bevor Sie Protokolle weitergeben. Bei einem reproduzierbaren Fehler fügen Sie relevante Ausschnitte bei und eröffnen ein Ticket im [MiniOS-Issue-Tracker](https://github.com/minios-linux/minios-live/issues).

<a id="vmdk-sessions-are-not-offered"></a>
### VMDK-Sitzungen werden nicht angeboten

Aktualisieren Sie den DynBlk-Treiber/CLI und die Sitzungstools gemeinsam und bauen Sie dann die
Boot-initrd neu. Die laufende initrd muss `vmdk-session-v1`anzeigen; das Installationsprogramm
prüft jedes Quell-initrd, das es kopieren wird. Die alte leere DynBlk-Markierung
zeigt nur native Block-Unterstützung an und garantiert keine VMDK-Sitzungs-Boot-Unterstützung.
Ändern Sie den Modus einer bestehenden Sitzung nicht von Hand: Verwenden Sie eine explizite Kopie oder
Konvertierung in das andere Format.

<a id="freeing-space-in-dynfilefs-dynblk-or-vmdk-sessions"></a>
### Speicherplatz freigeben in DynFileFS, DynBlk oder VMDK-Sitzungen

Verwenden Sie das Kontextmenü des Sitzungsmanagers **Speicherplatz freigeben...** oder
`minios-session reclaim ID --json`. Bei Klartext-Sitzungen wird dabei das
eigentliche innere ext4 getrimmt und anschließend der zuständige Backend gebeten, Speicherplatz zurückzugewinnen, ohne
aktive Daten zu verschieben. DynFileFS benötigt für diesen Vorgang mindestens Version 4.6.0.
Auf Dateisystemen wie exFAT können innere Lücken der Host-Datei zugeordnet bleiben,
sind aber für den Container wiederverwendbar; `--compact`ist eine separate manuelle Option, die
aktive Daten verlagern und mehr auf das Flash-Gerät schreiben kann. Nichts aktiviert
automatisch Kompaktierung oder LUKS-Discard. Eine verschlüsselte Sitzung kann nur
Speicherplatz zurückgewinnen, der dem zugrunde liegenden Backend durch diesen Befehl bereits bekannt ist.
