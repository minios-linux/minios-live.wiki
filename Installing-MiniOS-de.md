<a id="installing-minios"></a>
# Installation von MiniOS

In diesem Leitfaden werden verschiedene Methoden zur Installation von MiniOS auf Speichermedien beschrieben.

<a id="1-download-the-minios-iso-file"></a>
## 1. MiniOS-ISO-Datei herunterladen

- Laden Sie die MiniOS-ISO-Datei von der offiziellen Website herunter.

<a id="2-create-a-bootable-drive"></a>
## 2. Erstellen eines bootfähigen Laufwerks

Wählen Sie eine der folgenden Methoden:

- [Originalmethode](Original-Method-de)
- [Mit Rufus](Rufus-de) (Windows) (Empfohlen)
- [Mit UNetbootin](UNetbootin-de) (Windows/Linux/MacOS)
- [Mit Ventoy](Ventoy-de) (Windows/Linux) (Empfohlen)
- [Mit Balena Etcher](Balena-Etcher-de) (Windows/Linux/MacOS) (Empfohlen)
- [Mit `dd`](dd-de) (Linux/MacOS) (Empfohlen)
- [Mit Laufwerksdienstprogramm](Drive-Utility-de) (Linux) (Empfohlen)
- [Mit MiniOS Installer](MiniOS-Installer-de) (Empfohlen, nur MiniOS)

<a id="3-booting-from-the-drive"></a>
## 3. Vom Laufwerk booten

1.  Starten Sie Ihren Computer neu.
2.  Wählen Sie das bootfähige Laufwerk im Boot-Menü Ihres Computers aus, um davon zu starten.

<a id="4-notes"></a>
## 4. Hinweise

- Der Boot-Installer unterstützt kein Multiboot; nur MiniOS ist vom Laufwerk startbar.
- Ihre Festplatte muss das `msdos`-Partitionsschema verwenden (MBR statt GPT).
- Das Laufwerk muss mit einem der unterstützten Dateisysteme formatiert sein: FAT32, NTFS, ext2, ext3, ext4, btrfs.

---


**Hinweis:** Die ursprüngliche Installationsmethode wird nicht mehr als Hauptempfehlung geführt, da sie für Einsteiger schwierig sein kann. Bei Verwendung von Balena Etcher, `dd` oder dem Laufwerksdienstprogramm wird die Partition zum Speichern von Änderungen automatisch erstellt.
