# Una versión es un nombre

## Lo que no escribiste también corre

Caso ficticio, el mismo de toda la clase. Un taller repara teléfonos. Un programa chico en Python escribe el presupuesto de cada reparación. Empieza así:

```python
from taller_fechas import sumar_habiles
from taller_importes import mostrar
from taller_plantillas import completar
```

Esas tres líneas traen **paquetes**: código que escribió otra persona y que alguien instaló con `pip`, el instalador de Python. Desde ahí corren adentro del programa y con sus mismos permisos. Si el programa puede leer los datos de los clientes, el paquete también.

Un paquete puede traer otros. `taller-plantillas` usa `taller-textos`, que en el programa no se nombra. Es una **dependencia indirecta**. Se instala igual y corre igual.

## Qué dice `==`

El taller anota qué instalar en un archivo, `requirements.txt`:

```text
taller-plantillas==2.3.0
taller-textos==1.0.3
```

`==` **fija** (*pins*) la versión. Es una buena costumbre: sin eso, cada instalación podría traer la versión que haya salido ese día. Pero esas líneas dicen un nombre y un número. No dicen qué código hay adentro.

El número lo escribe quien arma el paquete. Un **wheel**, el formato más común, es un archivo `.whl`: un zip con el código y unos pocos datos. Dos archivos distintos pueden decir los dos `taller-textos`, `1.0.3`.

¿Cuándo puede pasar? pip no busca siempre en el mismo lugar. Puede usar **PyPI**, el índice público, o una copia de los paquetes que tenga una empresa, que se llama **espejo** (*mirror*), o una carpeta. En un espejo o en una carpeta, quien pueda escribir ahí puede reemplazar un archivo y dejarle el mismo nombre. También puede ser un error, sin mala intención.

## La lista que viaja adentro no alcanza

Cada wheel trae un archivo `RECORD`, con el hash de lo que lleva adentro. Un **hash** es una huella corta del contenido: si cambia una letra, cambia la huella.

El formato dice que quien instala tiene que comparar esa lista con el contenido. pip no lo hace: si alguien cambia el código y deja la lista vieja, lo instala igual.

Y si la comparara, tampoco alcanzaría. Quien cambia el código puede rehacer también la lista, que está en el mismo zip. Es como en la clase 2 de Introducción a la seguridad, donde los hashes del cierre se guardaban aparte: **la referencia sirve si quien pudo hacer el cambio no puede escribirla.**

## Un caso resuelto

La referencia tiene que estar de tu lado, en el archivo que se guarda con tu programa:

```text
taller-textos==1.0.3 \
    --hash=sha256:08b3333856d6f26180db822313ed22089dbe4b07c04cd235655cb18350830c5e
```

La barra `\` dice que la línea sigue abajo. Leamos qué pasa cuando pip la usa:

1. Busca un `taller-textos` que diga `1.0.3`.
2. Calcula el hash SHA-256 del archivo entero que encontró.
3. Lo compara con el de tu archivo. Si es otro, corta y no instala nada.

Quien cambie el paquete en el espejo puede rehacer `RECORD`. Pero no se conoce manera de armar otro archivo que tenga este mismo hash. Y si no puede escribir en tu repositorio, tampoco puede corregir tu `requirements.txt`.

En cuanto una línea lleva `--hash`, pip lo exige en todas, también en las indirectas. Si falta una, no instala. Tiene sentido: el paquete sin hash sería la puerta que quedó abierta. La opción `--require-hashes` pide lo mismo aunque el archivo no tenga ninguno, y así avisa si alguien los borró todos.

## Qué no dice un hash

Que coincida quiere decir: **es el mismo archivo que se anotó aquel día**. No dice que sea bueno. Si ese día ya venía con una falla, el hash va a cuidar que siempre instales la falla.

> **Fuente:** el modo de comprobación de hashes, que es para todos o para ninguno, y que un hash que llega del mismo índice no protege de un cambio, adaptados de «Hash-checking Mode» en [Secure installs](https://pip.pypa.io/en/stable/topics/secure-installs/), de los desarrolladores de pip, licencia [MIT](https://github.com/pypa/pip/blob/main/LICENSE.txt). El formato del wheel y `RECORD`, de [Binary distribution format](https://packaging.python.org/en/latest/specifications/binary-distribution-format/), de la Python Packaging User Guide, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/deed.es). Que pip no compara `RECORD` lo muestra la prueba automática del laboratorio, con pip 24.0. Que las dependencias indirectas también cuentan, de «Description» en [A03:2025 Software Supply Chain Failures](https://top10.owasp.org/2025/A03_2025-Software_Supply_Chain_Failures/), de OWASP, [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/deed.es). Cambios: resumen, traducción y ejemplos propios. El caso y los paquetes son inventados.
