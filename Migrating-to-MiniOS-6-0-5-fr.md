<a id="moving-from-minios-511-or-600604-to-605"></a>
# Passer de MiniOS 5.1.1 ou de 6.0.0–6.0.4 à la version 6.0.5

La procédure de mise à jour dépend du mode d’installation, même si vous démarrez depuis un disque interne.

<a id="classic-native-installation-update-with-apt"></a>
## Installation classique (native) : mise à jour avec APT

**Vous n’avez pas besoin de télécharger une nouvelle ISO, de remplacer l’image ni de réinstaller le système.** Une installation native démarre depuis un système de fichiers racine accessible en écriture et n’utilise plus l’image MiniOS. Exécutez :

```bash
sudo apt update
sudo apt upgrade
```

APT installera les mises à jour disponibles pour les paquets installés depuis les dépôts activés. Les applications ajoutées à l’ISO 6.0.5 ne sont pas installées automatiquement simplement parce qu’elles figurent dans cette image. Installez séparément celles que vous souhaitez. **Si vous utilisez l’installation native, vous pouvez vous arrêter ici.**

<a id="modular-live-installation-move-to-a-new-image"></a>
## Installation live modulaire : passer à une nouvelle image

Si vous démarrez depuis `.sb` les modules, vous pouvez passer directement à la version **6.0.5**. Vous n’avez pas besoin d’installer les versions intermédiaires. Le plus sûr est d’installer 6.0.5 sur une deuxième clé USB, de démarrer une nouvelle session et d’y copier vos fichiers. N’effacez pas l’ancienne clé avant d’avoir testé la nouvelle.

Aucune mise à niveau sur place n’est prise en charge, même depuis la version 6.0.4. `apt upgrade` modifie les paquets du système actuel. Il ne remplace ni les modules en lecture seule MiniOS ni les fichiers de démarrage. Ne copiez pas le nouveau `minios/` répertoire par-dessus l’ancien.

<a id="1-save-your-work-on-the-old-system"></a>
## 1. Enregistrer votre travail sur l’ancien système

Sur un système live modulaire, exécutez ces commandes avant l’arrêt pour enregistrer la version, l’édition et la session en cours :

```bash
cat /etc/minios-release
sudo minios-session running
sudo minios-session list
```

1. Copiez vos documents et tous les fichiers cachés importants, comme les profils de navigateur et les clés SSH, sur un autre appareil. Incluez les fichiers stockés en dehors de votre répertoire personnel ou sur des partitions distinctes. Ouvrez quelques fichiers de la sauvegarde pour la vérifier.
2. Notez les applications que vous avez installées. Enregistrez vos modules personnalisés, leurs recettes de compilation et toutes les modifications apportées à `minios/config.conf` ou au menu d’amorçage pour référence.
3. Si vous travaillez dans RAM, enregistrez vos modifications avant l’arrêt. Pour une session SquashFS, utilisez **Enregistrer maintenant**. Session Manager ne peut pas exporter les sessions SquashFS. Pour le Persistence Plugin Ventoy, sauvegardez séparément l’image de persistance détachée et sa configuration Ventoy.

::: warning Avant d’ouvrir un conteneur DynFileFS 5.1.1 dans MiniOS 6
Arrêtez l’ancien système et sauvegardez **l’intégralité du conteneur détaché**, y compris toutes ses parties. Le premier montage en écriture d’un conteneur au format 400 ou 500 peut le convertir au format 600 sur place. Les anciens outils ne pourront plus l’ouvrir. Si la taille de fractionnement est un nombre impair de Mio, la conversion est refusée. Utilisez plutôt l’ancien système pour récupérer vos fichiers.
:::

Si vous souhaitez migrer une session, effectuez l’export décrit ci-dessous **avant de réutiliser l’ancienne clé**. Si vous ne disposez que d’une seule clé USB, effectuez une [sauvegarde complète du périphérique](Backing-Up-MiniOS-fr) depuis un autre système. L’écriture de la nouvelle ISO peut effacer la totalité de la clé, y compris les sessions et les fichiers ordinaires.

<a id="2-install-and-test-605"></a>
## 2. Installer et tester la version 6.0.5

1. Téléchargez l’image ISO et le fichier `.iso.sha256`correspondant depuis la version [MiniOS version 6.0.5](https://github.com/minios-linux/minios-live/releases/tag/v6.0.5). [Vérifiez le téléchargement](Verifying-Downloads-fr) à l’aide du nom de fichier exact de la version 6.0.5. Sur les anciennes machines 32 bits, vérifiez la [compatibilité matérielle](Hardware-Compatibility-fr) : Debian 13 i386 nécessite SSE2.
2. Débranchez l’ancien disque et la sauvegarde avant d’écrire sur le nouveau disque. Vérifiez le modèle et la capacité du disque cible. Choisissez une [méthode d’installation](Installation-Methods-fr). Pour conserver les sessions numérotées et les `.sb` modules, choisissez **Live** dans [Programme d’installation MiniOS](MiniOS-Installer-fr) et utilisez un stockage inscriptible.
3. Pour une installation en mode live, démarrez sur le nouveau disque avec **Démarrer sans enregistrer**. Vérifiez `cat /etc/minios-release` pour `VERSION="6.0.5"`. Testez l’affichage, le réseau, le son et l’accès à vos disques. Les modifications effectuées lors de ce démarrage temporaire seront perdues.
4. Redémarrez et choisissez **Démarrer une nouvelle session**. Créez un fichier de test dans votre répertoire personnel, enregistrez la session si nécessaire, puis redémarrez dans cette même session. Vérifiez que le fichier est toujours présent avant de restaurer vos données.

<a id="3-restore-your-files-and-applications"></a>
## 3. Restaurer vos fichiers et applications

Pour **5.1.1**, commencez par vos fichiers personnels. Réinstallez les applications sur 6.0.5, fermez-les et ne restaurez que les paramètres dont vous avez besoin. Par exemple, restaurez un profil de navigateur plutôt que de remplacer tout `~/.config`. Pour **6.0.0–6.0.4**, la même approche fonctionne même si l’ancienne session est signalée comme incompatible.

Réappliquez individuellement les modifications de démarrage et de configuration aux nouveaux fichiers. Conservez ensemble le noyau, l’initramfs et les modules de base de la version 6.0.5. Reconstruisez les modules personnalisés contenant les enregistrements de paquets pour le nouveau système : ne mélangez pas un ancien `dpkg` fichier d’état avec des enregistrements par paquet. Testez les modules contenant uniquement des données un par un. Voir [Gestion des modules](Managing-Modules-fr).

<a id="optional-recover-a-saved-session"></a>
## Facultatif : récupérer une session enregistrée

Si vous avez besoin de récupérer plus que des fichiers individuels, essayez cette méthode sur une **copie**. Gardez la nouvelle session 6.0.5 comme solution de secours. Ces étapes nécessitent Session Manager et une session inactive prise en charge.

Sur l’ancienne clé, sélectionnez **Nouvelle session** dans la version 5.1.1 ou **Démarrer sans enregistrer** dans la version 6.0.x. Vérifiez à nouveau le numéro de session :

```bash
sudo minios-session list
```

L’exemple suivant exporte la session 3 vers un lecteur distinct monté sur `/media/live/BACKUP`. Remplacez ces valeurs par votre numéro et votre point de montage.

```bash
sudo minios-session export 3 /media/live/BACKUP/session-3.tar.zst
```

L’archive contient des **fichiers non chiffrés**, même si la session utilisait LUKS. Protégez la sauvegarde. Par défaut, l’importation crée une session non chiffrée. Pour activer le chiffrement, sélectionnez explicitement LUKS, comme indiqué dans [Sessions et persistance](Sessions-and-Persistence-fr).

Démarrez sur le nouveau lecteur, montez la sauvegarde et essayez une importation normale :

```bash
sudo minios-session import /media/live/BACKUP/session-3.tar.zst
```

Si la version, l’édition ou le système de fichiers union diffère, l’importation normale peut refuser l’archive. Vous pouvez revenir à la méthode de restauration des fichiers décrite plus haut. Pour essayer l’archive dans une session distincte malgré cette incompatibilité, utilisez :

```bash
sudo minios-session import /media/live/BACKUP/session-3.tar.zst --auto-convert
```

`--auto-convert` sélectionne un mode de stockage adapté. Cette option ne **met pas à niveau** le logiciel de la session. Notez le numéro de la **nouvelle** session affiché une fois l’opération réussie. Redémarrez, ouvrez **Choisir une session enregistrée** et sélectionnez ce numéro. Si un avertissement d’incompatibilité s’affiche, vous pouvez revenir à la liste ou réinitialiser la copie importée :

- **Réinitialiser en conservant les données** supprime les applications installées par le système et réinitialise les paramètres système ordinaires. Privilégiez cette option pour passer de la version 5.1.1.
- **Réinitialiser en conservant les paramètres** supprime les applications installées par le système, mais conserve les paramètres système. N’utilisez cette option que si vous savez que ces paramètres restent applicables.

Les deux options conservent `/home`, `/root`, les comptes, les mots de passe et les paramètres personnels. La réinitialisation nécessite assez d’espace pour créer une deuxième copie des données conservées. Si les anciens paramètres posent problème, démarrez la nouvelle session et restaurez les fichiers de manière sélective.

Avant de mettre l’ancienne clé hors service, redémarrez une fois de plus avec uniquement la nouvelle clé connectée. Ouvrez vos documents, vérifiez vos applications et assurez-vous que les nouvelles modifications sont toujours présentes après un redémarrage.
