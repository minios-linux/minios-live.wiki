<a id="updating-minios"></a>
# Actualización de MiniOS

Para una **instalación clásica (nativa)**, usa APT para actualizar los paquetes instalados. No necesitas una nueva ISO ni una nueva instalación. El resto de esta introducción se aplica a los **sistemas live modulares**, incluidos los instalados en un disco interno.

::: warning Cómo migrar un sistema live modular a una nueva versión
No puedes actualizar un sistema live modular a otra versión MiniOS con `dist-upgrade`. Instala la nueva versión y, después, migra los archivos y ajustes que quieras conservar.
:::

<a id="apt-is-allowed"></a>
## Se permite el uso de APT

MiniOS no bloquea ni prohíbe APT. Puedes instalar y actualizar paquetes de Debian cuando sea útil:

```bash
sudo apt update
sudo apt upgrade
```

<a id="modular-live-minios"></a>
### MiniOS modular en vivo

En una sesión en vivo de MiniOS, APT escribe los archivos de paquetes y metadatos de paquetes en la capa escribible. Con persistencia, esos cambios pueden sobrevivir a un reinicio. Los módulos `.sb` de solo lectura debajo de esa capa no se modifican; los archivos actualizados en la sesión simplemente sobrescriben los archivos de los módulos.

Esto es mantenimiento de paquetes **dentro de esa sesión**, no una actualización de MiniOS.
También consume espacio de persistencia y puede hacer que la sesión difiera considerablemente de la imagen publicada. Una sesión nueva siempre comienza desde el conjunto de paquetes contenido en los módulos de MiniOS.

No cambies las fuentes de APT a otra versión de Debian ni ejecutes `upgrade`, `full-upgrade` o `dist-upgrade` esperando obtener una versión más reciente de MiniOS.
Eso genera un estado mixto del sistema; no reproduce el conjunto de módulos, archivos de arranque, selección de firmware, paquetes de MiniOS ni otras elecciones de una versión publicada de MiniOS.

<a id="after-native-conversion"></a>
### Después de la conversión nativa

Una instalación nativa creada por el Instalador de MiniOS es un escritorio Debian convencional, en lugar del sistema live modular MiniOS. Mantiene la experiencia de escritorio familiar de MiniOS, incluyendo el entorno de escritorio seleccionado, la identidad visual y las aplicaciones habituales, mientras que el software live específico de MiniOS se elimina. El sistema resultante tiene un sistema de archivos raíz editable: APT actualiza los paquetes normalmente, el kernel se gestiona a través de paquetes Debian y el gestor de arranque instalado junto con el initramfs utilizan el flujo de trabajo convencional de Debian.

Por lo tanto, el modelo de actualización de versión de MiniOS no se aplica a ese sistema convertido. La identidad visual de MiniOS y el software de escritorio habitual pueden permanecer, mientras que el mantenimiento continuo sigue el modelo normal de Debian en lugar del flujo de trabajo de módulos/sesiones de MiniOS.

<a id="moving-to-a-newer-minios-release"></a>
## Pasar a una versión más reciente de MiniOS

Si va a pasar de la versión 5.1.1 o de la 6.0.0–6.0.4, siga la [guía paso a paso para MiniOS 6.0.5](Migrating-to-MiniOS-6-0-5-es).

Trate una versión más reciente de MiniOS como un sistema independiente:

1. Descargue y [verifique](Verifying-Downloads-es) la nueva imagen.
2. Haga una copia de seguridad de los archivos importantes, la configuración, los módulos de usuario y las sesiones persistentes, tal como se describe en [Cómo hacer una copia de seguridad de MiniOS](Backing-Up-MiniOS-es).
3. Instale la nueva versión mediante el [método de instalación](Installation-Methods-es).
4. Iníciela primero con una sesión nueva y compruebe el hardware y las aplicaciones que necesita.
5. Migre los archivos personales y la configuración seleccionada. Si Session Manager permite exportar la sesión anterior, importe su archivo y deje que se ejecuten las comprobaciones de compatibilidad, en lugar de copiar manualmente un almacén de sesiones en uso.
6. Vuelva a compilar o instalar los módulos personalizados si no se sabe si son compatibles con la versión de destino.

Conserve la instalación anterior o la copia de seguridad hasta haber probado la nueva versión.
No combine módulos base, archivos de arranque, archivos del kernel ni archivos initramfs de distintas versiones de MiniOS para intentar crear una actualización.

<a id="modules-and-kernels-are-separate-maintenance-tasks"></a>
## Los módulos y los kernels son tareas de mantenimiento independientes

Un módulo de `.sb` creado por el usuario puede ser reemplazado o reconstruido de forma independiente cuando así se desee. Eso modifica una capa de personalización; no cambia la versión de MiniOS. Consulta [Gestión de módulos](Managing-Modules-es).

El kernel de MiniOS también se gestiona como un módulo de kernel coordinado, `vmlinuz`, y un conjunto de initramfs. Utiliza [Gestión de kernels](Managing-Kernels-es) para esa operación. Actualizar solo un paquete de `linux-image` con APT no es el flujo de trabajo de gestión de kernel de MiniOS, y cambiar el kernel no actualiza la versión de MiniOS.
