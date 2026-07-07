<a id="using-drive-utility"></a>
# Verwendung von Drive Utility

Drive Utility ist ein grafisches Tool zum Schreiben von MiniOS-ISO-Abbildern auf USB-Laufwerke.

**Installation:** In MiniOS standardmäßig enthalten, für andere Distributionen siehe https://github.com/minios-linux/driveutility

<a id="important"></a>
## Wichtig

⚠️ **Warnung:** Eine falsche Laufwerksauswahl führt zu Datenverlust! Überprüfen Sie immer das ausgewählte Laufwerk und sichern Sie wichtige Daten.

<a id="drive-requirements"></a>
## Laufwerksanforderungen

<a id="drive-size-for-minios-writing"></a>
### Laufwerksgröße (für das Schreiben von MiniOS)

Siehe [Hardware-Kompatibilitätsleitfaden](Hardware-Compatibility-de#system-requirements) für detaillierte Systemanforderungen und empfohlene Laufwerksgrößen.

<a id="supported-filesystems"></a>
### Unterstützte Dateisysteme

- **FAT32**: maximale Kompatibilität
- **NTFS**: Windows-Kompatibilität  
- **EXT4**: empfohlen für Linux

<a id="launching-drive-utility"></a>
## Starten von Drive Utility

**Über das Anwendungsmenü:**
1. Menü öffnen → System → „Drive Utility“

**Über das Terminal:**
```bash
driveutility
```

<a id="creating-bootable-usb-drive"></a>
## Erstellen eines bootfähigen USB-Laufwerks

1. **„Write“-Modus** im Hauptfenster auswählen
2. **MiniOS-ISO-Datei auswählen:**
   - Klicken Sie auf die Schaltfläche „Durchsuchen“ neben dem Feld „Quelle“
   - Suchen und wählen Sie die heruntergeladene MiniOS.iso-Datei aus
3. **Ziellaufwerk auswählen:**
   - Wählen Sie Ihr USB-Laufwerk aus der Geräteliste
   - Überprüfen Sie die Auswahl anhand von Größe und Modell
4. **Schreibvorgang starten:**
   - Klicken Sie auf „Write“
   - Bestätigen Sie den Vorgang – alle Daten auf dem Laufwerk werden gelöscht
5. **Warten Sie auf den Abschluss** – der Vorgang dauert einige Minuten

<a id="automatic-change-persistence"></a>
## Automatische Änderungspersistenz

Beim Schreiben von MiniOS mit Drive Utility wird eine exakte Kopie des ISO-Abbilds erstellt. MiniOS erkennt die verwendete Methode automatisch und konfiguriert die Änderungspersistenz beim ersten Start.

<a id="parameter-configuration-for-advanced-users"></a>
### Parameterkonfiguration (für fortgeschrittene Nutzer)

Für eine präzise Persistenzkonfiguration können Boot-Parameter verwendet werden:

- `perchmode=native` – Direktes Speichern auf Partition (wenn freier Speicher vorhanden)
- `perchmode=dynfilefs` – Dynamisch erweiterbare Datei
- `perchmode=raw` – Datei mit fester Größe
- `perchsize=8000` – Speicherplatzgröße für Daten in MB

Details unter [Boot-Parameter](Boot-Parameters-de).
