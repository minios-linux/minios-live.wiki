<a id="updating-minios"></a>
# Mise à jour de MiniOS

La procédure de mise à jour dépend de la manière dont MiniOS a été installé. Les deux types peuvent démarrer depuis une clé USB ou un disque interne.

- **Classique (natif)**: le système démarre depuis un système de fichiers racine standard accessible en écriture. Mettez les paquets à jour avec APT.
- **Modulaire (live)**: le système démarre depuis des `.sb`modules compressés. Vous pouvez mettre les paquets à jour au cours d’une session ou installer une nouvelle image pour passer à la version MiniOS.

En cas de doute, exécutez `findmnt -no FSTYPE /`. Sur MiniOS, `aufs` ou `overlay` indique généralement un système live. Un système de fichiers racine tel que `ext4` ou `btrfs` indique généralement une installation classique. Une session live stockée dans un répertoire peut également être appelée `native` dans Session Manager. Ce nom décrit la façon dont les modifications sont enregistrées, et non le type d’installation.

<a id="classic-native-installation-update-with-apt"></a>
## Installation classique (native) : mise à jour avec APT

**Vous n’avez pas besoin de télécharger une nouvelle image ISO, de remplacer l’image ou de réinstaller le système.** Une installation native démarre à partir d’un système de fichiers racine accessible en écriture et n’utilise plus l’image MiniOS. Exécutez :

```bash
sudo apt update
sudo apt upgrade
```

APT installe les mises à jour disponibles pour les paquets installés depuis les dépôts activés. Examinez les modifications proposées avant de confirmer. Si une image MiniOS plus récente inclut des applications que vous n’avez pas, installez séparément celles que vous souhaitez. **Pour les mises à jour courantes d’une installation native, vous pouvez vous arrêter ici.**

<a id="live-update-packages-in-one-session"></a>
## Live : mettez à jour les paquets dans une session

Vous pouvez exécuter les mêmes commandes APT dans une session Live. Les fichiers mis à jour remplacent ceux des modules en lecture seule et occupent de l’espace dans la couche inscriptible. Enregistrez la session pour conserver les modifications après le redémarrage. Une nouvelle session utilise toujours les paquets des modules d’origine.

<a id="live-move-to-a-new-minios-release"></a>
## Live : passer à une nouvelle version de MiniOS

MiniOS ne permet pas de mettre à niveau sur place une installation modulaire. Modifier les sources APT et exécuter `dist-upgrade` ne remplacera pas les modules ni les fichiers d’amorçage. Ne copiez pas un nouveau répertoire `minios/` par-dessus l’ancien. Le moyen le plus sûr de passer à une nouvelle version consiste à l’installer sur un second lecteur et à transférer vos fichiers. N’effacez aucune donnée sur l’ancien lecteur avant d’avoir testé le nouveau.

<a id="1-save-your-work-on-the-old-system"></a>
### 1. Enregistrez votre travail sur l’ancien système

Sur un système modulaire en session live, exécutez ces commandes avant de l’arrêter afin d’enregistrer votre version, votre édition et la session en cours :

```bash
cat /etc/minios-release
sudo minios-session running
sudo minios-session list
```

1. Copiez vos documents et tous les fichiers cachés importants, tels que les profils de navigateur et les clés SSH, sur un autre appareil. Pensez également aux fichiers stockés en dehors de votre répertoire personnel ou sur des partitions distinctes. Ouvrez quelques fichiers de la sauvegarde pour vérifier qu’ils sont lisibles.
2. Notez les applications que vous avez installées. Enregistrez vos modules personnalisés, leurs recettes de compilation et toutes les modifications apportées à `minios/config.conf` ou au menu de démarrage, pour pouvoir vous y référer.
3. Si vous utilisez RAM, enregistrez vos modifications avant l’arrêt. Pour une session SquashFS, utilisez **Enregistrer maintenant**. Session Manager ne peut pas exporter les sessions SquashFS. Pour le Persistence Plugin Ventoy, sauvegardez séparément l’image de persistance détachée et sa configuration Ventoy.

::: warning Avant d’ouvrir un ancien conteneur DynFileFS
Arrêtez l’ancien système et sauvegardez l’**intégralité du conteneur détaché**, y compris toutes ses parties. Le premier montage en écriture d’un conteneur au format 400 ou 500 peut le convertir sur place au format 600. Les anciens outils ne pourront alors plus l’ouvrir. Si la taille des segments est un nombre impair de Mio, la conversion est refusée. Utilisez plutôt l’ancien système pour récupérer vos fichiers.
:::

Si vous souhaitez migrer une session, effectuez l’export décrit ci-dessous **avant de réutiliser l’ancien lecteur**. Si vous ne disposez que d’une seule clé USB, effectuez une [sauvegarde complète du périphérique](Backing-Up-MiniOS-fr) depuis un autre système. L’écriture de la nouvelle ISO peut effacer tout le lecteur, y compris les sessions et les fichiers ordinaires.

<a id="2-install-and-test-the-new-release"></a>
### 2. Installer et tester la nouvelle version

1. Vérifiez la [compatibilité matérielle](Hardware-Compatibility-fr) et choisissez une édition et une architecture. Téléchargez l’image ISO et le fichier correspondant de la même `.iso.sha256` [MiniOS version](https://github.com/minios-linux/minios-live/releases). [Vérifiez le téléchargement](Verifying-Downloads-fr) avant d’écrire l’image.
2. Déconnectez l’ancien lecteur et la sauvegarde avant d’écrire sur le nouveau lecteur. Vérifiez le modèle et la capacité du lecteur cible. Choisissez une [méthode d’installation](Installation-Methods-fr). Pour conserver les sessions numérotées et les`.sb` modules, choisissez **Live** dans [Programme d’installation MiniOS](MiniOS-Installer-fr) et utilisez un stockage inscriptible.
3. Démarrez sur le nouveau lecteur avec **Démarrer sans enregistrer**. Lancez `cat /etc/minios-release` et vérifiez que la version et l’édition correspondent à l’image choisie. Testez l’affichage, le réseau, le son et l’accès à vos disques. Les modifications apportées lors de ce démarrage temporaire seront perdues.
4. Redémarrez et choisissez **Démarrer une nouvelle session**. Créez un fichier de test dans votre répertoire personnel, enregistrez la session si nécessaire, puis redémarrez dans cette même session. Vérifiez que le fichier est toujours présent avant de restaurer vos données.

<a id="3-restore-your-files-and-applications"></a>
### 3. Restaurez vos fichiers et vos applications

Commencez par vos fichiers personnels. Réinstallez les applications sur le nouveau système, fermez-les et ne restaurez que les paramètres dont vous avez besoin. Par exemple, restaurez un profil de navigateur plutôt que de remplacer l’ensemble de `~/.config`. Cette méthode fonctionne même si l’ancienne session est incompatible.

Réappliquez les modifications individuelles apportées au démarrage et à la configuration aux nouveaux fichiers. Conservez le noyau, l’initramfs et les modules de base de la même version. Avant de mettre l’ancien disque hors service, redémarrez avec uniquement le nouveau disque connecté. Ouvrez vos documents, vérifiez vos applications et confirmez que les nouvelles modifications sont conservées après un redémarrage.

<a id="optional-recover-a-saved-session"></a>
## Facultatif : récupérer une session enregistrée

Si vous avez besoin de plus que de simples fichiers, essayez cette méthode sur une **copie**. Conservez la nouvelle session comme solution de secours. Cette procédure nécessite Session Manager et une session prise en charge inactive.

Sur l’ancien lecteur, sélectionnez **Démarrer sans enregistrer** (appelé **Nouveau départ** dans les anciennes versions). Vérifiez à nouveau le numéro de session :

```bash
sudo minios-session list
```

L’exemple suivant exporte la session 3 vers un lecteur distinct monté sur `/media/live/BACKUP`. Remplacez ces valeurs par votre numéro de session et votre point de montage.

```bash
sudo minios-session export 3 /media/live/BACKUP/session-3.tar.zst
```

L’archive contient des **fichiers non chiffrés**, même si la session utilisait LUKS. Protégez la sauvegarde. Par défaut, l’import crée une session non chiffrée. Pour activer le chiffrement, sélectionnez explicitement LUKS, comme indiqué dans [Sessions et persistance](Sessions-and-Persistence-fr).

Démarrez sur le nouveau lecteur, montez la sauvegarde et essayez un import classique :

```bash
sudo minios-session import /media/live/BACKUP/session-3.tar.zst
```

Si la version, l’édition ou le système de fichiers union diffère, l’import classique peut refuser l’archive. Vous pouvez revenir à la méthode de restauration des fichiers décrite plus haut. Pour essayer l’archive dans une session distincte malgré cette incompatibilité, utilisez :

```bash
sudo minios-session import /media/live/BACKUP/session-3.tar.zst --auto-convert
```

`--auto-convert` sélectionne un mode de stockage adapté. Il **ne** met pas à niveau le logiciel de la session. Notez le numéro de la **nouvelle** session affiché une fois l’opération réussie. Redémarrez, ouvrez **Choisir une session enregistrée** et sélectionnez ce numéro. Si un avertissement d’incompatibilité s’affiche, vous pouvez revenir à la liste ou réinitialiser la copie importée :

- **Réinitialiser en conservant les données** supprime les applications installées par le système et réinitialise les paramètres système ordinaires. Choisissez cette option si vous ne savez pas si les anciens paramètres sont toujours adaptés.
- **Réinitialiser en conservant les paramètres** supprime les applications installées par le système, mais conserve les paramètres système. N’utilisez cette option que si vous savez que ces paramètres sont toujours adaptés.

Les deux options conservent `/home`, `/root`, les comptes, les mots de passe et les paramètres personnels. La réinitialisation nécessite assez d’espace pour créer une seconde copie des données conservées. Si les anciens paramètres posent problème, démarrez la nouvelle session et restaurez les fichiers dont vous avez besoin.

<a id="updating-live-modules-and-the-kernel"></a>
## Mise à jour des modules actifs et du noyau

Vous pouvez remplacer des modules personnalisés individuellement sans modifier la version MiniOS. Reconstruisez les modules contenant des enregistrements de paquets pour le système cible. Ne mélangez pas un fichier d’état hérité`dpkg` avec des enregistrements par paquet. Testez les modules contenant uniquement des données un par un. Voir [Gestion des modules](Managing-Modules-fr).

Pour mettre à jour le noyau actif, conservez ensemble le module du noyau, `vmlinuz` et l’initramfs. L’installation d’un paquet `linux-image` avec APT dans une session active ne met pas à jour le noyau démarré par le chargeur d’amorçage. Consultez [Gestion des noyaux](Managing-Kernels-fr).
