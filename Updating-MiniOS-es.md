<a id="updating-minios"></a>
# Actualización de MiniOS

La forma de actualizar depende de cómo se instaló MiniOS. Ambos tipos pueden ejecutarse desde una unidad USB o un disco interno.

- **Clásico (nativo)**: el sistema arranca desde un sistema de archivos raíz normal con permisos de escritura. Actualiza los paquetes con APT.
- **Modular (Live)**: el sistema arranca desde `.sb` módulos comprimidos. Puedes actualizar los paquetes durante una sesión o instalar una imagen nueva para cambiar la versión de MiniOS.

Si no estás seguro, ejecuta `findmnt -no FSTYPE /`. En MiniOS, `aufs` o `overlay` suelen indicar que se trata de un sistema Live. Un sistema de archivos raíz como `ext4` o `btrfs` suele indicar una instalación clásica. Una sesión Live almacenada en un directorio también puede aparecer como `native` en el Gestor de sesiones. Ese nombre describe cómo se guardan los cambios, no el tipo de instalación.

<a id="classic-native-installation-update-with-apt"></a>
## Instalación clásica (nativa): actualizar con APT

**No es necesario descargar una nueva ISO, sustituir la imagen ni reinstalar el sistema.** Una instalación nativa arranca desde un sistema de archivos raíz con permisos de escritura y ya no utiliza la imagen MiniOS. Ejecuta:

```bash
sudo apt update
sudo apt upgrade
```

APT instala las actualizaciones disponibles para los paquetes instalados desde los repositorios habilitados. Revisa los cambios propuestos antes de confirmarlos. Si una imagen MiniOS más reciente incluye aplicaciones que no tienes, instala por separado las que quieras. **Para las actualizaciones rutinarias de una instalación nativa, puedes detenerte aquí.**

<a id="live-update-packages-in-one-session"></a>
## Live: actualizar paquetes en una sesión

Puedes ejecutar los mismos comandos APT en una sesión live. Los archivos actualizados tienen prioridad sobre los de los módulos de solo lectura y ocupan espacio en la capa de escritura. Guarda la sesión para conservar los cambios tras reiniciar. Una sesión nueva seguirá usando los paquetes de los módulos originales.

<a id="live-move-to-a-new-minios-release"></a>
## Live: cambiar a una nueva versión de MiniOS

MiniOS no permite actualizar una instalación modular sin reinstalarla. Cambiar las fuentes de APT y ejecutar `dist-upgrade` no sustituirá los módulos ni los archivos de arranque. No copies un directorio `minios/` nuevo sobre el antiguo. La forma más segura de cambiar a una nueva versión es instalarla en una segunda unidad y transferir tus archivos. No borres ningún dato de la unidad antigua hasta que hayas probado la nueva.

<a id="1-save-your-work-on-the-old-system"></a>
### 1. Guarda tu trabajo en el sistema antiguo

En un sistema modular en vivo, ejecuta estos comandos antes de apagarlo para registrar la versión, la edición y la sesión actual:

```bash
cat /etc/minios-release
sudo minios-session running
sudo minios-session list
```

1. Copia tus documentos y todos los archivos ocultos importantes, como los perfiles del navegador y las claves SSH, en otro dispositivo. Incluye los archivos guardados fuera de tu directorio personal o en particiones independientes. Abre algunos archivos de la copia de seguridad para comprobarla.
2. Anota qué aplicaciones instalaste. Guarda tus módulos personalizados, sus recetas de compilación y los cambios que hayas hecho en `minios/config.conf` o en el menú de arranque para consultarlos más adelante.
3. Si trabajas en RAM, guarda los cambios antes de apagarlo. Para una sesión de SquashFS, usa **Guardar ahora**. Session Manager no puede exportar sesiones SquashFS. Para el complemento de persistencia Ventoy, haz una copia de seguridad por separado de la imagen de persistencia desacoplada y de su configuración Ventoy.

::: warning Antes de abrir un contenedor DynFileFS antiguo
Apaga el sistema antiguo y haz una copia de seguridad de todo el **contenedor desacoplado**, incluidas todas sus partes. El primer montaje con permisos de escritura de un contenedor de formato 400 o 500 puede convertirlo al formato 600 en el mismo sitio. Las herramientas antiguas no podrán volver a abrirlo. Si el tamaño de las partes es un número impar de MiB, se rechazará la conversión. Usa el sistema antiguo para copiar tus archivos a otra ubicación.
:::

Si quieres migrar una sesión, completa la exportación que se describe más abajo **antes de reutilizar la unidad antigua**. Si solo tienes una unidad USB, haz una copia de seguridad de [toda la unidad](Backing-Up-MiniOS-es) desde otro sistema. Al escribir la nueva ISO se puede borrar toda la unidad, incluidas las sesiones y los archivos normales.

<a id="2-install-and-test-the-new-release"></a>
### 2. Instala y prueba la nueva versión

1. Comprueba la [compatibilidad del hardware](Hardware-Compatibility-es) y elige una edición y una arquitectura. Descarga la ISO y el archivo correspondiente de `.iso.sha256` de la misma versión [MiniOS versión](https://github.com/minios-linux/minios-live/releases). [Verifica la descarga](Verifying-Downloads-es) antes de escribir la imagen.
2. Desconecta la unidad antigua y la copia de seguridad antes de escribir en la nueva unidad. Comprueba el modelo y la capacidad del destino. Elige un [método de instalación](Installation-Methods-es). Para conservar las sesiones numeradas y los `.sb` módulos, elige **Live** en [Instalador de MiniOS](MiniOS-Installer-es) y usa almacenamiento con permisos de escritura.
3. Arranca desde la nueva unidad con **Iniciar sin guardar**. Ejecuta `cat /etc/minios-release` y comprueba que la versión y la edición coincidan con la imagen que elegiste. Prueba la pantalla, la red, el sonido y el acceso a los discos. Se perderán los cambios realizados durante este arranque temporal.
4. Reinicia y elige **Iniciar nueva sesión**. Crea un archivo de prueba en tu directorio personal, guarda la sesión si es necesario y reinicia en esa misma sesión. Comprueba que el archivo siga ahí antes de restaurar tus datos.

<a id="3-restore-your-files-and-applications"></a>
### 3. Restaura tus archivos y aplicaciones

Empieza por tus archivos personales. Vuelve a instalar las aplicaciones en el nuevo sistema, ciérralas y restaura solo los ajustes que necesites. Por ejemplo, restaura un perfil del navegador en lugar de reemplazar todo el `~/.config`. Este método funciona incluso si la sesión anterior es incompatible.

Vuelve a aplicar los cambios individuales de arranque y configuración a los archivos nuevos. Mantén el kernel, el initramfs y los módulos base de la misma versión. Antes de retirar la unidad antigua, reinicia el sistema con solo la unidad nueva conectada. Abre tus documentos, comprueba tus aplicaciones y confirma que los cambios nuevos se conservan después de reiniciar.

<a id="optional-recover-a-saved-session"></a>
## Opcional: recuperar una sesión guardada

Si necesitas algo más que archivos individuales, prueba esto con una **copia**. Conserva la sesión nueva como alternativa. Estos pasos requieren Session Manager y una sesión compatible e inactiva.

En la unidad antigua, selecciona **Iniciar sin guardar** (llamada **Inicio desde cero** en versiones anteriores). Comprueba de nuevo el número de sesión:

```bash
sudo minios-session list
```

En el siguiente ejemplo se exporta la sesión 3 a una unidad independiente montada en `/media/live/BACKUP`. Sustituye el número y el punto de montaje por los tuyos.

```bash
sudo minios-session export 3 /media/live/BACKUP/session-3.tar.zst
```

El archivo comprimido contiene **archivos sin cifrar**, aunque la sesión usara LUKS. Protege la copia de seguridad. De forma predeterminada, la importación crea una sesión sin cifrar. Si necesitas cifrado, selecciona LUKS explícitamente, tal como se describe en [Sesiones y persistencia](Sessions-and-Persistence-es).

Arranca desde la nueva unidad, monta la copia de seguridad e intenta una importación normal:

```bash
sudo minios-session import /media/live/BACKUP/session-3.tar.zst
```

Si la versión, la edición o el sistema de archivos union son distintos, la importación normal puede rechazar el archivo comprimido. Puedes volver al método de restauración de archivos anterior. Para probar el archivo comprimido en una sesión independiente pese a la incompatibilidad, usa:

```bash
sudo minios-session import /media/live/BACKUP/session-3.tar.zst --auto-convert
```

`--auto-convert` selecciona un modo de almacenamiento adecuado. No **no**actualiza el software de la sesión. Anota el número de sesión **nueva** que se muestra si la operación se realiza correctamente. Reinicia, abre **Elegir una sesión guardada** y selecciona ese número. Si aparece una advertencia de incompatibilidad, puedes volver a la lista o restablecer la copia importada:

- **Restablecer y conservar los datos** elimina las aplicaciones instaladas por el sistema y restablece los ajustes generales del sistema. Elige esta opción si no sabes si los ajustes antiguos siguen siendo válidos.
- **Restablecer y conservar los ajustes** elimina las aplicaciones instaladas por el sistema, pero conserva los ajustes del sistema. Úsala solo si sabes que esos ajustes siguen siendo válidos.

Ambas opciones conservan `/home`, `/root`, las cuentas, las contraseñas y los ajustes personales. Para restablecer el sistema se necesita espacio para una segunda copia de los datos conservados. Si los ajustes antiguos causan problemas, arranca la sesión nueva y restaura los archivos que necesites.

<a id="updating-live-modules-and-the-kernel"></a>
## Actualizar módulos en vivo y el kernel

Puedes sustituir módulos personalizados individuales sin cambiar la versión MiniOS. Vuelve a compilar los módulos que contengan registros de paquetes para el sistema de destino. No mezcles un archivo `dpkg` de estado heredado con registros por paquete. Prueba los módulos que solo contienen datos de uno en uno. Consulta [Gestionar módulos](Managing-Modules-es).

Para actualizar un kernel en vivo, mantén juntos el módulo del kernel, `vmlinuz` e initramfs. Instalar un paquete `linux-image` con APT durante una sesión en vivo no actualiza el kernel que inicia el gestor de arranque. Sigue las instrucciones de [Gestionar kernels](Managing-Kernels-es).
