<a id="condinapt-in-minios-integration-guide"></a>
# CondinAPT en MiniOS: Guía de Integración

Este documento describe los aspectos específicos del uso de CondinAPT en el sistema de construcción de MiniOS.

> **📚 Documentación principal:** Para las funciones básicas de CondinAPT, consulta el documento principal `CondinAPT.md`

<a id="table-of-contents"></a>
## Tabla de Contenidos

- [Integración con el sistema de construcción de MiniOS](#integracion-con-el-sistema-de-construccion-de-minios)
- [Configuración de MiniOS](#configuracion-de-minios)
- [Uso en módulos](#uso-en-modulos)
- [Ejemplos para MiniOS](#ejemplos-para-minios)

<a id="integration-with-minios-build-system"></a>
## Integración con el sistema de construcción de MiniOS

<a id="usage-in-minios-modules"></a>
### Uso en módulos de MiniOS

CondinAPT es una herramienta estándar para la instalación de paquetes en los módulos de MiniOS. Se integra en el proceso de construcción a través de la interfaz estándar de módulos.

**En el script de instalación del módulo (`install`):**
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
### Estructura de los módulos de MiniOS

Cada módulo en `/linux-live/scripts/` sigue una estructura estandarizada:

```
XX-module-name/
├── packages.list                     # Package list with conditions
├── install                           # Installation script (uses CondinAPT)
├── rootcopy-install/                 # (optional) Files to copy
└── rootcopy-postinstall/             # (optional) Files after installation
```

<a id="minios-configuration"></a>
## Configuración de MiniOS

<a id="contents-of-condinaptmap-in-minios"></a>
### Contenido de `condinapt.map` en MiniOS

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
### Variables de configuración de MiniOS

**Variables principales de `build.conf`:**
- `DISTRIBUTION` - distribución objetivo (bookworm, trixie, jammy, noble)
- `DISTRIBUTION_ARCH` - arquitectura (amd64, i386, i386-pae)
- `DESKTOP_ENVIRONMENT` - entorno de escritorio (core, flux, xfce, lxqt)
- `PACKAGE_VARIANT` - variante de paquetes (minimum, standard, toolbox, ultra)
- `INSTALL_KERNEL` - instalar paquete de kernel (true/false)
- `KERNEL_FLAVOUR` - tipo de kernel (none, rt, cloud)
- `KERNEL_AUFS` - soporte AUFS (true/false)
- `KERNEL_BUILD_DKMS` - compilar módulos DKMS (true/false)
- `INITRAMFS_BUILDER` - generador de initramfs (livekit, dracut)
- `LOCALE` - configuración regional del sistema (C, en_US, ru_RU, es_ES, pt_BR)
- `MULTILINGUAL` - soporte multilingüe (true/false)
- `KEEP_LOCALES` - conservar locales (true/false)

**Variables calculadas automáticamente (de `minioslib`):**
- `DISTRIBUTION_TYPE` - tipo de distribución (debian, ubuntu) - determinado automáticamente según `DISTRIBUTION`
  - `legacy`: stretch, buster, orel, bionic
  - `current`: bullseye, bookworm, focal, jammy, noble  
  - `future`: trixie, kali-rolling, sid

<a id="usage-in-modules"></a>
## Uso en módulos

<a id="multimedia-module-example"></a>
### Ejemplo de módulo multimedia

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
### Ejemplo de módulo de drivers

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
### Ejemplo de módulo de localización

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
## Ejemplos para MiniOS

<a id="advanced-filter-usage-in-minios"></a>
### Uso avanzado de filtros en MiniOS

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
### Optimización para MiniOS

**Agrupación por funcionalidad:**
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
## Integración con el proceso de construcción de MiniOS

<a id="module-environment-variables"></a>
### Variables de entorno del módulo

Dentro del contexto del módulo de MiniOS, están disponibles las siguientes variables:
- `$CWD` - directorio actual del módulo
- `$LIVEKITNAME` - nombre del sistema (normalmente "minios")
- `$MODULE` - nombre del módulo actual

<a id="using-minioslib"></a>
### Uso de minioslib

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


**Para información completa sobre las funciones de CondinAPT, consulta el documento principal `CondinAPT.md`**
