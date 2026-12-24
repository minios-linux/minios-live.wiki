<a id="updating-minios"></a>
# Mise à jour de MiniOS

Pour une **installation classique (Native)**, utilisez APT pour mettre à jour les paquets installés. Vous n’avez pas besoin d’une nouvelle image ISO ni d’une nouvelle installation. Le reste de cette introduction s’applique aux **systèmes live modulaires**, y compris ceux installés sur un disque interne.

::: warning Passer un système live modulaire à une nouvelle version
Vous ne pouvez pas mettre à niveau un système live modulaire vers une autre version MiniOS avec `dist-upgrade`. Installez la nouvelle version, puis migrez les fichiers et les paramètres que vous souhaitez conserver.
:::

<a id="apt-is-allowed"></a>
## APT est autorisé

MiniOS ne bloque pas APT et ne l’interdit pas. Vous pouvez installer et mettre à jour des paquets Debian lorsque cela est utile :

```bash
sudo apt update
sudo apt upgrade
```

<a id="modular-live-minios"></a>
### MiniOS live modulaire

Dans une session MiniOS live, APT écrit les fichiers des paquets et leurs métadonnées dans la couche inscriptible. Si la persistance est activée, ces modifications peuvent être conservées après un redémarrage. Les modules en lecture seule `.sb` situés sous cette couche ne sont pas modifiés ; les fichiers mis à jour dans la session remplacent simplement ceux des modules.

Il s’agit de la maintenance des paquets **dans cette session**, et non d’une mise à jour de MiniOS.
Cela consomme également de l’espace de persistance et peut faire diverger considérablement la session de l’image publiée. Une nouvelle session démarre toujours avec l’ensemble de paquets contenu dans les modules MiniOS.

Ne modifiez pas les sources APT pour utiliser une autre version de Debian et n’exécutez pas `upgrade`, `full-upgrade` ni `dist-upgrade` dans l’espoir d’obtenir une version MiniOS plus récente.
Cela crée un état système hybride ; cela ne reproduit ni l’ensemble de modules, ni les fichiers de démarrage, ni la sélection du firmware, ni les paquets MiniOS, ni les autres choix d’une version MiniOS publiée.

<a id="after-native-conversion"></a>
### Après la conversion en installation native

Une installation native créée par le Programme d’installation MiniOS est un environnement de bureau Debian classique, et non le système live modulaire MiniOS. Elle conserve l’expérience de bureau familière MiniOS, notamment l’environnement de bureau sélectionné, l’identité visuelle et les applications courantes, tandis que les logiciels live spécifiques à MiniOS sont supprimés. Le système obtenu dispose d’un système de fichiers racine inscriptible : APT met à jour les paquets normalement, le noyau est géré au moyen des paquets Debian, et le chargeur d’amorçage ainsi que l’initramfs installés suivent le processus Debian classique.

Le modèle de mise à niveau de version de MiniOS ne s’applique donc pas à ce système converti. L’identité visuelle MiniOS et les logiciels de bureau courants peuvent être conservés, tandis que la maintenance suit le modèle Debian habituel plutôt que le processus de modules et de sessions de MiniOS.

<a id="moving-to-a-newer-minios-release"></a>
## Passer à une version plus récente de MiniOS

Si vous passez de la version 5.1.1 ou d’une version comprise entre 6.0.0 et 6.0.4, suivez le [guide pas à pas pour passer à la version 6.0.5 de MiniOS](Migrating-to-MiniOS-6-0-5-fr).

Considérez une version plus récente de MiniOS comme un système distinct :

1. Téléchargez et [vérifiez](Verifying-Downloads-fr) la nouvelle image.
2. Sauvegardez les fichiers importants, la configuration, les modules utilisateur et les sessions persistantes comme indiqué dans [Sauvegarde de MiniOS](Backing-Up-MiniOS-fr).
3. Installez la nouvelle version à l’aide de la [méthode d’installation](Installation-Methods-fr).
4. Démarrez-la d’abord avec une nouvelle session et vérifiez que le matériel et les applications dont vous avez besoin fonctionnent.
5. Migrez vos fichiers personnels et les éléments de configuration de votre choix. Si Session Manager permet d’exporter l’ancienne session, importez son archive et laissez les vérifications de compatibilité s’exécuter plutôt que de copier manuellement les données d’une session en cours.
6. Reconstruisez ou réinstallez les modules personnalisés dont la compatibilité avec la version cible n’est pas garantie.

Conservez l’ancienne installation ou sa sauvegarde jusqu’à ce que la nouvelle version ait été testée.
Ne combinez pas des modules de base, des fichiers de démarrage, des fichiers de noyau ou des fichiers initramfs provenant de différentes versions de MiniOS pour tenter de créer une mise à niveau.

<a id="modules-and-kernels-are-separate-maintenance-tasks"></a>
## La gestion des modules et des noyaux est distincte

Un module créé par l’utilisateur `.sb` peut être remplacé ou recréé indépendamment si cela est intentionnel. Cela modifie une couche de personnalisation, et non la version MiniOS. Voir [Gestion des modules](Managing-Modules-fr).

Le noyau MiniOS est également géré comme un ensemble coordonné comprenant le module du noyau, `vmlinuz` et initramfs. Utilisez [Gestion des noyaux](Managing-Kernels-fr) pour cette opération. La mise à jour d’un simple paquet `linux-image` avec APT ne correspond pas à la procédure de gestion du noyau MiniOS, et la modification du noyau ne met pas à jour la version MiniOS.
