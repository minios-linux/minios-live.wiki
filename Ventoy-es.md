<a id="ventoy"></a>
# Ventoy

Ventoy es una herramienta popular para crear unidades USB de arranque que te permite almacenar varios archivos ISO en un solo dispositivo y arrancar desde cualquiera de ellos.

<a id="important"></a>
## Importante

**Advertencia:** ¡Seleccionar el dispositivo incorrecto resultará en la pérdida de datos! Verifica siempre dos veces la unidad seleccionada y haz una copia de seguridad de la información importante.

**Requisito de modo de arranque:** Para que MiniOS funcione correctamente con Ventoy, DEBES seleccionar el **modo GRUB2** al arrancar, o renombrar tu archivo ISO con el sufijo `VTGRUB2` (por ejemplo, `minios-standard-amd64_VTGRUB2.iso`) para forzar automáticamente el modo GRUB2.

<a id="drive-requirements"></a>
## Requisitos de la unidad

<a id="drive-size"></a>
### Tamaño de la unidad

Consulta la [Guía de compatibilidad de hardware](Hardware-Compatibility-es) para ver los requisitos de sistema y tamaños de unidad detallados.

<a id="installing-ventoy"></a>
## Instalación de Ventoy

<a id="method-1-standard-installation"></a>
### Método 1: Instalación estándar

1. **Descarga Ventoy** desde el [sitio web oficial](https://www.ventoy.net/)
2. **Ejecuta el instalador de Ventoy** y selecciona tu unidad USB
3. **Instala Ventoy** en la unidad (todos los datos serán eliminados)
4. **Copia el archivo ISO de MiniOS** en la carpeta raíz de la unidad USB

Esto crea un medio multiboot con archivos ISO: Ventoy mantiene el ISO como un archivo en su partición de datos y lo presenta al arrancar. No es una escritura de imagen cruda de MiniOS ni un despliegue del instalador de MiniOS.

<a id="method-2-installation-with-separate-data-partition-recommended"></a>
### Método 2: Instalación con partición de datos separada (Recomendado)

1. **Descarga Ventoy** desde el [sitio web oficial](https://www.ventoy.net/)
2. **Ejecuta el instalador de Ventoy** y selecciona tu unidad USB
3. **Activa la opción "Reservar espacio"** durante la instalación para crear una partición adicional
4. **Instala Ventoy** en la unidad
5. **Copia el archivo ISO de MiniOS** en la carpeta raíz de la unidad USB
6. **Crea una partición ext4** en el espacio reservado con la etiqueta `persistence`

Esto proporciona una posible ubicación para persistencia, pero crear la partición no habilita la persistencia ni crea una sesión automáticamente.

<a id="integration-with-minios"></a>
## Integración con MiniOS

MiniOS incluye soporte para detectar un archivo ISO presentado por Ventoy. El descubrimiento de la fuente y la selección de persistencia son procesos separados; Ventoy por sí solo no habilita la persistencia de MiniOS.

<a id="persistence"></a>
### Persistencia

La persistencia solo se habilita cuando una entrada de arranque o una línea de comandos del kernel la solicita. Su activación depende de que exista una ubicación compatible y escribible, así como una sesión utilizable; una instalación estándar de Ventoy no garantiza que se creen automáticamente. Consulta [Modos de arranque](Boot-Modes-es) y [Persistencia en initrd](Persistence-Internals-es) antes de confiar en los cambios guardados.

<a id="using-minios-with-ventoy"></a>
## Uso de MiniOS con Ventoy

<a id="booting"></a>
### Arranque

Después de instalar Ventoy y copiar el archivo ISO de MiniOS en la unidad:

1. **Arranca desde la unidad USB** - selecciónala en la BIOS/UEFI
2. **Selecciona MiniOS** de la lista de archivos ISO disponibles en el menú de Ventoy
3. **IMPORTANTE: Selecciona el modo GRUB2** cuando Ventoy lo solicite
4. **Espera a que MiniOS cargue**

<a id="ventoy-boot-mode-requirements"></a>
### **Requisitos del modo de arranque de Ventoy**

**Para que MiniOS funcione correctamente:**
- **Modo GRUB2** - Requerido para el funcionamiento correcto de MiniOS

**Solución alternativa:**
- Agrega el sufijo `VTGRUB2` al nombre del archivo ISO (por ejemplo, `minios-5.0.0-standard-amd64_VTGRUB2.iso`)
- Esto hace que Ventoy utilice automáticamente el modo GRUB2 sin preguntar
