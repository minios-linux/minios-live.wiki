<a id="installing-minios"></a>
# Instalación de MiniOS

Esta guía describe las diferentes formas de instalar MiniOS en dispositivos de almacenamiento.

<a id="1-download-the-minios-iso-file"></a>
## 1. Descarga el archivo ISO de MiniOS

- Descarga el archivo ISO de MiniOS desde el sitio web oficial.

<a id="2-create-a-bootable-drive"></a>
## 2. Crea una unidad de arranque

Elige uno de los siguientes métodos:

- [Método original](Original-Method-es)
- [Usando Rufus](Rufus-es) (Windows) (Recomendado)
- [Usando UNetbootin](UNetbootin-es) (Windows/Linux/MacOS)
- [Usando Ventoy](Ventoy-es) (Windows/Linux) (Recomendado)
- [Usando Balena Etcher](Balena-Etcher-es) (Windows/Linux/MacOS) (Recomendado)
- [Usando `dd`](dd-es) (Linux/MacOS) (Recomendado)
- [Usando Drive Utility](Drive-Utility-es) (Linux) (Recomendado)
- [Usando MiniOS Installer](MiniOS-Installer-es) (Recomendado, solo MiniOS)

<a id="3-booting-from-the-drive"></a>
## 3. Arrancar desde la unidad

1.  Reinicia tu computadora.
2.  Selecciona la unidad de arranque en el menú de inicio de tu computadora para arrancar desde ella.

<a id="4-notes"></a>
## 4. Notas

- El instalador de arranque no soporta multiboot; solo MiniOS será arrancable desde la unidad.
- Tu disco debe usar el esquema de partición `msdos` (usa MBR, no GPT).
- La unidad debe estar formateada con uno de los sistemas de archivos compatibles: FAT32, NTFS, ext2, ext3, ext4, btrfs.

---


**Recordatorio:** El método de instalación original ya no es la principal recomendación, ya que puede ser difícil para usuarios principiantes. Al usar Balena Etcher, `dd` o Drive Utility, la partición para guardar cambios se creará automáticamente.
