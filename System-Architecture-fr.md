<a id="minios-system-architecture"></a>
# Architecture du système MiniOS

Ce document fournit une vue d’ensemble technique de l’architecture de MiniOS. Il explique comment les composants du système interagissent pour créer une distribution Linux Live portable.

<a id="overview"></a>
## Vue d’ensemble

MiniOS repose sur une architecture modulaire utilisant un système de fichiers multi-couches et des modules SquashFS. Cette structure garantit flexibilité, portabilité et la possibilité de conserver les données lors de l’utilisation sur des supports amovibles.

<a id="key-components"></a>
## Composants clés

<a id="1-boot-system"></a>
### 1. Système de démarrage

- **Bootloaders :** ISOLINUX/SYSLINUX pour les BIOS Legacy et GRUB pour l’UEFI.
- **Processus de démarrage :** Le bootloader lance le noyau et `initramfs`, qui initialise le matériel et monte les systèmes de fichiers, après quoi l’environnement graphique démarre.

<a id="2-file-system-architecture"></a>
### 2. Architecture du système de fichiers

Le système utilise une structure multi-couches, où chaque couche remplit sa fonction.

```mermaid
graph TD
    subgraph "File System Layers"
        A("User Space")
        B("OverlayFS (Read/Write)")
        C("Additional .sb Modules")
        D("Base .sb Modules")
        E("Kernel + InitramFS")
    end
    A --> B --> C --> D --> E
```

**Description des couches :**
1.  **Couche de démarrage :** Contient le noyau Linux et `initramfs`.
2.  **Couche de base :** Le cœur de MiniOS sous forme de modules SquashFS compressés.
3.  **Couches de modules :** Logiciels additionnels sous forme de fichiers SquashFS séparés.
4.  **Couche overlay :** Permet de sauvegarder les modifications de l’utilisateur.

<a id="3-modular-system"></a>
### 3. Système modulaire

**Modules SquashFS (.sb) :**
- **01-kernel.sb :** Noyau Linux et pilotes.
- **02-firmware.sb :** Microprogrammes pour le matériel.
- **03-gui-base.sb :** Composants de l’interface graphique de base.
- **04-desktop.sb :** Environnement de bureau.
- **05-apps.sb :** Suite d’applications.

**Chargement des modules :**
- Les modules sont chargés dans l’ordre de leur numérotation.
- Chaque module est monté comme une couche « en lecture seule ».
- Les modules avec un numéro supérieur peuvent écraser les fichiers des modules avec un numéro inférieur.

<a id="runtime-architecture"></a>
## Architecture à l’exécution

<a id="live-system-components"></a>
### Composants du système Live

- **`live-config` :** Responsable de la configuration initiale du matériel et de la création de l’utilisateur `live`.
- **Système de persistance :** Permet de sauvegarder les données entre les sessions.

**Structure de stockage sur la clé USB :**
```text
/minios/
├── boot/      # Kernel and boot files
├── modules/   # SquashFS modules
└── changes/   # Storage for persistent data
```
