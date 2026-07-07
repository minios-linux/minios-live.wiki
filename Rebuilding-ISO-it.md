<a id="rebuilding-iso"></a>
# Ricostruzione ISO

Questa guida spiega come ricostruire e personalizzare le immagini ISO di MiniOS utilizzando gli strumenti integrati. Che tu voglia creare versioni leggere, aggiungere software personalizzato o distribuire sistemi personalizzati, questi strumenti ti permettono di reimpacchettare facilmente il tuo sistema live in una nuova ISO avviabile.

<a id="overview"></a>
## Panoramica

MiniOS offre potenti strumenti per ricostruire immagini ISO direttamente da un sistema live in esecuzione. Questo ti consente di:

- **Rimuovere software indesiderato** per creare distribuzioni più leggere
- **Aggiungere moduli personalizzati** con software aggiuntivo
- **Creare versioni specializzate** per casi d’uso specifici
- **Distribuire sistemi personalizzati** ad altri utenti
- **Creare supporti di installazione** con la tua configurazione attuale

<a id="quick-start"></a>
## Avvio rapido

Il modo più semplice per creare una ISO dal tuo sistema attuale:

```bash
sudo sb2iso
```

Questo crea `minios-YYYYMMDD_HHMM.iso` nella directory corrente con tutti i moduli attualmente caricati.

<a id="main-tool-sb2iso"></a>
## Strumento principale: sb2iso

**sb2iso** è lo strumento principale per ricostruire immagini ISO. Legge il tuo sistema live attuale e lo impacchetta in un file ISO avviabile.

<a id="basic-usage"></a>
### Utilizzo di base

```bash
<a id="create-iso-with-default-name"></a>
# Create ISO with default name
sudo sb2iso

<a id="create-iso-with-custom-name"></a>
# Create ISO with custom name
sudo sb2iso --name my_custom_minios.iso

<a id="create-iso-excluding-specific-modules"></a>
# Create ISO excluding specific modules
sudo sb2iso --exclude 'firefox|libreoffice' --name minios_lite.iso

<a id="add-extra-modules-to-the-iso"></a>
# Add extra modules to the ISO
sudo sb2iso extra_module.sb development_tools.sb --name minios_extended.iso
```

<a id="command-options"></a>
### Opzioni del comando

| Opzione | Descrizione | Esempio |
|--------|-------------|---------|
| `-e, --exclude REGEX` | Esclude file/moduli che corrispondono al pattern | `--exclude 'firefox\|games'` |
| `-n, --name NAME` | Specifica il nome del file di output | `--name minios_custom.iso` |
| `--menu TYPE` | Imposta la lingua o il tipo di menu | `--menu ru_RU` oppure `--menu multilang` |
| `--help` | Mostra le informazioni di aiuto | `--help` |
| `--version` | Mostra la versione | `--version` |

<a id="supported-menu-types"></a>
### Tipi di menu supportati

- **multilang** (predefinito) - Menu multilingua con selezione della lingua
- **Codici lingua** - Menu in singola lingua: `en_US`, `ru_RU`, `de_DE`, `es_ES`, `it_IT`, `id_ID`, `pt_BR`, `pt_PT`, `fr_FR`

<a id="practical-examples"></a>
## Esempi pratici

<a id="creating-lightweight-versions"></a>
### Creazione di versioni leggere

**Rimuovere applicazioni pesanti:**
```bash
sudo sb2iso --exclude 'firefox|libreoffice|gimp|thunderbird' --name minios_light.iso
```

**Creare sistema solo modalità testo:**
```bash
sudo sb2iso --exclude 'desktop|xorg|apps|firefox' --name minios_minimal.iso
```

**Rimuovere applicazioni multimediali:**
```bash
sudo sb2iso --exclude 'vlc|audacity|multimedia' --name minios_office.iso
```

<a id="adding-custom-software"></a>
### Aggiunta di software personalizzato

**Aggiungere strumenti di sviluppo:**
```bash
<a id="first-create-a-development-module-see-creating-modules-guide"></a>
# First create a development module (see Creating Modules guide)
apt2sb install -l 5 gcc g++ make git python3-dev -n 06-development.sb

<a id="then-include-it-in-the-iso"></a>
# Then include it in the ISO
sudo sb2iso 06-development.sb --name minios_dev.iso
```

**Aggiungere applicazioni per il gaming:**
```bash
<a id="create-and-add-a-games-module"></a>
# Create and add a games module
sudo sb2iso games.sb entertainment.sb --name minios_gaming.iso
```

<a id="language-specific-isos"></a>
### ISO specifiche per lingua

**Creare ISO localizzata in russo:**
```bash
sudo sb2iso --menu ru_RU --name minios_ru.iso
```

**Creare ISO in tedesco:**
```bash
sudo sb2iso --menu de_DE --name minios_de.iso
```

<a id="professionaleducational-distributions"></a>
### Distribuzioni professionali/educative

**ISO educativa con strumenti per l’apprendimento:**
```bash
sudo sb2iso educational_software.sb science_tools.sb --exclude 'games|entertainment' --name minios_education.iso
```

**ISO aziendale:**
```bash
sudo sb2iso office_suite.sb accounting_tools.sb --exclude 'games|multimedia' --name minios_business.iso
```

<a id="advanced-customization-workflow"></a>
## Workflow di personalizzazione avanzata

<a id="1-prepare-your-system"></a>
### 1. Prepara il tuo sistema

Inizia con un sistema MiniOS pulito e personalizzalo:

```bash
<a id="install-additional-software"></a>
# Install additional software
sudo apt update
sudo apt install your-packages

<a id="configure-settings"></a>
# Configure settings
<a id="edit-configuration-files"></a>
# Edit configuration files
<a id="set-up-user-preferences"></a>
# Set up user preferences
```

<a id="2-create-custom-modules"></a>
### 2. Crea moduli personalizzati

Salva le tue modifiche come moduli:

```bash
<a id="save-all-system-changes"></a>
# Save all system changes
sudo savechanges my_customizations.sb

<a id="or-create-specific-modules"></a>
# Or create specific modules
sudo apt2sb install package1 package2 -n 05-extra-tools.sb
```

<a id="3-test-your-modules"></a>
### 3. Testa i tuoi moduli

Prima di creare la ISO finale, testa i tuoi moduli:

```bash
<a id="activate-module-to-test"></a>
# Activate module to test
sudo sb activate my_customizations.sb

<a id="test-functionality"></a>
# Test functionality
<a id="if-issues-found-deactivate-and-fix"></a>
# If issues found, deactivate and fix
sudo sb deactivate my_customizations.sb
```

<a id="4-create-final-iso"></a>
### 4. Crea la ISO finale

```bash
<a id="create-iso-with-your-customizations"></a>
# Create ISO with your customizations
sudo sb2iso my_customizations.sb 05-extra-tools.sb --name my_distribution.iso
```

<a id="working-with-modules"></a>
## Gestione dei moduli

<a id="understanding-module-numbers"></a>
### Comprendere la numerazione dei moduli

I moduli vengono caricati in ordine numerico:
- **00-core** - Sistema base (sempre incluso)
- **01-kernel** - Kernel e driver
- **02-firmware** - Firmware hardware
- **03-gui-base** - Componenti base dell’interfaccia grafica
- **04-desktop** - Ambiente desktop
- **05-apps** - Applicazioni
- **06+** - Moduli aggiuntivi

<a id="module-management-commands"></a>
### Comandi di gestione moduli

```bash
<a id="list-active-modules"></a>
# List active modules
sudo sb list

<a id="examine-module-contents"></a>
# Examine module contents
sudo sb2dir module.sb
ls module.sb/
sudo rmsbdir module.sb

<a id="convert-directory-to-module"></a>
# Convert directory to module
sudo dir2sb my_directory/ my_module.sb

<a id="save-current-system-changes"></a>
# Save current system changes
sudo savechanges my_changes.sb
```

<a id="excluding-content-patterns"></a>
## Esclusione di pattern di contenuto

L’opzione `--exclude` utilizza espressioni regolari per identificare i percorsi dei file. Pattern comuni:

<a id="application-exclusions"></a>
### Esclusioni di applicazioni

```bash
<a id="web-browsers"></a>
# Web browsers
--exclude 'firefox|chromium|browser'

<a id="office-suites"></a>
# Office suites
--exclude 'libreoffice|office'

<a id="multimedia"></a>
# Multimedia
--exclude 'vlc|media|audio|video'

<a id="games"></a>
# Games
--exclude 'games|play'

<a id="development-tools"></a>
# Development tools
--exclude 'gcc|development|ide'
```

<a id="system-component-exclusions"></a>
### Esclusioni di componenti di sistema

```bash
<a id="gui-components"></a>
# GUI components
--exclude 'desktop|xorg|gui'

<a id="firmware"></a>
# Firmware
--exclude 'firmware'

<a id="documentation"></a>
# Documentation
--exclude 'doc|man|help'

<a id="language-packs"></a>
# Language packs
--exclude 'locale|lang'
```

<a id="combined-exclusions"></a>
### Esclusioni combinate

```bash
<a id="create-minimal-system"></a>
# Create minimal system
--exclude 'desktop|xorg|apps|firefox|firmware'

<a id="remove-multimedia-and-games"></a>
# Remove multimedia and games
--exclude 'multimedia|games|vlc|audio|video'

<a id="keep-only-core-and-basic-tools"></a>
# Keep only core and basic tools
--exclude 'firefox|libreoffice|games|multimedia|development'
```

<a id="system-requirements"></a>
## Requisiti di sistema

<a id="running-sb2iso"></a>
### Esecuzione di sb2iso

- **Sistema**: Deve essere avviato da MiniOS live
- **Privilegi**: Richiesto accesso root (`sudo`)
- **Memoria**: RAM sufficiente per i file temporanei
- **Spazio**: Spazio libero per la ISO di output (tipicamente 1-4 GB)

<a id="boot-files-requirement"></a>
### Requisito dei file di boot

**sb2iso** richiede che i file di boot siano disponibili. Se hai caricato il sistema in RAM, usa:

```bash
<a id="boot-with-full-ram-copy"></a>
# Boot with full RAM copy
toram=full
```

Oppure assicurati che i file di boot siano accessibili dal supporto originale.

<a id="troubleshooting"></a>
## Risoluzione dei problemi

<a id="common-issues"></a>
### Problemi comuni

**"Impossibile trovare la directory sorgente di MiniOS"**
- Assicurati di essere su un sistema MiniOS live
- Verifica che i file di boot siano disponibili
- Prova a usare il parametro di boot `toram=full`

**"File richiesto non trovato"**
- I file di boot potrebbero mancare
- Assicurati di usare un sistema MiniOS completo

**Errore nella creazione della ISO**
- Controlla lo spazio disponibile su disco
- Verifica di avere i permessi di scrittura
- Assicurati che nessun file sia in uso durante la creazione

**Modulo non incluso**
- Controlla che il file del modulo esista e sia leggibile
- Verifica il formato del modulo (.sb)
- Assicurati che ci sia spazio sufficiente per tutti i moduli

<a id="debug-information"></a>
### Informazioni di debug

Abilita l’output verboso per la risoluzione dei problemi:

```bash
<a id="check-system-status"></a>
# Check system status
sudo sb list
df -h
ls -la /run/initramfs/memory/

<a id="test-module-loading"></a>
# Test module loading
sudo sb activate test_module.sb
sudo sb deactivate test_module.sb
```

<a id="best-practices"></a>
## Best practice

<a id="planning-your-iso"></a>
### Pianificazione della tua ISO

1. **Parti da zero**: Inizia con un sistema MiniOS pulito
2. **Test approfonditi**: Valida tutte le personalizzazioni prima di creare la ISO
3. **Documenta le modifiche**: Tieni traccia delle modifiche effettuate
4. **Considerazioni sulle dimensioni**: Monitora la dimensione della ISO in base alle esigenze di distribuzione

<a id="module-organization"></a>
### Organizzazione dei moduli

1. **Raggruppamento logico**: Raggruppa software correlato nei moduli
2. **Numerazione corretta**: Usa numeri di modulo appropriati
3. **Test**: Testa ogni modulo singolarmente
4. **Dipendenze**: Comprendi le dipendenze tra i moduli

<a id="distribution-preparation"></a>
### Preparazione alla distribuzione

1. **Convenzione di denominazione**: Usa nomi ISO descrittivi
2. **Documentazione**: Includi istruzioni per l’uso
3. **Supporto linguistico**: Considera utenti internazionali
4. **Ottimizzazione delle dimensioni**: Rimuovi componenti non necessari

<a id="integration-with-other-tools"></a>
## Integrazione con altri strumenti

<a id="creating-custom-modules"></a>
### Creazione di moduli personalizzati

Prima di ricostruire la ISO, puoi creare moduli personalizzati:

- **apt2sb** - Crea moduli dall’installazione di pacchetti
- **script2sb** - Crea moduli tramite script personalizzati
- **chroot2sb** - Crea moduli in modo interattivo
- **savechanges** - Salva le modifiche attuali del sistema

Consulta la guida [Creazione Moduli](Creating-Modules-it) per istruzioni dettagliate.

<a id="building-from-source"></a>
### Compilazione dal sorgente

Per una personalizzazione completa, valuta la compilazione dal sorgente:

- **minios-live** - Costruisce sistemi completi da zero
- **minios-cmd** - Interfaccia di build semplificata

Consulta la guida [Building MiniOS](Building-MiniOS-it) per la compilazione dal sorgente.

<a id="conclusion"></a>
## Conclusione

Gli strumenti di ricostruzione ISO di MiniOS offrono un modo potente per personalizzare e redistribuire sistemi Linux. Che tu stia creando distribuzioni specializzate, rimuovendo software indesiderato o aggiungendo funzionalità personalizzate, questi strumenti rendono semplice impacchettare il tuo sistema live in un’immagine ISO professionale.

Inizia con personalizzazioni semplici e passa gradualmente a distribuzioni più complesse man mano che acquisisci familiarità con il sistema a moduli e le opzioni disponibili.
