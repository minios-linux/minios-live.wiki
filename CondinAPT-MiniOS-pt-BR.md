<a id="condinapt-in-minios-integration-guide"></a>
# CondinAPT no MiniOS: Guia de Integração

Este documento descreve os aspectos específicos do uso do CondinAPT no sistema de build do MiniOS.

> **📚 Documentação Principal:** Para recursos básicos do CondinAPT, consulte o documento principal `CondinAPT.md`

<a id="table-of-contents"></a>
## Índice

- [Integração com o Sistema de Build do MiniOS](#integracao-com-o-sistema-de-build-do-minios)
- [Configuração do MiniOS](#configuracao-do-minios)
- [Uso em Módulos](#uso-em-modulos)
- [Exemplos para MiniOS](#exemplos-para-minios)

<a id="integration-with-minios-build-system"></a>
## Integração com o Sistema de Build do MiniOS

<a id="usage-in-minios-modules"></a>
### Uso em Módulos do MiniOS

O CondinAPT é uma ferramenta padrão para instalação de pacotes em módulos do MiniOS. Ele se integra ao processo de build por meio da interface padrão de módulos.

**No script de instalação do módulo (`install`):**
```bash
#!/bin/bash
set -e

<a id="load-minios-library"></a>
# Load MiniOS library
. /minioslib || exit 1

<a id="install-packages-via-condinapt"></a>
# Install packages via CondinAPT
/linux-live/condinapt \
    -l "$CWD/packages.list" \
    -c /linux-live/build.conf \
    -m /linux-live/condinapt.map
```

<a id="minios-module-structure"></a>
### Estrutura do Módulo MiniOS

Cada módulo em `/linux-live/scripts/` segue uma estrutura padronizada:

```
XX-module-name/
├── packages.list                     # Package list with conditions
├── install                           # Installation script (uses CondinAPT)
├── rootcopy-install/                 # (optional) Files to copy
└── rootcopy-postinstall/             # (optional) Files after installation
```

<a id="minios-configuration"></a>
## Configuração do MiniOS

<a id="contents-of-condinaptmap-in-minios"></a>
### Conteúdo de `condinapt.map` no MiniOS

```text
d=DISTRIBUTION
da=DISTRIBUTION_ARCH
dt=DISTRIBUTION_TYPE
de=DESKTOP_ENVIRONMENT
pv=PACKAGE_VARIANT
ik=INSTALL_KERNEL
kf=KERNEL_FLAVOUR
ka=KERNEL_AUFS
kbd=KERNEL_BUILD_DKMS
ib=INITRAMFS_BUILDER
lo=LOCALE
ml=MULTILINGUAL
kl=KEEP_LOCALES
```

<a id="minios-configuration-variables"></a>
### Variáveis de Configuração do MiniOS

**Principais variáveis do `build.conf`:**
- `DISTRIBUTION` - distribuição alvo (bookworm, trixie, jammy, noble)
- `DISTRIBUTION_ARCH` - arquitetura (amd64, i386, i386-pae)
- `DESKTOP_ENVIRONMENT` - ambiente desktop (core, flux, xfce, lxqt)
- `PACKAGE_VARIANT` - variante do pacote (minimum, standard, toolbox, ultra)
- `INSTALL_KERNEL` - instalar pacote do kernel (true/false)
- `KERNEL_FLAVOUR` - flavor do kernel (none, rt, cloud)
- `KERNEL_AUFS` - suporte a AUFS (true/false)
- `KERNEL_BUILD_DKMS` - compilar módulos DKMS (true/false)
- `INITRAMFS_BUILDER` - gerador de initramfs (livekit, dracut)
- `LOCALE` - localidade do sistema (C, en_US, ru_RU, es_ES, pt_BR)
- `MULTILINGUAL` - suporte multilíngue (true/false)
- `KEEP_LOCALES` - manter localidades (true/false)

**Variáveis calculadas automaticamente (do `minioslib`):**
- `DISTRIBUTION_TYPE` - tipo de distribuição (debian, ubuntu) - determinado automaticamente com base em `DISTRIBUTION`
  - `legacy`: stretch, buster, orel, bionic
  - `current`: bullseye, bookworm, focal, jammy, noble  
  - `future`: trixie, kali-rolling, sid

<a id="usage-in-modules"></a>
## Uso em Módulos

<a id="multimedia-module-example"></a>
### Exemplo de Módulo Multimídia

**`packages.list`:**
```text
<a id="basic-multimedia-codecs---always"></a>
# Basic multimedia codecs - always
gstreamer1.0-plugins-base
gstreamer1.0-plugins-good

<a id="additional-codecs---not-for-minimal-variant"></a>
# Additional codecs - not for minimal variant
gstreamer1.0-plugins-bad -pv=minimum
gstreamer1.0-plugins-ugly -pv=minimum
gstreamer1.0-libav -pv=minimum

<a id="professional-tools---only-for-toolbox-and-ultra"></a>
# Professional tools - only for toolbox and ultra
audacity +{pv=toolbox|pv=ultra}
kdenlive +{pv=toolbox|pv=ultra} +{de=xfce|de=lxqt}

---

<a id="distribution-specific-packages-from-backports"></a>
# Distribution-specific packages from backports
ffmpeg @bookworm-backports +d=bookworm
```

<a id="driver-module-example"></a>
### Exemplo de Módulo de Driver

**`packages.list`:**
```text
<a id="basic-drivers"></a>
# Basic drivers
mesa-utils
xserver-xorg-video-all

<a id="nvidia-drivers---only-for-non-free-distributions"></a>
# NVIDIA drivers - only for non-free distributions
nvidia-driver +d=bookworm -{pv=minimum&de=core}

<a id="amd-drivers---for-modern-distributions"></a>
# AMD drivers - for modern distributions
firmware-amd-graphics +{d=trixie|d=noble}
mesa-vulkan-drivers +{d=trixie|d=noble}

<a id="old-drivers---for-old-systems"></a>
# Old drivers - for old systems
xserver-xorg-video-radeon +d=bookworm
```

<a id="localization-module-example"></a>
### Exemplo de Módulo de Localização

**`packages.list`:**
```text
<a id="basic-locales---always"></a>
# Basic locales - always
locales

<a id="russian-localization"></a>
# Russian localization
language-pack-ru +lo=ru_RU
fonts-liberation +lo=ru_RU
firefox-esr-l10n-ru +lo=ru_RU +{de=xfce|de=lxqt}

<a id="multilingual-support"></a>
# Multilingual support
task-russian +ml=true +lo=ru_RU
hunspell-ru +ml=true +lo=ru_RU

<a id="keeping-locales"></a>
# Keeping locales
vlc-l10n +kl=true +{pv=toolbox|pv=ultra}

<a id="regional-settings-for-different-locales"></a>
# Regional settings for different locales
language-pack-pt +lo=pt_BR
language-pack-de +lo=de_DE
language-pack-fr +lo=fr_FR
```

<a id="examples-for-minios"></a>
## Exemplos para MiniOS

<a id="advanced-filter-usage-in-minios"></a>
### Uso Avançado de Filtros no MiniOS

**`packages.list`:**
```text
<a id="dkms-modules-with-kernel-and-distribution-conditions"></a>
# DKMS modules with kernel and distribution conditions
ntfs3-dkms -ka=true -d=buster -d=trixie -d=sid
zfs-dkms +{pv=toolbox|pv=ultra} +da=amd64 +kbd=true -kf=none

<a id="drivers-for-old-systems"></a>
# Drivers for old systems
broadcom-sta-dkms -d=jammy -ka=true -da=i386
aufs-dkms +dt=debian +d=buster

<a id="exclusion-for-new-distributions"></a>
# Exclusion for new distributions
realtek-rtl8821cu-dkms -d=trixie -d=sid
firmware-b43-installer -d=bionic

<a id="complex-alternatives-with-filters"></a>
# Complex alternatives with filters
exfatprogs -pv=minimum || exfat-utils -pv=minimum && exfat-fuse -pv=minimum

<a id="localization-with-exclusions-and-conditions"></a>
# Localization with exclusions and conditions
vlc-l10n -lo=en_US +{pv=toolbox|pv=ultra}
language-pack-gnome-ru-base +lo=ru_RU +dt=ubuntu
language-pack-gnome-ru-base +ml=true +dt=ubuntu
language-pack-gnome-ru-base +kl=true +dt=ubuntu
```

<a id="optimization-for-minios"></a>
### Otimização para MiniOS

**Agrupamento por funcionalidade:**
```text
#=== Core System ===
systemd +pv=standard +pv=toolbox +pv=ultra
dbus

#=== Desktop Environment ===
xfce4-panel +de=xfce
lxqt-panel +de=lxqt
fluxbox +de=flux

#=== Applications by Variant ===
firefox-esr +{pv=standard|pv=toolbox|pv=ultra}
thunderbird +{pv=toolbox|pv=ultra}
libreoffice +pv=ultra
```

<a id="integration-with-minios-build-process"></a>
## Integração com o Processo de Build do MiniOS

<a id="module-environment-variables"></a>
### Variáveis de Ambiente do Módulo

Dentro do contexto do módulo MiniOS, as seguintes variáveis estão disponíveis:
- `$CWD` - diretório atual do módulo
- `$LIVEKITNAME` - nome do sistema (geralmente "minios")
- `$MODULE` - nome do módulo atual

<a id="using-minioslib"></a>
### Usando minioslib

```bash
#!/bin/bash
set -e

<a id="load-minios-library-1"></a>
# Load MiniOS library
. /minioslib || exit 1

<a id="check-module-conditions"></a>
# Check module conditions
if [ "$PACKAGE_VARIANT" = "minimum" ] && [ "$DESKTOP_ENVIRONMENT" = "core" ]; then
    echo "Skipping module for minimal core build"
    exit 0
fi

<a id="install-packages"></a>
# Install packages
/linux-live/condinapt \
    -l "$CWD/packages.list" \
    -c /linux-live/build.conf \
    -m /linux-live/condinapt.map
```

---


**Para informações completas sobre os recursos do CondinAPT, consulte o documento principal `CondinAPT.md`**
