<a id="getting-started-with-minios"></a>
# Iniziare con MiniOS 🌟

Benvenuto in MiniOS, dove la flessibilità e portabilità di Linux incontrano la comodità e la facilità d’uso. Se sei nuovo su MiniOS, questa guida completa ti aiuterà a iniziare e a sfruttare al meglio il tuo sistema operativo.

<a id="step-1-choose-the-right-minios-edition"></a>
## Passo 1: Scegli l’Edizione MiniOS Giusta 📦

MiniOS offre tre edizioni principali, ognuna pensata per casi d’uso specifici:

- **🚀 Standard** - L’affidabile tuttofare per le attività quotidiane
- **🧰 Toolbox** - Strumenti avanzati per utenti esperti
- **⚡ Ultra** - Tutto-in-uno con tutte le funzionalità incluse

Per descrizioni dettagliate delle funzionalità e del software incluso in ogni edizione, consulta [Informazioni su MiniOS](About-MiniOS-it).

**Opzioni di download:**
- **Sito ufficiale**: [minios.dev](https://minios.dev) - Panoramica completa delle edizioni e download diretti
- **GitHub Releases**: [Ultime versioni](https://github.com/minios-linux/minios-live/releases) - Tutte le versioni e note di rilascio

Per l’elenco dettagliato dei pacchetti inclusi in ogni edizione, vedi la [Lista Pacchetti](Packages-it).

<a id="step-2-create-a-bootable-usb-drive"></a>
## Passo 2: Crea una Chiavetta USB Avviabile 🔌

**Metodi di installazione consigliati:**

<a id="windows"></a>
### 🖥️ **Windows**

- **[Rufus](Rufus-it)** ⭐ - Semplice e affidabile
- **[Balena Etcher](Balena-Etcher-it)** ⭐ - Interfaccia grafica multipiattaforma
- **[Ventoy](Ventoy-it)** ⭐ - Supporto multi-boot

<a id="linux"></a>
### 🐧 **Linux**

- **[dd command](dd-it)** ⭐ - Strumento da terminale veloce
- **[Balena Etcher](Balena-Etcher-it)** ⭐ - Interfaccia grafica intuitiva

<a id="macos"></a>
### 🍎 **macOS**

- **[Balena Etcher](Balena-Etcher-it)** ⭐ - Interfaccia grafica semplice
- **[dd command](dd-it)** ⭐ - Strumento da terminale integrato

<a id="from-minios"></a>
### 🏠 **Da MiniOS**

- **[MiniOS Installer](MiniOS-Installer-it)** - Strumento grafico integrato

**Metodi aggiuntivi:** [UNetbootin](UNetbootin-it), [Drive Utility](Drive-Utility-it), [Metodo Originale](Original-Method-it)

<a id="drive-size-requirements"></a>
### Requisiti Dimensione Unità

- **Standard (787 MB)**: minimo 2 GB
- **Toolbox (1,2 GB)**: minimo 4 GB
- **Ultra (1,7 GB)**: minimo 4 GB
- **Dimensione consigliata**: 8 GB o superiore per un utilizzo ottimale con persistenza delle modifiche

**Note importanti:**
- Ogni link sopra offre istruzioni dettagliate passo-passo
- I metodi consigliati (⭐) sono testati per affidabilità e facilità d’uso
- Scegli il metodo più adatto al tuo sistema operativo e al tuo livello di esperienza

<a id="step-3-boot-and-explore"></a>
## Passo 3: Avvia ed Esplora 🖥️

Dopo l’avvio da USB, esplora l’ambiente desktop di MiniOS:

**Funzionalità principali da scoprire**:
- Menu applicazioni (pannello in basso a sinistra)
- Impostazioni di sistema e preferenze
- Gestore file (Thunar)
- Applicazioni preinstallate (browser, suite office, utility)
- Opzioni di personalizzazione del desktop

L’ambiente desktop predefinito è XFCE, che offre un buon equilibrio tra funzionalità e prestazioni.

<a id="step-4-system-configuration"></a>
## Passo 4: Configurazione del Sistema 🌐

**Configura lingua di sistema, tastiera, fuso orario e altre preferenze:**

<a id="using-minios-configurator-recommended"></a>
### 🔧 **Utilizzo di MiniOS Configurator** (Consigliato)

**Accesso:** Menu Applicazioni → Sistema → Configura MiniOS

**Principali impostazioni configurabili:**
- **🌍 Lingua & Locale**: Imposta la lingua di sistema (es. `en_US.UTF-8`, `ru_RU.UTF-8`, `pt_BR.UTF-8`)
- **⏰ Fuso orario**: Configura il fuso orario (es. `Europe/Berlin`, `America/New_York`, `Asia/Tokyo`)
- **⌨️ Tastiera**: Imposta layout e opzioni di cambio (es. `us,ru` con commutazione `Alt+Shift`)
- **👤 Utente**: Cambia nome utente, nome completo e gruppi
- **🔐 Password**: Imposta password sicure per utente e root
- **🖥️ Sistema**: Configura hostname, abilita/disabilita servizi
- **🔧 Avanzate**: Opzioni di avvio e comportamento del sistema

**Come si usa:**
1. Apri MiniOS Configurator dal menu di sistema
2. Naviga tra le schede per configurare i vari aspetti
3. Applica le modifiche e salva
4. **Riavvia per applicare le modifiche** - le impostazioni avranno effetto dopo il riavvio e saranno persistenti

**Nota tecnica:** MiniOS Configurator modifica `/etc/live/config.conf`, il file principale di configurazione di MiniOS che controlla il comportamento del sistema all’avvio. Per dettagli sui parametri e il loro funzionamento, consulta la guida al [File di Configurazione](Configuration-File-it).

<a id="alternative-command-line-configuration"></a>
### 💻 **Alternativa: Configurazione da Terminale**

**Modifiche immediate (applicate subito):**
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

**Per modifiche persistenti dopo il riavvio:** Usa MiniOS Configurator o modifica direttamente `/etc/live/config.conf`.

<a id="additional-configuration-options"></a>
### 📋 **Opzioni di Configurazione Aggiuntive**

- **Modifica diretta file**: Modifica manualmente `/etc/live/config.conf` per utenti avanzati
- **Configurazione all’avvio**: Usa [Parametri di Boot](Boot-Parameters-it) per configurare il sistema prima dell’avvio
- **Guida file di configurazione**: Consulta [File di Configurazione](Configuration-File-it) per riferimento dettagliato a config.conf
- **Pre-installazione**: Configura prima dell’installazione con [MiniOS Installer](MiniOS-Installer-it)

**Importante:** Le modifiche a `/etc/live/config.conf` (tramite MiniOS Configurator o modifica manuale) richiedono un riavvio per avere effetto. Gli strumenti da terminale come `localectl` e `timedatectl` applicano le modifiche subito ma potrebbero non essere persistenti senza la corretta configurazione.

<a id="step-5-software-installation"></a>
## Passo 5: Installazione Software 🔄

MiniOS offre diversi metodi per installare software:

<a id="apt-package-manager"></a>
### 📦 **APT Package Manager**

Gestione pacchetti Debian di base - usa `man apt` per la guida completa ai comandi.

<a id="module-system"></a>
### 🔄 **Sistema Moduli**

Moduli SquashFS avanzati per software persistente - consulta la guida [Creazione Moduli](Creating-Modules-it).

**Differenza principale:** Le installazioni tramite APT richiedono la persistenza per sopravvivere ai riavvii, mentre i moduli sono automaticamente persistenti.

<a id="step-6-data-persistence"></a>
## Passo 6: Persistenza dei Dati 💾

**Buone notizie:** MiniOS configura automaticamente la persistenza dei dati durante l’installazione! I tuoi file, impostazioni e software installati vengono salvati automaticamente.

<a id="how-it-works"></a>
### Come Funziona

- **Configurazione automatica**: Tutti i metodi di installazione creano la persistenza in automatico
- **Rilevamento intelligente**: Il sistema sceglie la modalità di persistenza ottimale per il file system della tua unità
- **Portatile**: I tuoi dati ti seguono sulla chiavetta USB

<a id="advanced-configuration"></a>
### Configurazione Avanzata

Per una configurazione personalizzata della persistenza, consulta la guida dettagliata al [File di Configurazione](Configuration-File-it) e il riferimento ai [Parametri di Boot](Boot-Parameters-it).

<a id="step-7-security-setup"></a>
## Passo 7: Configurazione Sicurezza 🔐

<a id="default-accounts"></a>
### 👤 **Account Predefiniti**

- **Utente**: `live` / `evil`
- **Root**: `root` / `toor`

<a id="important-security-steps"></a>
### 🔒 **Passaggi di Sicurezza Importanti**

1. **Cambia subito le password** - Le credenziali predefinite sono pubbliche
2. **Usa password forti e uniche** per tutti gli account

<a id="password-configuration-methods"></a>
### Metodi di Configurazione Password

- **🔧 Consigliato**: Usa **MiniOS Configurator** (Menu Applicazioni → Sistema → Configura MiniOS → scheda Utente)
- **💻 Terminale**: `passwd live` e `sudo passwd root`
- **📋 Avanzato**: Consulta la guida [Rafforzamento Sicurezza](Security-Hardening-it) per una configurazione dettagliata

⚠️ **Non utilizzare mai le credenziali predefinite su sistemi collegati in rete!**

<a id="step-8-customization-advanced-topics"></a>
## Passo 8: Personalizzazione & Argomenti Avanzati 🛠️

<a id="basic-customization"></a>
### 🎨 **Personalizzazione Base**

- Temi desktop e sfondi tramite Impostazioni
- Layout del pannello e preferenze delle applicazioni
- Scorciatoie da tastiera e impostazioni di sistema

<a id="advanced-configuration-1"></a>
### 🚀 **Configurazione Avanzata**

- **Parametri di Boot**: [Riferimento completo](Boot-Parameters-it) per l’ottimizzazione del sistema
- **Prestazioni**: [Guida all’ottimizzazione](Performance-Optimization-it) per una maggiore velocità
- **Hardware**: [Guida compatibilità](Hardware-Compatibility-it) per il supporto dispositivi

<a id="power-user-features"></a>
### 🔧 **Funzionalità Avanzate per Power User**

- **Build personalizzate**: [Compilare MiniOS](Building-MiniOS-it) dal sorgente
- **Creazione moduli**: [Moduli avanzati](Creating-Modules-it)
- **Ricostruzione ISO**: [Reimpacchettare il sistema live](Rebuilding-ISO-it) in una ISO avviabile
- **Aggiornamenti kernel**: [Gestione kernel](Kernel-Management-it)

<a id="getting-help-community-resources"></a>
## Supporto & Risorse della Community 💬

<a id="documentation"></a>
### 📚 **Documentazione**

- **Sito ufficiale**: [minios.dev](https://minios.dev) - Ultime novità e download
- **Tutte le guide**: Disponibili in questa raccolta di documentazione

<a id="support-issues"></a>
### 🐛 **Supporto & Segnalazione Problemi**

- **Segnalazione bug**: [GitHub Issues](https://github.com/minios-linux/minios-live/issues)
- **Codice sorgente**: [Repository GitHub](https://github.com/minios-linux/minios-live)

<a id="learning-more"></a>
### 📖 **Per Approfondire**

- **Documentazione Debian**: [www.debian.org/doc](https://www.debian.org/doc/) - MiniOS è basato su Debian
- **Nozioni di base Linux**: Le guide generali su Linux sono valide anche per MiniOS

<a id="welcome-to-minios"></a>
## Benvenuto in MiniOS! 🎉

Ora hai tutto ciò che ti serve per iniziare con MiniOS. Il sistema unisce la potenza di Linux alla comodità portatile - perfetto per il recupero di sistema, il computing portatile o l’uso quotidiano.

**Prossimi passi:** Scegli la tua edizione, crea la tua chiavetta USB e inizia a esplorare! 🚀
