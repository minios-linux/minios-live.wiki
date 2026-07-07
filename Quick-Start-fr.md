<a id="getting-started-with-minios"></a>
# Bien démarrer avec MiniOS 🌟

Bienvenue sur MiniOS, où la flexibilité et la portabilité de Linux rencontrent la simplicité et la facilité d’utilisation. Si vous découvrez MiniOS, ce guide complet vous aidera à prendre en main votre système d’exploitation et à en tirer le meilleur parti.

<a id="step-1-choose-the-right-minios-edition"></a>
## Étape 1 : Choisir la bonne édition de MiniOS 📦

MiniOS propose trois éditions principales, chacune adaptée à des besoins spécifiques :

- **🚀 Standard** – Le compagnon fiable pour les tâches informatiques quotidiennes
- **🧰 Toolbox** – La boîte à outils pour utilisateurs avancés avec des utilitaires système puissants
- **⚡ Ultra** – La solution tout-en-un avec l’ensemble des fonctionnalités

Pour une description détaillée des fonctionnalités et logiciels inclus dans chaque édition, consultez [À propos de MiniOS](About-MiniOS-fr).

**Options de téléchargement :**
- **Site officiel** : [minios.dev](https://minios.dev) – Présentation complète des éditions et téléchargements directs
- **GitHub Releases** : [Dernières versions](https://github.com/minios-linux/minios-live/releases) – Toutes les versions et notes de publication

Pour une liste détaillée des paquets inclus dans chaque édition, consultez la [Liste des paquets](Packages-fr).

<a id="step-2-create-a-bootable-usb-drive"></a>
## Étape 2 : Créer une clé USB bootable 🔌

**Méthodes d’installation recommandées :**

<a id="windows"></a>
### 🖥️ **Windows**

- **[Rufus](Rufus-fr)** ⭐ – Simple et fiable
- **[Balena Etcher](Balena-Etcher-fr)** ⭐ – Interface graphique multiplateforme
- **[Ventoy](Ventoy-fr)** ⭐ – Prise en charge du multi-boot

<a id="linux"></a>
### 🐧 **Linux**

- **[Commande dd](dd-fr)** ⭐ – Outil en ligne de commande rapide
- **[Balena Etcher](Balena-Etcher-fr)** ⭐ – Interface graphique conviviale

<a id="macos"></a>
### 🍎 **macOS**

- **[Balena Etcher](Balena-Etcher-fr)** ⭐ – Interface graphique facile à utiliser
- **[Commande dd](dd-fr)** ⭐ – Outil terminal intégré

<a id="from-minios"></a>
### 🏠 **Depuis MiniOS**

- **[MiniOS Installer](MiniOS-Installer-fr)** – Outil graphique intégré

**Méthodes supplémentaires :** [UNetbootin](UNetbootin-fr), [Drive Utility](Drive-Utility-fr), [Méthode originale](Original-Method-fr)

<a id="drive-size-requirements"></a>
### Exigences de taille du support

- **Standard (787 Mo)** : minimum 2 Go
- **Toolbox (1,2 Go)** : minimum 4 Go
- **Ultra (1,7 Go)** : minimum 4 Go
- **Taille recommandée** : 8 Go ou plus pour un fonctionnement confortable avec la persistance des modifications

**Remarques importantes :**
- Chaque lien ci-dessus fournit des instructions détaillées étape par étape
- Les méthodes recommandées (⭐) sont testées pour leur fiabilité et leur simplicité
- Choisissez la méthode la plus adaptée à votre système d’exploitation et à votre niveau d’expérience

<a id="step-3-boot-and-explore"></a>
## Étape 3 : Démarrer et explorer 🖥️

Après avoir démarré depuis la clé USB, découvrez l’environnement de bureau MiniOS :

**Fonctionnalités clés à explorer** :
- Menu des applications (panneau en bas à gauche)
- Paramètres système et préférences
- Gestionnaire de fichiers (Thunar)
- Applications préinstallées (navigateur, suite bureautique, utilitaires)
- Options de personnalisation du bureau

L’environnement de bureau par défaut est XFCE, offrant un équilibre entre fonctionnalités et performance.

<a id="step-4-system-configuration"></a>
## Étape 4 : Configuration du système 🌐

**Configurez la langue du système, le clavier, le fuseau horaire et d’autres préférences :**

<a id="using-minios-configurator-recommended"></a>
### 🔧 **Utiliser le Configurateur MiniOS** (Recommandé)

**Accès :** Menu Applications → Système → Configurer MiniOS

**Principaux réglages configurables :**
- **🌍 Langue & Locale** : Définir la langue du système (ex : `en_US.UTF-8`, `ru_RU.UTF-8`, `pt_BR.UTF-8`)
- **⏰ Fuseau horaire** : Configurer votre fuseau horaire (ex : `Europe/Berlin`, `America/New_York`, `Asia/Tokyo`)
- **⌨️ Clavier** : Définir les dispositions et options de basculement (ex : `us,ru` avec `Alt+Shift`)
- **👤 Paramètres utilisateur** : Modifier le nom d’utilisateur, le nom complet et les groupes
- **🔐 Mots de passe** : Définir des mots de passe sécurisés pour les comptes utilisateur et root
- **🖥️ Système** : Configurer le nom d’hôte, activer/désactiver des services
- **🔧 Avancé** : Options de démarrage et comportement du système

**Comment faire :**
1. Ouvrez le Configurateur MiniOS depuis le menu système
2. Naviguez dans les onglets pour configurer chaque aspect
3. Appliquez vos modifications et enregistrez
4. **Redémarrez pour appliquer les changements** – les paramètres prennent effet après le redémarrage et persistent

**Note technique :** Le Configurateur MiniOS modifie le fichier `/etc/live/config.conf`, qui est le principal fichier de configuration de MiniOS contrôlant le comportement du système au démarrage. Pour plus d’informations sur les paramètres et leur fonctionnement, consultez le guide [Fichier de configuration](Configuration-File-fr).

<a id="alternative-command-line-configuration"></a>
### 💻 **Alternative : Configuration en ligne de commande**

**Modifications immédiates (appliquées tout de suite) :**
```bash
<a id="set-system-locale-for-current-session"></a>
# Set system locale for current session
sudo localectl set-locale LANG=en_US.UTF-8

<a id="set-keyboard-layout-with-switching"></a>
# Set keyboard layout with switching
sudo localectl set-x11-keymap us,ru pc105 ,dvorak grp:alt_shift_toggle

<a id="set-timezone"></a>
# Set timezone
sudo timedatectl set-timezone Europe/Berlin

<a id="change-user-password"></a>
# Change user password
passwd live
```

**Pour des changements persistants après redémarrage :** Utilisez le Configurateur MiniOS ou éditez directement `/etc/live/config.conf`.

<a id="additional-configuration-options"></a>
### 📋 **Options de configuration supplémentaires**

- **Édition directe de fichier** : Modifiez `/etc/live/config.conf` manuellement pour les utilisateurs avancés
- **Configuration au démarrage** : Utilisez les [Paramètres de démarrage](Boot-Parameters-fr) pour configurer le système avant son lancement
- **Guide du fichier de configuration** : Consultez le [Fichier de configuration](Configuration-File-fr) pour une référence détaillée de config.conf
- **Pré-installation** : Configurez avant l’installation avec le [MiniOS Installer](MiniOS-Installer-fr)

**Important :** Les modifications de `/etc/live/config.conf` (via le Configurateur MiniOS ou manuellement) nécessitent un redémarrage pour être prises en compte. Les outils en ligne de commande comme `localectl` et `timedatectl` appliquent les changements immédiatement mais peuvent ne pas persister après redémarrage sans configuration appropriée.

<a id="step-5-software-installation"></a>
## Étape 5 : Installation de logiciels 🔄

MiniOS propose plusieurs méthodes pour installer des logiciels :

<a id="apt-package-manager"></a>
### 📦 **Gestionnaire de paquets APT**

Gestion de paquets Debian de base – utilisez `man apt` pour la référence complète des commandes.

<a id="module-system"></a>
### 🔄 **Système de modules**

Modules SquashFS avancés pour des logiciels persistants – consultez le guide [Création de modules](Creating-Modules-fr).

**Différence clé :** Les installations via APT nécessitent la persistance pour survivre aux redémarrages, alors que les modules sont automatiquement persistants.

<a id="step-6-data-persistence"></a>
## Étape 6 : Persistance des données 💾

**Bonne nouvelle :** MiniOS configure automatiquement la persistance des données lors de l’installation ! Vos fichiers, paramètres et logiciels installés sont sauvegardés automatiquement.

<a id="how-it-works"></a>
### Fonctionnement

- **Configuration automatique** : Toutes les méthodes d’installation créent la persistance automatiquement
- **Détection intelligente** : Le système choisit le mode de persistance optimal selon le système de fichiers de votre support
- **Portable** : Vos données vous suivent sur la clé USB

<a id="advanced-configuration"></a>
### Configuration avancée

Pour une configuration personnalisée de la persistance, consultez le guide détaillé [Fichier de configuration](Configuration-File-fr) et la référence [Paramètres de démarrage](Boot-Parameters-fr).

<a id="step-7-security-setup"></a>
## Étape 7 : Sécurisation du système 🔐

<a id="default-accounts"></a>
### 👤 **Comptes par défaut**

- **Utilisateur** : `live` / `evil`
- **Root** : `root` / `toor`

<a id="important-security-steps"></a>
### 🔒 **Étapes de sécurité importantes**

1. **Changez les mots de passe immédiatement** – Les identifiants par défaut sont publics
2. **Utilisez des mots de passe forts et uniques** pour tous les comptes

<a id="password-configuration-methods"></a>
### Méthodes de configuration des mots de passe

- **🔧 Recommandé** : Utilisez le **Configurateur MiniOS** (Menu Applications → Système → Configurer MiniOS → onglet Utilisateur)
- **💻 Ligne de commande** : `passwd live` et `sudo passwd root`
- **📋 Avancé** : Consultez le guide [Renforcement de la sécurité](Security-Hardening-fr) pour une configuration détaillée

⚠️ **N’utilisez jamais les identifiants par défaut sur un système connecté au réseau !**

<a id="step-8-customization-advanced-topics"></a>
## Étape 8 : Personnalisation & sujets avancés 🛠️

<a id="basic-customization"></a>
### 🎨 **Personnalisation de base**

- Thèmes de bureau et fonds d’écran via les paramètres
- Disposition des panneaux et préférences des applications
- Raccourcis clavier et paramètres système

<a id="advanced-configuration-1"></a>
### 🚀 **Configuration avancée**

- **Paramètres de démarrage** : [Référence complète](Boot-Parameters-fr) pour l’optimisation du système
- **Performance** : [Guide d’optimisation](Performance-Optimization-fr) pour de meilleures performances
- **Matériel** : [Guide de compatibilité](Hardware-Compatibility-fr) pour la prise en charge des périphériques

<a id="power-user-features"></a>
### 🔧 **Fonctionnalités avancées**

- **Compilations personnalisées** : [Compiler MiniOS](Building-MiniOS-fr) depuis les sources
- **Création de modules** : [Modules avancés](Creating-Modules-fr)
- **Reconstruction d’ISO** : [Repackager le système live](Rebuilding-ISO-fr) en ISO bootable
- **Mises à jour du noyau** : Guide de [gestion du noyau](Kernel-Management-fr)

<a id="getting-help-community-resources"></a>
## Obtenir de l’aide & ressources communautaires 💬

<a id="documentation"></a>
### 📚 **Documentation**

- **Site officiel** : [minios.dev](https://minios.dev) – Dernières actualités et téléchargements
- **Tous les guides** : Disponibles dans cette documentation

<a id="support-issues"></a>
### 🐛 **Support & signalement de problèmes**

- **Signalement de bugs** : [GitHub Issues](https://github.com/minios-linux/minios-live/issues)
- **Code source** : [Dépôt GitHub](https://github.com/minios-linux/minios-live)

<a id="learning-more"></a>
### 📖 **Pour aller plus loin**

- **Documentation Debian** : [www.debian.org/doc](https://www.debian.org/doc/) – MiniOS étant basé sur Debian
- **Bases de Linux** : Les tutoriels Linux généraux s’appliquent à MiniOS

<a id="welcome-to-minios"></a>
## Bienvenue sur MiniOS ! 🎉

Vous avez désormais tout ce qu’il vous faut pour commencer avec MiniOS. Le système combine la puissance de Linux et la portabilité – idéal pour la récupération système, l’informatique nomade ou un usage quotidien.

**Prochaines étapes :** Choisissez votre édition, créez votre clé USB et lancez-vous dans l’exploration ! 🚀
