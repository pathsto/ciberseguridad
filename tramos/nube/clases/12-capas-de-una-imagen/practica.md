# Abrir, encontrar y rehacer (160 min)

La práctica suma 160 minutos en seis partes. **Se puede cortar después de la 3 y seguir otro día.** Todo queda en `trabajo/`.

**Ayuda permitida: documentación** en las partes 1, 3, 4 y 5: las lecturas, el README del laboratorio, la documentación de Python y las páginas enlazadas. Sirve para buscar cómo se usa algo, no para que te den el resultado. En las partes 2 y 6, **sin ayuda**: tus notas, las dos tablas de la lectura 1, esta consigna y los archivos. Todo es gratis y sin cuenta. Solo la parte 1 y la descarga usan internet.

Necesitás Python 3.9 o posterior. No hace falta Docker. **Si un paso falla, no sigas con el siguiente:** anotá el comando y el mensaje, y mirá «Si algo falla» en el README.

**Todos los casos y las claves son inventados.** Las imágenes las escribe un programa de la clase con el formato de OCI; no salieron de Docker. Abrí solo imágenes tuyas o que tengas permiso para revisar.

## 1. Dos páginas (20 min)

Están en inglés.

1. En [la especificación de capas de OCI](https://github.com/opencontainers/image-spec/blob/v1.1.1/layer.md), leé «Applying Changesets» y «Whiteouts», con «Opaque Whiteout».
   - ¿Qué se hace si la capa trae un archivo que ya existía?
   - ¿Sobre qué capas actúa una marca?
   - Si la marca opaca está al final del tar, ¿cuándo se aplica?
2. En [la de descriptores](https://github.com/opencontainers/image-spec/blob/v1.1.1/descriptor.md), leé «Digests» hasta el final de «Verification».
   - ¿Qué condición pone para poder comprobar un contenido que viene de un lugar inseguro?
   - ¿Qué conviene mirar antes de calcular el digest?

Copiá la frase corta en la que te apoyás. Si una página no abre, seguí con la otra y las lecturas, y anotá cuál faltó.

**Para retomar:** guardá las respuestas.

## 2. Abrir la imagen (30 min)

La **Red de Bibliotecas Populares Calafate**, inventada, publica su catálogo en un sitio que corre en un contenedor. Su imagen, `catalogo-web:2027-05`, se publicó el 3 de mayo de 2027 en un lugar de donde la bajan otras bibliotecas. Para armarla hace falta una clave: con ella se pide el catálogo a un servidor. Nahuel Ortiz, que se ocupa de los sistemas, copió la clave, la usó y la borró. Dice que en la imagen no está.

1. Conseguí el laboratorio, si no lo tenés: [descargá el repositorio en un .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) y descomprimilo. Abrí la terminal y entrá en su carpeta:

   ```sh
   cd ciberseguridad-main/tramos/nube/labs/12-capas-de-una-imagen
   python3 imagen.py preparar
   ```

   Crea `trabajo/`, con la imagen en `trabajo/calafate/`. En Windows, el comando puede ser `py` en lugar de `python3`; no lo probamos ahí.
2. **Seguí la cadena a mano.** Con tu editor, abrí `trabajo/calafate/index.json` y buscá el digest del manifiesto. El archivo con ese nombre, sin `sha256:`, está en `trabajo/calafate/blobs/sha256/`. Abrilo: ahí están la configuración y las cuatro capas, en orden.
3. Copiá el digest de la **segunda** capa y mirá qué trae, con el listado de `tarfile`. Cambiá `DIGEST` por las 64 letras y números:

   ```sh
   python3 -m tarfile -l trabajo/calafate/blobs/sha256/DIGEST
   ```

4. Ahora las cuatro juntas. El programa de la clase usa el mismo `tarfile`, y no muestra las carpetas:

   ```sh
   python3 imagen.py capas calafate
   ```

5. **En papel**, aplicá las capas de la 1 a la 4. Después completá `trabajo/vista.csv`: en `se_ve` va `sí` o `no`; si se ve, en `capa` va el número de la capa de la que sale ese contenido. `explicacion` queda vacía por ahora.
6. Compará:

   ```sh
   python3 revisar.py vista
   ```

   Donde difiera, no cambies tu predicción: escribí en `explicacion` qué no viste, y volvé a correrlo.
7. Nahuel dice que la clave no está. Buscala en su capa:

   ```sh
   python3 imagen.py leer calafate 2 srv/app/catalogo.clave
   ```

   Escribí en dos oraciones en qué tiene razón y en qué no.

**Para retomar:** guardá la tabla y el digest del manifiesto. Lo vas a usar en la parte 4.

## 3. El programa (45 min)

Una imagen de verdad puede tener miles de archivos. Abrí `trabajo/aplicar.py`. Tiene cuatro huecos: cada uno dice `raise NotImplementedError`, y ese renglón se reemplaza por tu código.

| Hueco | Función | Qué tiene que hacer |
| --- | --- | --- |
| 1 | `digest(datos)` | Devolver `sha256:` y el SHA-256 de esos bytes, en hexadecimal |
| 2 | `tapar(vista, marca)` | Sacar de `vista` lo que tapa esa marca. No devuelve nada: cambia el diccionario |
| 3 | `aplicar(capas)` | Adentro del `for`: primero las marcas de esa capa, después sus archivos |
| 4 | `buscar(capas, texto)` | Sumar a `hallados` un par `(numero, ruta)` por cada archivo que contiene el texto |

Lo que necesitás saber:

- `vista` es un diccionario. La clave es la ruta que se ve, como `srv/app/a.txt`, y el valor, el número de la capa de la que sale.
- `capas` es una lista. Cada capa es un diccionario: la ruta y su contenido, en bytes. Las marcas están entre las rutas.
- `partir("srv/app/.wh.a.txt")` da `("srv/app/", ".wh.a.txt")`. La carpeta viene con su barra. Arriba de todo es `""`.
- `es_marca(ruta)` dice si el nombre empieza con `.wh.`. `MARCA` es `".wh."` y `OPACA` es `".wh..wh..opq"`.
- `hashlib.sha256(datos).hexdigest()` da el hash en hexadecimal.
- Para sacar cosas de un diccionario mientras lo recorrés, recorré una copia: `for ruta in list(vista)`.
- `texto in contenido` funciona con bytes.

En este laboratorio nunca una carpeta reemplaza a un archivo con su mismo nombre, ni al revés, y no hay enlaces.

Completá de a uno. Mientras falte alguno, el programa avisa cuál:

```sh
python3 revisar.py programa
```

Lo prueba con veinticinco casos chicos. Si una falla te frena más de 15 minutos, escribí en castellano qué hace falta en ese hueco y volvé al código.

Con los cuatro completos, compará con tu tabla y buscá la clave:

```sh
python3 imagen.py ver calafate
python3 imagen.py buscar calafate clave-inventada-calafate-7Q2M9X
```

Después, rompelo a propósito: en `tapar`, hacé que saque todo lo que **empieza con** el nombre borrado, sin pedir la barra. **Predecí** qué archivo de `calafate` va a desaparecer, y volvé a correr `ver`. Dejalo como estaba.

**Para retomar:** guardá `trabajo/`. **Podés cortar acá.**

## 4. Una letra (20 min)

1. Tu función `digest` vuelve a calcular cada nombre:

   ```sh
   python3 imagen.py digests calafate
   ```

   «Dice» es el digest escrito en la pieza que la nombra: el índice o el manifiesto. «Da» es el que calculó tu función.
2. Este comando crea dos copias con **una sola letra** cambiada en la capa 3. En `alterada` no se toca nada más. En `rehecha`, además, se vuelven a escribir los digests, la configuración, el manifiesto y el índice:

   ```sh
   python3 imagen.py alterar
   ```

   **Predecí** qué va a dar distinto en cada una. Recién entonces:

   ```sh
   python3 imagen.py digests alterada
   python3 imagen.py digests rehecha
   ```

3. Compará `python3 imagen.py seguir calafate` con `python3 imagen.py seguir rehecha`. ¿Qué digests cambiaron y cuáles no? ¿Por qué cambió el de la configuración, si nadie cambió el programa que arranca? Mirá `rootfs` en su JSON.
4. Otra biblioteca recibe `rehecha`. ¿Qué dice su etiqueta? ¿Con qué dato puede darse cuenta de que no es la que publicó Calafate? ¿De dónde lo tiene que sacar?
5. Escribí en una oración qué promete `catalogo-web:2027-05` y qué promete su digest.

**Para retomar:** guardá las respuestas.

## 5. Tres recetas y una imagen nueva (30 min)

En `recetas/` hay tres Dockerfile que arman el mismo sitio: `uno`, `dos` y `tres`. `bajar-catalogo` es un programa inventado: usa la clave y escribe `indice.json`, sin guardar la clave en él.

1. **Antes de armar nada**, leelos y completá `trabajo/recetas.csv`: ¿la clave queda en una capa?, ¿queda en la configuración? Va `sí` o `no` en cada una.
2. La clase trae un constructor chico, que imita lo que Docker deja. Recibe la clave como si hubieras escrito `docker build --build-arg CLAVE=… --secret id=clave,src=catalogo.clave .` Armá las tres y buscá:

   ```sh
   python3 imagen.py armar uno
   python3 imagen.py buscar uno clave-inventada-calafate-7Q2M9X
   ```

   Repetí con `dos` y con `tres`. Mirá `python3 imagen.py config dos`. Después corré `python3 revisar.py recetas`. Si una predicción difiere, dejala y explicá en su columna.
3. `trabajo/Dockerfile` es el de Nahuel. Cambialo para que la clave no quede en ningún lado y el sitio siga entero: `servidor.py`, `config.ini`, `leeme.txt`, `indice.json` y el `CMD`. En el README está lo que entiende el constructor. **Predecí** qué va a decir la búsqueda, y:

   ```sh
   python3 imagen.py armar corregida
   python3 imagen.py buscar corregida clave-inventada-calafate-7Q2M9X
   python3 revisar.py corregida
   ```

   Hay más de una manera. Si la tuya pasa y es distinta de la solución, vale.
4. Compará `seguir calafate` con `seguir corregida`: la etiqueta y el digest del manifiesto.
5. **La imagen vieja ya se publicó.** Si se corta la clave, el sitio sigue andando con el índice que ya trae; lo que no se puede es armar uno nuevo. Escribí la nota para Celia Brizuela, que coordina, en seis renglones como mucho: qué se encontró y dónde, qué se hace primero y por qué, qué sigue, y qué no se sabe. No escribas la clave.

**Para retomar:** guardá `trabajo/` y la nota.

## 6. El faro (15 min)

**Sin ayuda.** Caso ficticio. Un faro que se visita da turnos con un programa en un contenedor. Va a compartir la imagen `turnos-faro:7` con otro faro y te pide mirarla antes. Nadie te dice si hay una clave, ni cuántas.

```sh
python3 imagen.py capas faro
python3 imagen.py config faro
```

Con `python3 imagen.py leer faro CAPA RUTA` abrís un archivo de una capa. **No corras `ver` todavía.**

1. Completá `trabajo/faro.csv`. `se_ve` y `capa`, como antes. En `clave_en` va el número de cada capa donde ese archivo trae **una clave de verdad**, o `ninguna`. Un ejemplo para completar no es una clave. En la fila `configuracion`, solo `clave_en`, con `sí` o `no`.
2. Escribí qué le contestás al faro: si se puede compartir así, qué cambiarías y si hay que retirar algo. La imagen no salió de su oficina.
3. Recién entonces compará:

   ```sh
   python3 revisar.py faro
   python3 imagen.py ver faro
   python3 revisar.py
   ```

   En esta tabla, si algo no coincide, corregilo y anotá en `explicacion` qué te confundió. El último comando revisa todo menos tus respuestas en papel: eso lo comparás con la solución.

**Para retomar:** guardá todo antes de abrir la solución.

## Si tenés Docker

Es optativo, y esta parte no la probamos. Con una imagen tuya, `docker image save -o mia.tar NOMBRE` la guarda en un tar. Descomprimilo en una carpeta vacía y seguí la misma cadena. Según la versión, vas a ver `index.json` y `blobs/`, o un `manifest.json` con la lista de capas. Las capas pueden venir comprimidas. `docker history --no-trunc NOMBRE` muestra la historia.
