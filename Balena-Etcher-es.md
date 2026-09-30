<a id="balena-etcher"></a>
# Balena Etcher

Balena Etcher es un programa multiplataforma muy práctico para grabar imágenes ISO en unidades USB. Es compatible con Windows, macOS y Linux.

<a id="important"></a>
## Importante

**Advertencia:** ¡La selección incorrecta del dispositivo resultará en la pérdida de datos! Verifica siempre dos veces la unidad seleccionada y haz una copia de seguridad de los datos importantes.

<a id="drive-requirements"></a>
## Requisitos de la unidad

<a id="drive-size"></a>
### Tamaño de la unidad

Consulta la [Guía de compatibilidad de hardware](Hardware-Compatibility-es) para ver los requisitos detallados del sistema y los tamaños de las unidades.

<a id="preparation"></a>
## Preparación

1. Descarga Balena Etcher desde el [sitio web oficial](https://www.balena.io/etcher/)
2. Instala el programa en tu sistema operativo
3. Conecta la unidad USB

<a id="creating-bootable-usb-drive"></a>
## Crear una unidad USB booteable

1. Abre Balena Etcher
2. Selecciona la imagen ISO de MiniOS:
   - Haz clic en "Flash from file"
   - Especifica la ruta al archivo ISO
3. Selecciona la unidad USB de destino:
   - Haz clic en "Select target"
   - Verifica el modelo y tamaño del dispositivo
4. Inicia la grabación:
   - Haz clic en "Flash!"
   - Espera a que el proceso finalice (5–15 minutos)

<a id="result-and-persistence"></a>
## Resultado y persistencia

Etcher realiza una escritura de imagen en bruto: copia la estructura del ISO en todo el dispositivo de destino. No crea una partición ext4 en el espacio no utilizado, no crea una sesión de persistencia ni realiza un despliegue del Instalador de MiniOS.

La persistencia solo se activa cuando una entrada de arranque o una línea de comandos del kernel la solicita, y aún requiere un almacenamiento adecuado con permisos de escritura. Consulta [Modos de arranque](Boot-Modes-es) y [Persistencia de Initrd](Persistence-Internals-es) antes de depender de los cambios guardados.
