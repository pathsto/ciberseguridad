# Una pila de archivos tar (8 min)

Una **imagen** (*image*) es el paquete del que sale un contenedor: los archivos que va a ver el programa y los datos para arrancarlo. Parece un disco. Por dentro son archivos comunes, y se pueden abrir sin arrancar nada.

## Las piezas

El formato abierto de las imágenes se llama OCI, por la Open Container Initiative. Guardada en una carpeta, una imagen tiene esto:

| Pieza | Qué es |
| --- | --- |
| `index.json` | El índice. Lleva una etiqueta, como `web:5`, y dice cuál es el manifiesto |
| **Manifiesto** (*manifest*) | Un JSON que nombra la configuración y las capas, en orden |
| **Configuración** (*config*) | Otro JSON: qué programa arranca, con qué variables, y la historia de cómo se armó |
| **Capas** (*layers*) | Archivos tar. Un tar junta muchos archivos en uno, sin cambiarlos |

También hay un archivo chico, `oci-layout`, con la versión del formato.

Cada capa guarda **solo la diferencia** con las de abajo: lo que se agregó, lo que cambió y lo que se borró. Para saber qué ve el programa, se aplican en orden, desde la primera.

## Cómo se borra en una pila

Una capa no puede cambiar a otra: la de abajo ya está cerrada. Para borrar, deja una marca, que en inglés se llama **whiteout**. Es un archivo vacío con un nombre especial:

| Marca | Qué tapa de las capas de abajo |
| --- | --- |
| `.wh.` y un nombre, como `.wh.a.txt` | Ese archivo de esa carpeta. Si el nombre es de una carpeta, todo lo que tiene adentro |
| `.wh..wh..opq`, la marca opaca | Todo lo que había en la carpeta donde está |

Tres reglas más:

- Una marca actúa sobre las capas **de abajo**. No toca lo que trae su propia capa, aunque en el tar figure antes.
- La marca tampoco se ve al final.
- Si una capa trae un archivo que ya existía, el nuevo **reemplaza** al anterior en lo que se ve.

En los tres casos, el archivo de abajo sigue entero en su tar.

## Un caso resuelto

**Caso ficticio.** Una relojería tiene una imagen de tres capas:

| Capa 1 | Capa 2 | Capa 3 |
| --- | --- | --- |
| `app/precios.txt` | `app/precios.txt` | `app/.wh.fotos` |
| `app/fotos/a.png` | `app/proveedor.clave` | `app/.wh.proveedor.clave` |
| `app/fotos-viejas/b.png` | | `app/fotos/c.png` |

1. **`precios.txt`:** se ve el de la capa 2. El de la 1 quedó abajo.
2. **`fotos/`:** la marca tapa `a.png`. `c.png` viene en la misma capa que la marca, así que se ve.
3. **`fotos-viejas/b.png`:** se ve. La marca dice `fotos`, no «lo que empieza con fotos».
4. **`proveedor.clave`:** no se ve. Quien arranque el contenedor no la encuentra.

Al final se ven tres archivos. Ahora la otra pregunta: **¿quién puede leer `proveedor.clave`?** Cualquiera que tenga la imagen. Abre el tar de la capa 2 y ahí está, entera. «No se ve» y «no está» son dos cosas distintas.

Antes del chequeo, tapá las tablas y decí qué hace cada marca, y qué no toca.

> **Fuentes:** las piezas, las marcas y sus reglas, adaptadas de [Image Layer Filesystem Changeset](https://github.com/opencontainers/image-spec/blob/v1.1.1/layer.md), [Image Manifest](https://github.com/opencontainers/image-spec/blob/v1.1.1/manifest.md), [Image Configuration](https://github.com/opencontainers/image-spec/blob/v1.1.1/config.md) e [Image Layout](https://github.com/opencontainers/image-spec/blob/v1.1.1/image-layout.md), de la Open Container Initiative, versión 1.1.1, en inglés, [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0). Cambios: traducción, resumen y ejemplos propios. Que cualquiera con acceso a la imagen puede leer lo que se metió en ella está en el §3.1.4 de la [SP 800-190](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-190.pdf) del NIST, en inglés, de dominio público en Estados Unidos. La relojería es inventada.
