# Los arreglos de la cooperativa, en una base

Caso ficticio. Una aplicación chica en Flask para una cooperativa de vivienda: una lista de arreglos y la página de cada uno. Empieza con los datos en una lista de Python. Escribís lo que falta para que salgan de una base SQLite y sigan ahí después de reiniciar.

Hacen falta Python 3.10 o posterior, un navegador e Internet para instalar Flask una vez. SQLite viene con Python. No hay que usar permisos especiales ni tener una cuenta. El servidor escucha solo en `127.0.0.1`. Los comandos dicen `python3`; en Windows, escribí `py`. Con el entorno activado, `python` en todos los sistemas.

## Los archivos

| Archivo | Qué es |
| --- | --- |
| `inicial/` | La versión de la que partís. No trabajes acá, sino en la copia que deja `preparar`. |
| `laboratorio.py` | Arma tu copia y revisa tu aplicación y tu tabla. |

En tu copia, `trabajo`:

| Archivo | Qué es |
| --- | --- |
| `app.py` | La aplicación, con dos rutas que leen de una lista. Las cambiás vos. |
| `base.py` | La conexión y el comando `crear-base`. Le faltan partes. |
| `esquema.sql` | Las tres tablas: `personas`, `arreglos` y `sesiones`. |
| `datos.py` | Personas y arreglos inventados. No hace falta cambiarlo. |
| `templates/`, `static/` | Las dos páginas y la hoja de estilos. |
| `cargar.py` | Guarda en la base lo que hay en `datos.py`. |
| `conexiones.py` | Muestra cómo usa las conexiones tu aplicación. No guarda nada. |
| `cambiar.py` | Cambia el estado de un arreglo desde otra conexión, y espera antes de confirmar. |
| `pedir.py` | Hace un pedido y muestra el código y el HTML que llegó. |
| `casos.txt` | Tu tabla de los cinco casos. |
| `requirements.txt` | Flask y sus paquetes, con la versión y los hashes. |

La base es un archivo, `arreglos.db`, que aparece cuando corrés `crear-base`.

`preparar.sh` y `check.sh` hacen lo mismo que `laboratorio.py preparar` y `laboratorio.py revisar`, para quien usa Bash. `probar.sh` y `mantenimiento.py` son para quien mantiene la clase y resuelven la práctica: no los abras antes de terminar.

## Usarlo

Desde esta carpeta, en Linux o macOS:

```sh
python3 laboratorio.py preparar
cd trabajo
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m flask --app app run --host 127.0.0.1 --port 8061
```

En Windows, el entorno se crea con `py -m venv .venv` y se activa con `.venv\Scripts\activate`.

El servidor se cierra con Ctrl-C. Cuando hayas escrito `conexion()`, en otra terminal, en `trabajo` y con el entorno activado:

```sh
python -m flask --app app crear-base
python cargar.py
python pedir.py GET /arreglos
python ../laboratorio.py revisar
```

`python3 laboratorio.py preparar en` deja la tabla, los comentarios de `base.py` y los avisos en inglés.

## Si algo falla

- **`No module named flask`** o «Este Python no tiene Flask»: el entorno no está activado en esa terminal. Activalo otra vez.
- **En Debian o Ubuntu, `ensurepip is not available`** al crear el entorno: falta el paquete de sistema `python3-venv`. Instalarlo pide permisos de administración. Si no los tenés, seguí con las salidas guardadas de la práctica.
- **En Windows, PowerShell no deja correr `activate`**: no hace falta activarlo. Escribí `.venv\Scripts\python` en lugar de `python` en cada comando.
- **`pip` avisa que los paquetes no coinciden con los hashes** (`DO NOT MATCH THE HASHES`): el archivo que llegó no es uno de los que figuran en la lista. No lo instales de otra manera. Probá en otra red y, si se repite, seguí con las salidas guardadas.
- **`Address already in use`**, o en Windows un error de acceso al puerto: otro programa usa el 8061, o quedó abierto un servidor anterior. Cerralo, o cambiá el número en el comando y agregalo al final de `pedir.py`, por ejemplo `python pedir.py GET /arreglos 8062`.
- **`no such table: arreglos`**: el archivo que se abrió no tiene las tablas. Corré `crear-base` y fijate si la ruta sale de `current_app.config["DATABASE"]`.
- **`table personas already exists`**: las tablas ya estaban. No se perdió nada; es lo que se resuelve en la parte 4.
- **`unable to open database file`** en `cargar.py` o `cambiar.py`: todavía no hay un `arreglos.db`. Corré `crear-base`.
- **`database is locked`**: otro programa dejó un cambio sin confirmar. Mirá si `cambiar.py` sigue esperando un Enter.
- **`Working outside of application context`**: se llamó a `conexion()` al arrancar, fuera de una ruta o de un comando. La llamada va adentro de la función que atiende el pedido.
- **Cambiaste el código y la página sigue igual**: cerrá el servidor y volvé a levantarlo. Con los datos no hace falta.
- **`500 INTERNAL SERVER ERROR`**: tu programa se frenó. La causa está en la terminal del servidor, en la última línea del error.
- **Querés empezar la base de nuevo**: cerrá el servidor, borrá `arreglos.db` y corré `crear-base` y `cargar.py`. Son datos inventados; con datos de verdad, eso no se hace sin una copia.
- **Querés empezar todo de nuevo**: cambiale el nombre a `trabajo` y corré `preparar` otra vez. En la carpeta nueva hay que crear el entorno de nuevo.

## Mantenimiento

`bash probar.sh` necesita Linux o macOS e Internet: arma un entorno en una carpeta temporal, instala lo que dice `requirements.txt` y corre el código que publica la clase, en los dos idiomas. Prueba el revisor con versiones válidas e inválidas y compara las salidas guardadas de la práctica con las de la corrida. Si encuentra `chromedriver`, abre la lista en Chrome, sin ventana; si no, lo avisa y sigue. `PUERTO=8070 bash probar.sh` cambia el puerto.

Los hashes de `requirements.txt` son los que publica PyPI para los archivos de esas versiones, sin los que son solo para Python 3.9.
