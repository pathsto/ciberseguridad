# Una falla que se explica y un reintento que no duplica

Caso ficticio. Una aplicación chica en Flask para una cooperativa de vivienda: una página con los arreglos, una API y un agente simulado, sin ningún modelo, que carga uno. Cuando algo falla no explica nada, guarda secretos en el registro y duplica al reintentar. Vos corregís las tres cosas.

Hacen falta Python 3.10 o posterior, un navegador e Internet para instalar Flask una vez. SQLite viene con Python. No hay que usar permisos especiales ni tener una cuenta. El servidor escucha solo en `127.0.0.1`. Los comandos dicen `python3`; en Windows, escribí `py`. Con el entorno activado, `python` en todos los sistemas.

## Los archivos

| Archivo | Qué es |
| --- | --- |
| `inicial/` | La versión de la que partís. No trabajes acá, sino en la copia que deja `preparar`. |
| `laboratorio.py` | Arma tu copia y revisa tu aplicación, tu registro, tus pruebas y tu agente. |

En tu copia, `trabajo`. **Cambiás estos:**

| Archivo | Qué es |
| --- | --- |
| `registro.py` | Escribe el registro. `anotar` guarda de más. |
| `fallas.py`, `templates/falla.html` | Lo que pasa cuando el programa se frena. Falta la función y el mensaje. |
| `app.py` | Las páginas y el comando `crear-base`. Una función falla con un dato. |
| `esquema.sql`, `base.py`, `api.py` | La tabla, la función que guarda y la ruta que carga. Falta la clave. |
| `agente.py` | El programa que carga un arreglo y corta a los 2 segundos. |
| `test_reintento.py`, `casos.txt` | Tus pruebas y tu tabla de los cuatro casos. |

**Estos los usás como vienen:**

| Archivo | Qué es |
| --- | --- |
| `servir.py` | Levanta el servidor. Con `--demora 4`, guarda y tarda en contestar. |
| `buscar.py` | Lee el registro: un renglón por suceso, o uno completo. |
| `filas.py` | Muestra los arreglos que hay en la base. |
| `cuentas.py`, `permisos.py`, `reglas.py` | Quién pide, qué puede hacer y qué datos se aceptan. |
| `prueba.py` | Lo que comparten las pruebas. |
| `requirements.txt` | Flask y sus paquetes, con la versión y los hashes. |

La aplicación trae solo lo que usa esta clase: en las páginas no se carga ni se cambia el estado de un arreglo.

Al usarla aparecen `arreglos.db`, `registro.jsonl`, `token-agente.txt` y, desde la parte 4, `pendiente.json`.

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
python servir.py
```

En Windows, el entorno se crea con `py -m venv .venv` y se activa con `.venv\Scripts\activate`.

El servidor se cierra con Ctrl-C. En otra terminal, en `trabajo` y con el entorno activado:

```sh
python agente.py
python filas.py
python buscar.py
python -m unittest test_reintento
python ../laboratorio.py revisar
```

`python3 laboratorio.py preparar en` deja la tabla y los avisos en inglés.

## Si algo falla

- **`No module named flask`** o «Este Python no tiene Flask»: el entorno no está activado en esa terminal. Activalo otra vez.
- **En Debian o Ubuntu, `ensurepip is not available`** al crear el entorno: falta el paquete de sistema `python3-venv`. Instalarlo pide permisos de administración. Si no los tenés, seguí con las salidas guardadas de la práctica.
- **En Windows, PowerShell no deja correr `activate`**: no hace falta activarlo. Escribí `.venv\Scripts\python` en lugar de `python` en cada comando.
- **`pip` avisa que los paquetes no coinciden con los hashes** (`DO NOT MATCH THE HASHES`): no lo instales de otra manera. Probá en otra red y, si se repite, seguí con las salidas guardadas.
- **El puerto está ocupado**: otro programa usa el 8121, o quedó abierto un servidor anterior. Cerralo.
- **`Ya existe / already exists: arreglos.db`**: `crear-base` no pisa una base. Cerrá el servidor, borrá `arreglos.db` y corrélo otra vez.
- **No recordás la contraseña de `vera`**: no se puede recuperar, porque la base guarda solo su hash. Hacé una base nueva.
- **`agente.py` contesta 401**: el token es de otra base, o el servidor sigue con la anterior. Hacé una base nueva y reiniciá el servidor.
- **`agente.py` dice `Connection refused`**, o en Windows que se denegó la conexión: el servidor no está levantado.
- **`table arreglos has no column named clave_operacion`**: cambiaste `esquema.sql` y seguís con la base de antes. Hacé una base nueva.
- **`agente.py` contesta 422 y dice que la clave ya se usó**: `pendiente.json` quedó de una prueba con otros datos. Miralo y, como son datos inventados, borralo.
- **Sale la página «Internal Server Error», sin tu mensaje**: puede que también falle tu función. Leé el último traceback en la terminal del servidor.
- **Cambiaste el código y todo sigue igual**: cerrá el servidor y volvé a levantarlo.
- **Querés empezar todo de nuevo**: cambiale el nombre a `trabajo` y corré `preparar` otra vez. En la carpeta nueva hay que crear el entorno de nuevo.

## Mantenimiento

`bash probar.sh` necesita Linux o macOS e Internet: arma un entorno en una carpeta temporal, instala lo que dice `requirements.txt` y corre el código que publica la clase, en los dos idiomas. Prueba el revisor con versiones válidas e inválidas y compara las salidas guardadas de la práctica con las de la corrida. `PUERTO=8130 bash probar.sh` cambia el puerto.

Los hashes de `requirements.txt` son los que publica PyPI para los archivos de esas versiones, sin los que son solo para Python 3.9.
