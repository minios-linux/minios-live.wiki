<a id="installing-minios"></a>
# Installation de MiniOS

Ce guide décrit différentes méthodes pour installer MiniOS sur des périphériques de stockage.

<a id="1-download-the-minios-iso-file"></a>
## 1. Télécharger le fichier ISO de MiniOS

- Téléchargez le fichier ISO de MiniOS depuis le site officiel.

<a id="2-create-a-bootable-drive"></a>
## 2. Créer un support amorçable

Choisissez l’une des méthodes suivantes :

- [Méthode originale](Original-Method-fr)
- [Avec Rufus](Rufus-fr) (Windows) (Recommandé)
- [Avec UNetbootin](UNetbootin-fr) (Windows/Linux/MacOS)
- [Avec Ventoy](Ventoy-fr) (Windows/Linux) (Recommandé)
- [Avec Balena Etcher](Balena-Etcher-fr) (Windows/Linux/MacOS) (Recommandé)
- [Avec `dd`](dd-fr) (Linux/MacOS) (Recommandé)
- [Avec Drive Utility](Drive-Utility-fr) (Linux) (Recommandé)
- [Avec l’installateur MiniOS](MiniOS-Installer-fr) (Recommandé, MiniOS uniquement)

<a id="3-booting-from-the-drive"></a>
## 3. Démarrage depuis le support

1.  Redémarrez votre ordinateur.
2.  Sélectionnez le support amorçable dans le menu de démarrage de votre ordinateur pour démarrer dessus.

<a id="4-notes"></a>
## 4. Remarques

- L’installateur de démarrage ne prend pas en charge le multiboot ; seul MiniOS sera amorçable depuis le support.
- Votre disque doit utiliser le schéma de partition `msdos` (utilisez MBR, pas GPT).
- Le support doit être formaté avec l’un des systèmes de fichiers pris en charge : FAT32, NTFS, ext2, ext3, ext4, btrfs.

---


**Rappel :** La méthode d’installation originale n’est plus la principale recommandation car elle peut être difficile pour les utilisateurs débutants. Lors de l’utilisation de Balena Etcher, `dd` ou Drive Utility, la partition pour enregistrer les modifications sera créée automatiquement.
