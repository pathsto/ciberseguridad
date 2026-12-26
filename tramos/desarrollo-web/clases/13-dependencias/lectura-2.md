# El mismo archivo, otra vez

## Tres pasos, tres problemas distintos

El comedor quiere que la computadora de la cocina y la de la oficina tengan lo mismo. La lista de lo que hay que instalar va en un archivo de texto, que por costumbre se llama `requirements.txt`. Se puede hacer cada vez más estricto:

| Paso | Qué resuelve | Qué sigue sin resolver |
| --- | --- | --- |
| Fijar **todas** las versiones con `==` | Que una instalación de mañana traiga una versión nueva sin aviso | Que el archivo que llega sea el mismo: pip confía en el índice |
| Sumar el **hash** de cada archivo | Que llegue un archivo distinto con el mismo nombre y versión | Que el índice no responda, o que no haya internet |
| Guardar los paquetes en una **carpeta** | Instalar sin conexión | Que sirva en otro sistema: hay paquetes con un archivo para cada uno |

Esa carpeta guarda los archivos que pip bajó, para instalarlos de nuevo. No es lo mismo que copiar un entorno ya instalado: un entorno tiene rutas de su propia computadora y no está hecho para mudarse.

Un **hash** es un número calculado con el contenido de un archivo. Con SHA-256, el algoritmo que pip usa si no se le dice otro, son 64 cifras y letras. Si cambia un solo byte, el resultado es otro. Una lista fijada y con hashes se ve así:

```text
Jinja2==3.1.6 \
    --hash=sha256:85ece4451f492d0c13c5dd7c13a64681a86afae63a5f347908daf103ce6d2f67
MarkupSafe==3.0.4 \
    --hash=sha256:8e124f974786f831d6043728e38296969d3579db8896fe004682f5758e613581
```

La barra `\` dice que la línea sigue abajo. Al instalar, pip calcula el hash de cada archivo que recibe y lo compara con el anotado.

## Todo o nada

Con un solo `--hash` en la lista, pip entra en modo de comprobación de hashes (*hash-checking mode*) y se lo exige **a todos**, también a las dependencias que la lista no nombra. La documentación explica la razón: por el único paquete sin hash se podría colar otro código, así que una lista a medias se parece más a un error que a una protección. Desde pip 26.2 hay una opción para apagar esa exigencia; en esta clase no se usa.

pip es estricto también con la versión: en ese modo, cada paquete tiene que estar fijado, con `==` o con la dirección de un archivo.

## Un paquete, varios archivos

Jinja2 está escrito en Python y publica un archivo que sirve en todos los sistemas. MarkupSafe trae una parte compilada: tiene un archivo para cada combinación de sistema y versión de Python. Por eso puede haber **varios `--hash` para el mismo paquete**, y alcanza con que coincida uno. Si la lista tiene solo el de Linux, en Windows pip va a frenar, aunque nadie haya tocado nada.

## Lo que el hash asegura y lo que no

- **Asegura** que el archivo es, byte por byte, el mismo del que se calculó ese hash.
- **No asegura** que el paquete sea bueno. Un paquete con una falla, o hecho con mala intención, también tiene su hash.
- **No dice quién calculó el hash ni sobre qué archivo.** Si el archivo ya venía cambiado cuando lo anotaste, después va a coincidir siempre. Por eso conviene compararlo con el que publica el índice, y desconfiar de copiar el que pip muestra en un error: es el del archivo que acaba de recibir.

Hay otro límite, menos conocido. **pip comprueba lo que va a instalar, no lo que ya está instalado.** Si el entorno tiene esa versión, contesta `Requirement already satisfied` y no mira el hash. Para que la comprobación cuente, se instala en un entorno vacío.

## Para completar

Una biblioteca prepara su lista. Pensá qué va en cada `…`. La primera razón está escrita.

1. La lista nombra solo los paquetes que el programa importa, con `==`. No alcanza, porque las dependencias transitivas quedan sin fijar y cada instalación puede traer otras.
2. Le agregan el hash a uno de los siete paquetes. Al instalar en un entorno vacío, pip … porque …
3. Alguien prueba la lista en su computadora de siempre, que ya tiene esas versiones, y no hay errores. Eso … que los hashes coincidan, porque …

> **Fuente:** los tres pasos y qué resuelve cada uno, adaptado de [Repeatable Installs](https://pip.pypa.io/en/stable/topics/repeatable-installs/); el modo de comprobación, por qué exige todos los hashes y los varios por paquete, de «Hash-checking Mode», «Additional restrictions» y «Multiple hashes per package», en [Secure installs](https://pip.pypa.io/en/stable/topics/secure-installs/), los dos de Python Packaging Authority, [MIT](https://github.com/pypa/pip/blob/main/LICENSE.txt). Cambios: traducción, resumen y ejemplos propios. Los hashes son los que publica PyPI para el archivo de Jinja2 y para el de MarkupSafe en Linux x86-64 con Python 3.12. Qué pasa en Windows, con un hash de menos y con lo ya instalado se comprobó en la prueba del laboratorio, con pip 24.0.
