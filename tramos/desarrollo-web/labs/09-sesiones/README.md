# Entrar y salir de los arreglos

Caso ficticio. Una aplicación chica en Flask para una cooperativa de vivienda: una lista de arreglos y la página de cada uno, guardadas en SQLite. Empieza contestándole a cualquiera. Escribís las cuentas, la entrada, la salida y tres pruebas.

Hacen falta Python 3.10 o posterior, un navegador e Internet para instalar Flask una vez. SQLite viene con Python. No hay que usar permisos especiales ni tener una cuenta en ningún sitio. El servidor escucha solo en `127.0.0.1`. Los comandos dicen `python3`; en Windows, escribí `py`. Con el entorno activado, `python` en todos los sistemas.

**Usá contraseñas inventadas para esta práctica**, que no uses en otro lado. Los tokens y las cuentas son de tu propia máquina: no pruebes esto en aplicaciones de otras personas.

## Los archivos

| Archivo | Qué es |
| --- | --- |
| `inicial/` | La versión de la que partís. No trabajes acá, sino en la copia que deja `preparar`. |
| `laboratorio.py` | Arma tu copia y revisa tu aplicación, tus pruebas y tu tabla. |

En tu copia, `trabajo`:

| Archivo | Qué es |
| --- | --- |
| `app.py` | La aplicación. Le faltan `POST /entrar` y `POST /salir`, y preguntar quién es. |
| `cuentas.py` | El comando `crear-cuenta`, sin terminar, y `comprobar`, que ya anda. |
| `sesiones.py` | Le faltan `abrir`, `quien` y `cerrar`. |
| `test_sesiones.py` | Dos pruebas hechas y tres para escribir. |
| `casos.txt` | Tu tabla de los nueve casos. |
| `base.py`, `esquema.sql` | La conexión, el comando `crear-base` y las tres tablas. No hace falta cambiarlos. |
| `templates/`, `static/` | Las páginas y la hoja de estilos. |
| `cargar.py` | Guarda tres arreglos de ejemplo. |
| `mirar.py` | Muestra las cuentas y las sesiones de tu base. Con `vencer`, pone todas las sesiones en el pasado. |
| `pedir.py` | Hace un pedido y muestra el código, las cabeceras y la página. No guarda cookies. |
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
python -m flask --app app crear-base
```

En Windows, el entorno se crea con `py -m venv .venv` y se activa con `.venv\Scripts\activate`.

Cuando hayas terminado `crear-cuenta`:

```sh
python -m flask --app app crear-cuenta rsolis "Renata Solís"
python cargar.py
python -m flask --app app run --host 127.0.0.1 --port 8091
```

El servidor se cierra con Ctrl-C. En otra terminal, en `trabajo` y con el entorno activado:

```sh
python pedir.py POST /entrar rsolis
python mirar.py
python -m unittest -v test_sesiones
python ../laboratorio.py revisar
```

`python3 laboratorio.py preparar en` deja la tabla, los comentarios y los avisos del revisor en inglés. Las páginas de la aplicación siguen en español.

## Si algo falla

- **`No module named flask`** o «Este Python no tiene Flask»: el entorno no está activado en esa terminal. Activalo otra vez.
- **En Debian o Ubuntu, `ensurepip is not available`** al crear el entorno: falta el paquete de sistema `python3-venv`. Instalarlo pide permisos de administración. Si no los tenés, seguí con las salidas guardadas de la práctica.
- **En Windows, PowerShell no deja correr `activate`**: no hace falta activarlo. Escribí `.venv\Scripts\python` en lugar de `python` en cada comando.
- **`pip` avisa que los paquetes no coinciden con los hashes** (`DO NOT MATCH THE HASHES`): el archivo que llegó no es uno de los que figuran en la lista. No lo instales de otra manera. Probá en otra red y, si se repite, seguí con las salidas guardadas.
- **`module 'hashlib' has no attribute 'scrypt'`**: ese Python se armó sin scrypt. Usá otro, por ejemplo el de python.org. Si no podés, en `crear_cuenta` y en `DE_NADIE` pasale `method="pbkdf2"` a `generate_password_hash`.
- **`NotImplementedError`**: falta escribir la función que nombra el mensaje.
- **`Address already in use`**, o en Windows un error de acceso al puerto: otro programa usa el 8091, o quedó abierto un servidor anterior. Cerralo, o cambiá el número en el comando y agregá `--puerto 8092` al final de `pedir.py`.
- **`no such table`**: falta correr `crear-base` en esa carpeta.
- **Escribís la contraseña y no se ve nada**: es así. Escribila y apretá Enter.
- **Entrás con la contraseña correcta y contesta 422**: puede haber quedado mal escrita al crear la cuenta. Creá otra cuenta y probá con esa.
- **Entrás, y la lista te manda otra vez a `/entrar`**: mirá con `mirar.py` si quedó una fila. Si no hay ninguna, `abrir` no confirmó el cambio. Si hay, compará qué busca `quien` con lo que guardó `abrir`, y mirá si la cookie se llama `sesion`.
- **Salís, y el mismo token sigue entrando**: mirá si la fila sigue ahí. Puede faltar confirmar el `DELETE`.
- **Cambiaste el código y todo sigue igual**: cerrá el servidor y volvé a levantarlo.
- **`500 INTERNAL SERVER ERROR`**: tu programa se frenó. La causa está en la terminal del servidor, en la última línea del error.
- **Las pruebas fallan todas en `Set-Cookie`**: entrar no funcionó. Probá primero `POST /entrar` con `pedir.py`.
- **Querés empezar la base de nuevo**: cerrá el servidor, borrá `arreglos.db` y corré otra vez `crear-base`, `crear-cuenta` y `cargar.py`. Son datos inventados; con datos de verdad, eso no se hace sin una copia.
- **Querés empezar todo de nuevo**: cambiale el nombre a `trabajo` y corré `preparar` otra vez. En la carpeta nueva hay que crear el entorno de nuevo.

## Mantenimiento

`bash probar.sh` necesita Linux o macOS e Internet: arma un entorno en una carpeta temporal, instala lo que dice `requirements.txt` y corre el código que publica la clase, en los dos idiomas. Prueba el revisor con versiones válidas e inválidas y compara las salidas guardadas de la práctica con las de la corrida. Si encuentra `chromedriver`, entra y sale en Chrome, sin ventana; si no, lo avisa y sigue. `PUERTO=8095 bash probar.sh` cambia el puerto.

Los hashes de `requirements.txt` son los que publica PyPI para los archivos de esas versiones, sin los que son solo para Python 3.9.
