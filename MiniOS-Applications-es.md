<a id="minios-applications"></a>
# Aplicaciones MiniOS

MiniOS ofrece herramientas gráficas y de línea de comandos para la configuración, instalación, sesiones, módulos, kernels, software y remasterización de imágenes. Estas herramientas están diseñadas en torno a la arquitectura modular en vivo descrita en [Acerca de MiniOS](About-MiniOS-es).

<a id="availability"></a>
## Disponibilidad

Las herramientas disponibles dependen de los paquetes incluidos en la imagen MiniOS. Comprueba un sistema live en ejecución con `dpkg-query`, o consulta los módulos de la imagen y [los manifiestos de paquetes](Package-and-Edition-Contents-es).

En Flux, que una aplicación aparezca en el menú no significa necesariamente que ya esté instalada. Para herramientas como Installer y Configurator, el lanzador ofrece instalar el paquete que falta la primera vez que se usan.

Una instalación nativa conserva la conocida experiencia de escritorio de MiniOS: su identidad visual, el entorno de escritorio seleccionado y las aplicaciones habituales, pero no incluye el software de gestión específico de MiniOS diseñado para la arquitectura live. Las sesiones, `.sb` los módulos, la gestión modular del kernel y flujos de trabajo similares dejan de ser aplicables, por lo que el sistema instalado utiliza las herramientas habituales de Debian para gestionar paquetes, el kernel, la configuración y el gestor de arranque.

<a id="graphical-tools"></a>
## Herramientas gráficas

| Tarea | Herramienta | Ámbito | Documentación |
|---|---|---|---|
| Editar la configuración de MiniOS para el arranque y nuevas sesiones | **Configurador de MiniOS** | Para el modelo de configuración en vivo de MiniOS. Escribe los ajustes para un arranque en vivo posterior y no reconfigura el sistema en ejecución de inmediato. | [Configurador de MiniOS](Preconfiguring-MiniOS-es) |
| Desplegar MiniOS en otro disco | **Instalador de MiniOS** | Se ejecuta desde una sesión en vivo de MiniOS. El modo en vivo mantiene todo el entorno en vivo de MiniOS; el modo nativo crea un escritorio Debian convencional y elimina el software específico de MiniOS destinado al funcionamiento en vivo. | [Instalador de MiniOS](MiniOS-Installer-es) |
| Crear, seleccionar, montar, redimensionar, guardar, recuperar, cifrar o eliminar sesiones persistentes | **Gestor de sesiones de MiniOS** | Solo para sistemas en vivo MiniOS. Puede escribir sesiones compatibles respaldadas por RAM en su almacenamiento original, cambiar frases de acceso LUKS separadas y montar sesiones de contenedor inactivas para acceder a archivos. | [Gestión de sesiones](Sessions-and-Persistence-es) |
| Empaquetar, activar, inspeccionar o eliminar kernels de MiniOS | **Gestor de kernels de MiniOS** | Solo para sistemas en vivo modulares MiniOS. El empaquetado desde el repositorio también puede agregar controladores compatibles del catálogo DKMS curado de MiniOS. | [Gestión de kernel](Managing-Kernels-es) |
| Instalar aplicaciones o construir módulos de aplicaciones a partir de recetas del catálogo | **Tienda de aplicaciones de MiniOS** | Sistemas en vivo MiniOS. La construcción de módulos puede mantener un nivel de receta o usar un nivel de base de compilación explícito; las recetas pueden requerir aceptación de licencia. | [Tienda de aplicaciones de MiniOS](Installing-Software-es) |
| Remasterizar una imagen existente de MiniOS mediante un proyecto guiado | **Constructor de imágenes MiniOS** | Utiliza la sesión en ejecución, una ISO o un medio óptico. La captura de sesión requiere la fuente de la sesión en ejecución con su fuente completa y el conjunto activo de módulos externos; no está disponible para fuentes ISO/ópticas seleccionadas por separado. | [Constructor de imágenes MiniOS](Creating-Custom-MiniOS-Images-es) |
| Inspeccionar, crear, activar y seleccionar `.sb` módulos | **Gestor de módulos de MiniOS** | Solo para sistemas en vivo MiniOS; la composición y activación de módulos en tiempo de ejecución dependen del modelo de `.sb` root en capas. | [Gestor de módulos de MiniOS](Managing-Modules-es) |
| Escribir/leer imágenes de disco, formatear almacenamiento o borrar un dispositivo | **Utilidad de disco** | Utilidad genérica de almacenamiento incluida con MiniOS. La escritura de imágenes sin procesar no realiza un despliegue gestionado como el Instalador de MiniOS. | [Utilidad de disco](Drive-Utility-es) |
| Explorar la documentación instalada sin conexión | **Ayuda de MiniOS** | Visor nativo GTK para un paquete de documentación precompilado; no requiere el sitio web, WebKit ni conexión de red en tiempo de ejecución. | [Documentación de MiniOS](Home-es) |
| Mostrar la introducción localizada para el primer inicio | **Bienvenida de MiniOS** | Página de bienvenida local basada en navegador con Mio, enlaces del proyecto, ayuda, comunidad y sugerencias de soporte. Es contenido introductorio, no un configurador del sistema. | [Inicio rápido](Quick-Start-es) |

<a id="command-line-tools"></a>
## Herramientas de línea de comandos

La mayoría de las herramientas gráficas cuentan con una contraparte pública de línea de comandos o un backend. El manifiesto principal solicita `minios-tools` para cada edición y `minios-image-compose`, `minios-deploy`, `minios-kernel`, y `minios-session` para las variantes que no son mínimas, independientemente de las herramientas gráficas de escritorio. Flux utiliza la variante `minimum` y no solicita por defecto esos cuatro backends complementarios. Verifique los paquetes realmente instalados; las dependencias e imágenes personalizadas pueden añadir herramientas adicionales al manifiesto.

<a id="deployment-and-sessions"></a>
### Despliegue y sesiones

| Tarea | Herramienta | Ámbito | Documentación |
|---|---|---|---|
| Listar discos de destino, previsualizar un plan de despliegue o instalar MiniOS de forma no interactiva | **`minios-deploy`** | Se ejecuta desde una sesión en vivo de MiniOS. La instalación requiere permisos de root y confirmación explícita; el modo nativo, cuando está disponible, crea un escritorio Debian convencional a partir de la imagen seleccionada. | [Despliegue por línea de comandos](MiniOS-Installer-es#command-line-deployment); `man minios-deploy` |
| Crear, activar, guardar, montar, redimensionar, recuperar, cambiar credenciales de cifrado, exportar, importar o eliminar sesiones persistentes | **`minios-session`** | Requiere permisos de root y un sistema en vivo MiniOS con un almacenamiento de persistencia compatible. El guardado respaldado por RAM, los montajes separados y las operaciones específicas del backend están restringidos por capacidades. | [Referencia de comandos de sesión](Sessions-and-Persistence-es#command-reference); `man minios-session` |

<a id="kernels-and-images"></a>
### Kernels e imágenes

| Tarea | Herramienta | Ámbito | Documentación |
|---|---|---|---|
| Listar, empaquetar, activar, inspeccionar o eliminar kernels | **`minios-kernel`** | Requiere permisos de root y una instalación modular en vivo de MiniOS con un root MiniOS escribible. | [`minios-kernel`CLI](Managing-Kernels-es#command-line-reference); `man minios-kernel` |
| Remasterizar un árbol de contenido existente de MiniOS desde scripts o automatización | **`minios-image-compose`** | Opera sobre el contenido de la imagen en vivo de MiniOS y publica una ISO arrancable. | [Composición de imágenes ISO desde la línea de comandos](Creating-Custom-MiniOS-Images-es#composing-minios-iso-images-from-the-command-line); `man minios-image-compose` |

<a id="module-workflows"></a>
### Flujos de trabajo de módulos

| Tarea | Herramienta | Ámbito | Documentación |
|---|---|---|---|
| Inspeccionar módulos y gestionar los conjuntos de módulos activos o para el próximo arranque | **`sb`** | La inspección de módulos también funciona fuera de una sesión MiniOS en ejecución. Las operaciones de ejecución y próximo arranque requieren una disposición de módulos en vivo MiniOS; los cambios requieren permisos de root. | [Inspeccionar y extraer módulos](Managing-Modules-es#inspect-and-extract-modules); [gestionar módulos activos y de próximo arranque](Managing-Modules-es#manage-running-and-next-boot-modules); `man sb` |
| Construir un módulo a partir de paquetes del repositorio o archivos `.deb`locales | **`apt2sb`** | Requiere permisos de root y una sesión en vivo MiniOS compatible. Los paquetes se instalan en un entorno de construcción aislado, no en el root en ejecución. | [Crear un módulo a partir de paquetes](Managing-Modules-es#create-a-module-from-packages); `man apt2sb` |
| Construir un módulo ejecutando un script de instalación | **`script2sb`** | Requiere permisos de root y una sesión en vivo MiniOS compatible. El script se ejecuta de forma no interactiva en un entorno de construcción aislado. | [Crear un módulo desde un script](Managing-Modules-es#create-a-module-from-a-script); `man script2sb` |
| Construir un módulo de forma interactiva en un entorno preparado | **`chroot2sb`** | Requiere permisos de root y una sesión en vivo MiniOS compatible. Úsalo cuando la instalación requiera indicaciones o cambios manuales. | [Crear un módulo de forma interactiva](Managing-Modules-es#create-a-module-interactively); `man chroot2sb` |
| Convertir entre un árbol de directorios y un `.sb`módulo | **`dir2sb`**, **`sb2dir`** | La conversión ordinaria no requiere root y puede ejecutarse fuera de una sesión en vivo. La extracción y el reempaquetado fieles con propietarios originales y archivos especiales requieren permisos de root; los flujos de trabajo gráficos solicitan autenticación de administrador. | [Crear](Managing-Modules-es#create-a-module-from-a-directory) o [extraer](Managing-Modules-es#inspect-and-extract-modules) un módulo; `man dir2sb`, `man sb2dir` |
| Capturar los cambios elegibles de la capa de sesión escribible en un módulo | **`savechanges`** | Requiere permisos de root y una sesión en vivo MiniOS en ejecución con un backend de capa escribible compatible. | [Capturar cambios de la sesión actual](Managing-Modules-es#capture-current-session-changes); `man savechanges` |

<a id="storage-workflows"></a>
### Flujos de trabajo de almacenamiento

| Tarea | Herramienta | Ámbito | Documentación |
|---|---|---|---|
| Leer o escribir imágenes de disco, formatear un dispositivo o borrar almacenamiento | **`driveutility-read`**, **`driveutility-write`**, **`driveutility-format`**, **`driveutility-wipe`** | Operaciones genéricas de disco. El borrado admite métodos de borrado por el controlador, descarte y sobreescritura por el host cuando el dispositivo y las herramientas lo permiten. Las operaciones destructivas normalmente requieren permisos de root. | [Utilidad de disco](Drive-Utility-es); `man driveutility-read`, `man driveutility-write`, `man driveutility-format`, `man driveutility-wipe` |

Para cambios en listas de paquetes fuente, kernels, artefactos de arranque o toda la cadena de módulos, utiliza el sistema de construcción de fuentes en lugar de cualquiera de las herramientas de remasterización de imágenes. Consulta [Compilación de MiniOS](Building-MiniOS-es).
