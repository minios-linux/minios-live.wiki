<a id="dd"></a>
# dd

`dd` es una utilidad de línea de comandos versátil para copiar datos bit a bit entre archivos y dispositivos. Se utiliza principalmente para grabar imágenes ISO en unidades USB, crear copias de seguridad y recuperación de datos.

<a id="important"></a>
## Importante

**Advertencia:** ¡La selección incorrecta del dispositivo resultará en pérdida de datos! Verifica siempre dos veces la unidad seleccionada y haz una copia de seguridad de tus datos importantes.

<a id="drive-requirements"></a>
## Requisitos de la unidad

<a id="drive-size"></a>
### Tamaño de la unidad

Consulta la [Guía de compatibilidad de hardware](Hardware-Compatibility-es) para ver los requisitos del sistema y tamaños de unidad detallados.

<a id="preparation"></a>
## Preparación

1. Identifica tu unidad USB:
   - **Linux:** `lsblk` o `sudo fdisk -l`
   - **macOS:** `diskutil list`

2. Desmonta la unidad:
   - **Linux:** `sudo umount /dev/sdX*`
   - **macOS:** `sudo diskutil unmountDisk /dev/diskX`

<a id="creating-bootable-usb-drive"></a>
## Crear unidad USB booteable

**Linux:**
```bash
sudo dd if=MiniOS.iso of=/dev/sdX bs=4M status=progress conv=fsync
```

**macOS:**
```bash
sudo dd if=MiniOS.iso of=/dev/diskX bs=4m
```

**Reemplazar:**
- `MiniOS.iso` - ruta a tu archivo ISO
- `/dev/sdX` - tu unidad USB (por ejemplo, `/dev/sdb`)

<a id="result-and-persistence"></a>
## Resultado y persistencia

`dd` realiza una escritura de imagen en bruto: copia la estructura del ISO en todo el dispositivo de destino. No crea una partición ext4 en el espacio no utilizado, no crea una sesión de persistencia ni realiza un despliegue del Instalador de MiniOS.

La persistencia solo se habilita cuando una entrada de arranque o una línea de comandos del kernel lo solicita, y aún requiere un almacenamiento adecuado con permisos de escritura. Consulta [Modos de arranque](Boot-Modes-es) y [Persistencia en Initrd](Persistence-Internals-es) antes de confiar en los cambios guardados.
