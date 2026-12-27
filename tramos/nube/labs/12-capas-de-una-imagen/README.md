# Qué hay adentro de una imagen

Un caso inventado. Abrís una imagen de contenedor como una pila de archivos tar, encontrás una clave que se creía borrada, completás un programa que aplica las capas y armás la imagen de nuevo. Todo son archivos: no hace falta Docker, una cuenta ni conexión.

Necesitás Python 3.9 o posterior. No se instala nada ni hacen falta permisos especiales. Las pruebas automáticas del repositorio corren en Ubuntu 24.04. No se probó en Windows.

## Los archivos

| Archivo | Qué es |
| --- | --- |
| `sitio/` | El sitio del catálogo de la Red de Bibliotecas Populares Calafate, su Dockerfile y una clave inventada. |
| `recetas/` | Tres Dockerfile que arman el mismo sitio. |
| `faro/imagen.json` | La imagen del caso nuevo, para que el programa la escriba. Mirala en `trabajo/faro`. |
| `curtiembre/imagen.json` | La del informe con errores. |
| `piezas.py` | Lo que ya viene hecho: leer y escribir imágenes, y el constructor chico. Se puede leer. |
| `imagen.py` | Prepara la práctica y abre las imágenes. |
| `revisar.py` | Revisa lo que escribiste. Tiene las respuestas: abrilo después de terminar. |
| `inicial/` | El programa con sus cuatro huecos. |
| `solucion/` | El programa completo, las tablas y el Dockerfile corregido. Para después. |

`python3 imagen.py preparar` crea `trabajo/`, con las imágenes `calafate`, `faro` y `curtiembre`, y con `aplicar.py`, `Dockerfile` (una copia del de `sitio/`, para corregir), `vista.csv`, `recetas.csv` y `faro.csv`. Con `preparar en`, en inglés. `probar.sh` y `probar.py` son para quien mantiene la clase.

## Usarlo

Desde esta carpeta:

```sh
python3 imagen.py preparar
python3 imagen.py seguir calafate
python3 imagen.py capas calafate
python3 imagen.py leer calafate 2 srv/app/config.ini
python3 imagen.py config calafate
python3 revisar.py vista
python3 revisar.py programa
python3 imagen.py ver calafate
python3 imagen.py buscar calafate TEXTO
python3 imagen.py digests calafate
python3 imagen.py alterar
python3 imagen.py armar uno
python3 revisar.py recetas
python3 imagen.py armar corregida
python3 revisar.py corregida
python3 revisar.py faro
python3 revisar.py
```

`ver`, `buscar` y `digests` usan tu programa: antes hay que completarlo. El último comando revisa todo junto. `bash check.sh` hace lo mismo. `alterar` y `armar` vuelven a escribir sus carpetas cada vez. Para empezar de nuevo, cambiale el nombre a `trabajo/`.

## Las tablas

Se separan con coma o con punto y coma. Si un texto lleva comas, va entre comillas dobles.

- **`vista.csv`:** en `se_ve` va `sí` o `no`. Si es sí, en `capa` va el número de la capa de la que sale ese contenido.
- **`recetas.csv`:** en `en_capa` y en `en_configuracion` va `sí` o `no`.
- En esas dos, si previste otra cosa, no la cambies: escribí en `explicacion` qué no viste.
- **`faro.csv`:** `clave_en` lleva el número de cada capa donde ese archivo trae una clave de verdad, o `ninguna`. En la fila `configuracion`, `sí` o `no`. Acá sí se corrige lo que no coincide.

## Lo que entiende el constructor

`armar` lee un Dockerfile corto y escribe la imagen con el formato de OCI. **No es Docker**: imita qué queda en las capas, en las variables y en la historia. Trabaja siempre con los archivos de `sitio/`, y recibe la clave de dos maneras: como `--build-arg CLAVE` y como un secreto con `id=clave`.

| Instrucción | Qué acepta |
| --- | --- |
| `FROM` | Solo `base-catalogo:1`, y una sola vez |
| `COPY` | Archivos de `sitio/`, uno por uno, y su destino. No acepta `.` ni `*` |
| `ARG`, `ENV` | Una por renglón: `ARG CLAVE`, `ENV NOMBRE=valor` |
| `RUN` | Las órdenes de abajo, unidas con `&&`. Antes puede llevar `--mount=type=secret,id=clave`, con `target=` o `env=` si querés |
| `USER`, `CMD` | Como en Docker |

Las órdenes son `bajar-catalogo --clave-en ARCHIVO`, `bajar-catalogo --clave CLAVE`, `rm`, `rm -r` y `cp ORIGEN DESTINO`. Las rutas van completas, desde `/`. Se puede usar `$NOMBRE` y `$(cat ARCHIVO)`. Ante otra cosa contesta «no entiende» y dice en qué renglón: no quiere decir que en Docker esté mal.

En qué se aparta de una imagen de verdad: las capas no están comprimidas, no guarda fechas ni dueños de los archivos, no hay enlaces ni varias arquitecturas, y las marcas con nombre son las únicas que escribe. Si las capas están comprimidas, el digest que el manifiesto anota para cada una es el del archivo comprimido.

`buscar` encuentra un texto tal como lo escribís. No ve una clave comprimida, cifrada o escrita de otra forma. Es para estudiar: no lo uses para dar por limpia una imagen real.

## Si algo falla

| Qué ves | Qué hacer |
| --- | --- |
| `python3: command not found` | Probá con `python` o `py`. Si tampoco, falta instalar Python 3. |
| `can't open file` | No estás en esta carpeta. Entrá con `cd` y repetí. |
| `trabajo/ ya existe` | Ya lo preparaste. Seguí con esos archivos o cambiale el nombre a la carpeta. |
| `No encuentro la imagen` | El mensaje dice cuáles hay. `alterada`, `rehecha`, `uno`, `dos`, `tres` y `corregida` se crean con `alterar` y `armar`. |
| `Falta completar el hueco…` | Queda un `raise NotImplementedError` en `aplicar.py`. |
| `no se puede cargar` | Hay un error de escritura en `aplicar.py`. El mensaje dice en qué renglón. Mirá los dos puntos y los espacios del comienzo. |
| `Tu programa se cortó en el renglón…` | El programa empezó y falló ahí. Lo que sigue es el mensaje de Python. |
| `dictionary changed size during iteration` | Recorré una copia: `for ruta in list(vista)`. |
| `en ese paso no existe…` | El archivo no se copió, ya se borró o no está montado en ese `RUN`. |
| `No puedo leer trabajo/…` | La imagen cambió a mano. Volvé a crearla con `armar` o `alterar`. Si es `calafate`, `faro` o `curtiembre`, cambiale el nombre a `trabajo/`, prepará de nuevo y copiá tus archivos. |

Si no lo resolvés, compará tu archivo con el de `solucion/`: anotá qué renglón cambió y seguí.
