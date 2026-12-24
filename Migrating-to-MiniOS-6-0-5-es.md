<a id="moving-from-minios-511-or-600604-to-605"></a>
# Pasar de MiniOS 5.1.1 o 6.0.0–6.0.4 a 6.0.5

La forma de actualizar depende del modo de instalación, aunque arranques desde un disco interno.

<a id="classic-native-installation-update-with-apt"></a>
## Instalación clásica (nativa): actualizar con APT

**No hace falta descargar una ISO nueva, reemplazar la imagen ni reinstalar el sistema.** Una instalación nativa arranca desde un sistema de archivos raíz con permisos de escritura y ya no usa la imagen MiniOS. Ejecuta:

```bash
sudo apt update
sudo apt upgrade
```

APT instalará las actualizaciones disponibles para los paquetes instalados desde los repositorios habilitados. Las aplicaciones añadidas a la ISO 6.0.5 no se instalarán automáticamente por el simple hecho de estar incluidas en esa imagen. Instala por separado las que quieras. **Si usas Native, puedes terminar aquí.**

<a id="modular-live-installation-move-to-a-new-image"></a>
## Instalación modular en vivo: cambiar a una nueva imagen

Si arrancas desde `.sb` módulos, puedes pasar directamente a **6.0.5**. No hace falta instalar las versiones intermedias. La opción más segura es instalar 6.0.5 en otra unidad USB, iniciar una sesión nueva y copiar tus archivos. No borres la unidad antigua hasta haber probado la nueva.

No hay ninguna actualización in situ compatible, ni siquiera desde la versión 6.0.4. `apt upgrade` modifica los paquetes del sistema actual. No reemplaza los módulos MiniOS de solo lectura ni los archivos de arranque. No copies el directorio `minios/` nuevo sobre el antiguo.

<a id="1-save-your-work-on-the-old-system"></a>
## 1. Guarda tu trabajo en el sistema antiguo

En un sistema modular en vivo, ejecuta estos comandos antes de apagarlo para guardar información sobre la versión, la edición y la sesión actual:

```bash
cat /etc/minios-release
sudo minios-session running
sudo minios-session list
```

1. Copia tus documentos y todos los archivos ocultos importantes, como los perfiles del navegador y las claves SSH, a otro dispositivo. Incluye los archivos que estén fuera de tu directorio personal o en particiones separadas. Abre algunos archivos de la copia de seguridad para comprobarla.
2. Anota qué aplicaciones instalaste. Guarda tus módulos personalizados, sus recetas de compilación y cualquier cambio en `minios/config.conf` o en el menú de arranque para poder consultarlos.
3. Si trabajas en RAM, guarda los cambios antes de apagar. En una sesión SquashFS, usa **Guardar ahora**. Session Manager no puede exportar sesiones SquashFS. Para el Persistence Plugin de Ventoy, haz una copia de seguridad por separado de la imagen de persistencia desconectada y de su configuración de Ventoy.

::: warning Antes de abrir un contenedor DynFileFS 5.1.1 en MiniOS 6
Apaga el sistema antiguo y haz una copia de seguridad de todo el **contenedor desconectado**, incluidas todas sus partes. El primer montaje con permisos de escritura de un contenedor con formato 400 o 500 puede convertirlo al formato 600 in situ. Las herramientas antiguas no podrán volver a abrirlo. Si el tamaño de las partes es un número impar de MiB, se rechazará la conversión. En su lugar, usa el sistema antiguo para copiar tus archivos.
:::

Si quieres migrar una sesión, completa la exportación descrita a continuación **antes de volver a usar la unidad antigua**. Si solo tienes una unidad USB, haz una copia de seguridad de [todo el dispositivo](Backing-Up-MiniOS-es) desde otro sistema. Al escribir la ISO nueva, se puede borrar toda la unidad, incluidas las sesiones y los archivos normales.

<a id="2-install-and-test-605"></a>
## 2. Instalar y probar la versión 6.0.5

1. Descarga la imagen ISO y el archivo `.iso.sha256` correspondiente de la versión [MiniOS versión 6.0.5](https://github.com/minios-linux/minios-live/releases/tag/v6.0.5). [Verifica la descarga](Verifying-Downloads-es) con el nombre de archivo exacto de la versión 6.0.5. En equipos antiguos de 32 bits, comprueba la [compatibilidad del hardware](Hardware-Compatibility-es): Debian 13 i386 requiere SSE2.
2. Desconecta la unidad antigua y la copia de seguridad antes de escribir en la nueva unidad. Comprueba el modelo y la capacidad del destino. Elige un [método de instalación](Installation-Methods-es). Para conservar las sesiones numeradas y los`.sb` módulos, elige **Live** en [Instalador de MiniOS](MiniOS-Installer-es) y usa almacenamiento con permisos de escritura.
3. Para una instalación en vivo, arranca desde la nueva unidad con **Iniciar sin guardar**. Comprueba `cat /etc/minios-release` para `VERSION="6.0.5"`. Prueba la pantalla, la red, el sonido y el acceso a tus discos. Se perderán los cambios realizados durante este arranque temporal.
4. Reinicia y elige **Iniciar nueva sesión**. Crea un archivo de prueba en tu directorio personal, guarda la sesión si es necesario y reinicia en esa misma sesión. Comprueba que el archivo siga ahí antes de restaurar tus datos.

<a id="3-restore-your-files-and-applications"></a>
## 3. Restaurar los archivos y las aplicaciones

Para **5.1.1**, empieza por los archivos personales. Reinstala las aplicaciones en 6.0.5, ciérralas y restaura solo los ajustes que necesites. Por ejemplo, restaura un perfil del navegador en lugar de reemplazar todo el `~/.config`. Para **6.0.0–6.0.4**, se puede seguir el mismo método aunque la sesión anterior esté marcada como incompatible.

Vuelve a aplicar los cambios individuales de arranque y configuración a los archivos nuevos. Mantén juntos el kernel, el initramfs y los módulos base de 6.0.5. Vuelve a compilar los módulos personalizados que incluyan registros de paquetes para el nuevo sistema: no mezcles un archivo de estado `dpkg` heredado con registros por paquete. Prueba los módulos que solo contienen datos de uno en uno. Consulta [Administrar módulos](Managing-Modules-es).

<a id="optional-recover-a-saved-session"></a>
## Opcional: recuperar una sesión guardada

Si necesitas recuperar algo más que archivos individuales, prueba esto con una **copia**. Conserva la sesión nueva de 6.0.5 como alternativa. Estos pasos requieren Session Manager y una sesión compatible que esté inactiva.

En la unidad antigua, selecciona **Inicio desde cero** en 5.1.1 o **Iniciar sin guardar** en 6.0.x. Vuelve a comprobar el número de sesión:

```bash
sudo minios-session list
```

El siguiente ejemplo exporta la sesión 3 a una unidad independiente montada en `/media/live/BACKUP`. Sustituye el número y el punto de montaje por los tuyos.

```bash
sudo minios-session export 3 /media/live/BACKUP/session-3.tar.zst
```

El archivo contiene **archivos sin cifrar**, incluso si la sesión usaba LUKS. Protege la copia de seguridad. De forma predeterminada, la importación crea una sesión sin cifrar. Si necesitas cifrado, selecciona LUKS explícitamente, tal como se describe en [Sesiones y persistencia](Sessions-and-Persistence-es).

Arranca desde la unidad nueva, monta la copia de seguridad e intenta una importación normal:

```bash
sudo minios-session import /media/live/BACKUP/session-3.tar.zst
```

Si la versión, la edición o el sistema de archivos union son diferentes, es posible que la importación normal rechace el archivo. Puedes volver al método anterior para restaurar los archivos. Para probar el archivo en una sesión independiente pese a la incompatibilidad, usa:

```bash
sudo minios-session import /media/live/BACKUP/session-3.tar.zst --auto-convert
```

`--auto-convert` selecciona un modo de almacenamiento adecuado. No **actualiza** el software de la sesión. Anota el número de la sesión **nueva** que aparece si la operación se completa correctamente. Reinicia, abre **Elegir una sesión guardada** y selecciona ese número. Si aparece una advertencia de incompatibilidad, puedes volver a la lista o restablecer la copia importada:

- **Restablecer y conservar los datos** elimina las aplicaciones instaladas por el sistema y restablece los ajustes generales del sistema. Es la opción recomendada al migrar desde 5.1.1.
- **Restablecer y conservar los ajustes** elimina las aplicaciones instaladas por el sistema, pero conserva los ajustes del sistema. Úsala solo si sabes que esos ajustes siguen siendo válidos.

Ambas opciones conservan `/home`, `/root`, las cuentas, las contraseñas y los ajustes personales. Para restablecer, se necesita espacio para crear una segunda copia de los datos conservados. Si los ajustes antiguos dan problemas, arranca la sesión nueva y restaura los archivos que necesites.

Antes de retirar la unidad antigua, reinicia una vez más con solo la unidad nueva conectada. Abre tus documentos, comprueba tus aplicaciones y confirma que los cambios nuevos se conservan tras reiniciar.
