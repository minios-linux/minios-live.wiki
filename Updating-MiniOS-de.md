<a id="updating-minios"></a>
# MiniOS aktualisieren

Für eine **klassische (native) Installation**, verwenden Sie APT, um installierte Pakete zu aktualisieren. Sie benötigen weder eine neue ISO-Datei noch eine Neuinstallation. Die restlichen Informationen in dieser Einleitung gelten für **modulare Live-Systeme**, auch wenn diese auf einer internen Festplatte installiert sind.

::: warning Ein modulares Live-System auf eine neue Version aktualisieren
Sie können ein modulares Live-System nicht auf ein anderes MiniOS-Release aktualisieren `dist-upgrade` auf eine andere Version aktualisieren. Installieren Sie die neue Version und übertragen Sie anschließend die Dateien und Einstellungen, die Sie behalten möchten.
:::

<a id="apt-is-allowed"></a>
## APT ist erlaubt

MiniOS blockiert oder verbietet APT nicht. Sie können Debian-Pakete installieren und aktualisieren, wenn das sinnvoll ist:

```bash
sudo apt update
sudo apt upgrade
```

<a id="modular-live-minios"></a>
### Modulares Live-MiniOS

In einer Live-MiniOS-Sitzung schreibt APT Paketdateien und Paketmetadaten in die beschreibbare Schicht. Mit Persistenz können diese Änderungen einen Neustart überstehen. Die darunterliegenden schreibgeschützten `.sb`-Module werden dabei nicht verändert; aktualisierte Dateien in der Sitzung überschreiben lediglich die Dateien aus den Modulen.

Dies ist eine Paketpflege **innerhalb dieser Sitzung**, kein Update von MiniOS.
Zudem wird dabei Persistenzspeicher verbraucht und die Sitzung kann sich dadurch deutlich vom veröffentlichten Abbild unterscheiden. Eine neue Sitzung startet dennoch immer mit dem Paketbestand, der in den MiniOS-Modulen enthalten ist.

Ändern Sie nicht die APT-Quellen auf eine andere Debian-Version und führen Sie `upgrade`, `full-upgrade` oder `dist-upgrade` aus, in der Erwartung, eine neuere MiniOS-Version zu erhalten.
Das führt zu einem gemischten Systemzustand; es reproduziert nicht den Modulsatz, die Startdateien, die Firmware-Auswahl, MiniOS-Pakete oder andere Entscheidungen einer veröffentlichten MiniOS-Version.

<a id="after-native-conversion"></a>
### Nach der nativen Konvertierung

Eine native Installation, die mit dem MiniOS Installationsprogramm erstellt wurde, ist ein herkömmliches Debian-Desktop-System und kein modulares MiniOS Live-System. Sie behält die gewohnte MiniOS Desktop-Erfahrung bei, einschließlich der gewählten Desktop-Umgebung, des visuellen Erscheinungsbilds und der üblichen Anwendungen, während die MiniOS-spezifische Live-Software entfernt wird. Das resultierende System verfügt über ein beschreibbares Root-Dateisystem: APT aktualisiert Pakete wie gewohnt, der Kernel wird über Debian-Pakete verwaltet und der installierte Bootloader sowie das initramfs nutzen den klassischen Debian-Workflow.

Das MiniOS Release-Upgrade-Modell findet daher auf das konvertierte System keine Anwendung. Die MiniOS visuelle Identität und die Standard-Desktop-Software können erhalten bleiben, während die laufende Wartung dem normalen Debian-Modell folgt und nicht dem MiniOS Modul-/Sitzungs-Workflow.

<a id="moving-to-a-newer-minios-release"></a>
## Zu einer neueren MiniOS-Version wechseln

Wenn Sie von Version 5.1.1 oder 6.0.0–6.0.4 wechseln, folgen Sie der [Schritt-für-Schritt-Anleitung zum Aktualisieren auf MiniOS 6.0.5](Migrating-to-MiniOS-6-0-5-de).

Behandeln Sie eine neuere MiniOS-Version als separates System:

1. Laden Sie das neue Image herunter und [überprüfen](Verifying-Downloads-de) Sie es.
2. Sichern Sie wichtige Dateien, Konfigurationen, Benutzermodule und persistente Sitzungen wie unter [MiniOS sichern](Backing-Up-MiniOS-de).
3. Installieren Sie die neue Version mit der passenden [Installationsmethode](Installation-Methods-de).
4. Starten Sie sie zunächst mit einer neuen Sitzung und überprüfen Sie, ob die benötigte Hardware und die Anwendungen funktionieren.
5. Migrieren Sie persönliche Dateien und ausgewählte Konfigurationen. Wenn der Session Manager die alte Sitzung exportieren kann, importieren Sie das Archiv und lassen Sie die Kompatibilitätsprüfungen laufen, anstatt den aktiven Sitzungsspeicher manuell zu kopieren.
6. Erstellen Sie benutzerdefinierte Module neu oder installieren Sie sie erneut, wenn ihre Kompatibilität mit der Zielversion nicht bestätigt ist.

Behalten Sie die alte Installation oder Sicherung, bis Sie die neue Version getestet haben.
Kombinieren Sie keine Basismodule, Bootdateien, Kerneldateien oder initramfs-Dateien verschiedener MiniOS-Versionen, um damit ein Upgrade zu erzwingen.

<a id="modules-and-kernels-are-separate-maintenance-tasks"></a>
## Module und Kernel sind separate Wartungsaufgaben

Ein vom Benutzer erstelltes `.sb`-Modul kann bei Bedarf unabhängig ersetzt oder neu gebaut werden. Das verändert die Anpassungsschicht, aber nicht die MiniOS-Version. Siehe [Module verwalten](Managing-Modules-de).

Der MiniOS-Kernel wird ebenfalls als abgestimmtes Kernel-Modul, `vmlinuz`, und initramfs-Set verwaltet. Nutzen Sie dafür [Kernel verwalten](Managing-Kernels-de). Nur ein `linux-image`-Paket mit APT zu aktualisieren, ist nicht der MiniOS-Kernel-Management-Workflow, und das Ändern des Kernels aktualisiert nicht die MiniOS-Version.
