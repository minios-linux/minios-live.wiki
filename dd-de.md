<a id="using-the-dd-command"></a>
# Verwendung des Befehls `dd`

`dd` ist ein vielseitiges Kommandozeilen-Tool zum bitgenauen Kopieren von Daten zwischen Dateien und Geräten. Am häufigsten wird es zum Schreiben von ISO-Abbildern auf USB-Sticks, zur Erstellung von Backups und zur Datenwiederherstellung eingesetzt.

<a id="important"></a>
## Wichtig

⚠️ **Warnung:** Eine falsche Laufwerksauswahl führt zu Datenverlust! Überprüfen Sie immer das ausgewählte Laufwerk und sichern Sie wichtige Daten.

<a id="drive-requirements"></a>
## Laufwerksanforderungen

<a id="drive-size"></a>
### Laufwerksgröße

Siehe [Hardware-Kompatibilitätsleitfaden](Hardware-Compatibility-de#system-requirements) für detaillierte Systemanforderungen und Laufwerksgrößen.

<a id="preparation"></a>
## Vorbereitung

1. Identifizieren Sie Ihren USB-Stick:
   - **Linux:** `lsblk` oder `sudo fdisk -l`
   - **macOS:** `diskutil list`

2. Hängen Sie das Laufwerk aus:
   - **Linux:** `sudo umount /dev/sdX*`
   - **macOS:** `sudo diskutil unmountDisk /dev/diskX`

<a id="creating-bootable-usb-drive"></a>
## Bootfähigen USB-Stick erstellen

**Linux:**
```bash
sudo dd if=MiniOS.iso of=/dev/sdX bs=4M status=progress conv=fsync
```

**macOS:**
```bash
sudo dd if=MiniOS.iso of=/dev/diskX bs=4m
```

**Ersetzen Sie:**
- `MiniOS.iso` – Pfad zu Ihrer ISO-Datei
- `/dev/sdX` – Ihr USB-Stick (z. B. `/dev/sdb`)

<a id="automatic-change-persistence"></a>
## Automatische Änderungspersistenz

Beim ersten Start prüft MiniOS den Dateisystemtyp des Laufwerks und wählt den optimalen Persistenzmodus für Änderungen. Wenn freier Speicherplatz vorhanden ist, erstellt das System automatisch eine ext4-Partition für maximale Performance.

<a id="parameter-configuration-for-advanced-users"></a>
### Parameterkonfiguration (für fortgeschrittene Nutzer)

Für eine präzise Persistenzkonfiguration können Boot-Parameter verwendet werden:

- `perchmode=native` – Direktes Speichern auf Partition (Standard, am schnellsten)
- `perchmode=dynfilefs` – Dynamisch erweiterbare Datei
- `perchmode=raw` – Datei mit fester Größe
- `perchsize=8000` – Speicherplatzgröße für Daten in MB bei Image-Dateien

Details unter [Boot-Parameter](Boot-Parameters-de).
