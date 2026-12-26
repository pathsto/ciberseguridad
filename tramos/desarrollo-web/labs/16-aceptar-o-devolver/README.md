# Aceptar o devolver un cambio · práctica local

Para la clase 16 de Desarrollo de software y web. Caso ficticio: la aplicación de una cooperativa de vivienda, que guarda los arreglos que piden sus habitantes. Revisás cuatro propuestas de cambio y después hacés uno tuyo.

Hacen falta Git, Python 3.10 o posterior, un navegador e internet para instalar Flask una vez. Después, todo corre en tu máquina, y el servidor escucha solo en `127.0.0.1`. No hay que usar permisos especiales ni tener una cuenta. Los comandos dicen `python3`; en Windows, escribí `py`. Con el entorno activado, `python` en todos los sistemas.

## Los archivos

| Archivo | Qué es |
| --- | --- |
| `inicial/` | La aplicación de la que partís. No trabajes acá, sino en la copia que deja `preparar`. |
| `propuestas/` | Los cuatro parches, con lo que se pidió en cada uno. |
| `laboratorio.py` | Arma tu copia y revisa tus decisiones y tu cambio. |

En tu copia, `trabajo`, que es un repositorio de Git nuevo:

| Archivo | Qué es |
| --- | --- |
| `app.py` | Las rutas y el control que corre antes de cada pedido. |
| `permisos.py`, `sesiones.py`, `reglas.py` | Quién puede hacer qué, quién pide y qué datos se aceptan. |
| `base.py`, `esquema.sql`, `migrar.py` | La conexión y las consultas, las tablas como nacieron y los cambios que vinieron después. |
| `test_arreglos.py`, `apoyo.py` | Las pruebas que ya hay y lo que usan todas. |
| `README.md` | Cómo se pone en marcha. Es lo que seguís en la carpeta limpia. |
| `decisiones.txt` | Tu tabla. Git la ignora. |
| `propuestas/`, `copias/` | Los parches y las copias donde los aplicás. Git las ignora. |

`preparar.sh` y `check.sh` hacen lo mismo que `laboratorio.py preparar` y `laboratorio.py revisar`, para quien usa Bash. `sondas.py`, `probar.sh` y `mantenimiento.py` resuelven la práctica: no los abras antes de terminar.

Para que se lea en una sentada, esta versión no trae la API, el agente simulado ni la clave por operación.

## Usarlo

Desde esta carpeta, en Linux o macOS:

```sh
python3 laboratorio.py preparar
cd trabajo
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m unittest
```

En Windows, el entorno se crea con `py -m venv .venv` y se activa con `.venv\Scripts\activate`. Después, en `trabajo`:

```sh
python ../laboratorio.py revisar propuestas
python ../laboratorio.py revisar cambio
```

`python3 laboratorio.py preparar en` deja la tabla y los avisos en inglés. La aplicación es la misma, con sus páginas en español.

## Qué mira `revisar`

**Con las propuestas**, para cada una:

- Aplica el parche en una carpeta temporal, le hace pedidos y compara lo que pasa con tu decisión. No hay una lista de respuestas guardada.
- Si volvió, que la línea que copiaste esté en el parche, y que en `copias/` haya una versión corregida que cumple lo pedido, conserva lo prometido y pasa todas sus pruebas.
- Si volvió porque algo quedó mal, que `test_revision.py` falle con la propuesta como llegó y pase con tu corrección.

**Con tu cambio**, desde un clon de tus commits:

- No queda nada sin guardar, no entraron la base ni el entorno, y hay al menos tres commits en tu rama.
- La base se crea, y una base anterior con datos se migra sin perder ni inventar nada.
- La aplicación cumple las cinco reglas.
- Tus pruebas pasan, y alguna falla con cada una de estas cuatro fallas: que no se anote la fecha, que una fecha vieja cambie, que quede al reabrir y que cierre quien no puede.

No mira si elegiste la mejor línea, si cada commit tiene un solo motivo, ni si lo hiciste sin ayuda.

## Si algo falla

- **`No module named flask`** o «Este Python no tiene Flask»: el entorno no está activado en esa terminal. Activalo otra vez.
- **En Debian o Ubuntu, `ensurepip is not available`** al crear el entorno: falta el paquete de sistema `python3-venv`, que pide permisos de administración. Si no los tenés, seguí con las salidas guardadas de la práctica.
- **En Windows, PowerShell no deja correr `activate`**: no hace falta activarlo. Escribí `.venv\Scripts\python` en lugar de `python`.
- **`pip` avisa que los paquetes no coinciden con los hashes** (`DO NOT MATCH THE HASHES`): el archivo que llegó no es uno de los de la lista. No lo instales de otra manera. Probá en otra red y, si se repite, seguí con las salidas guardadas.
- **`No module named dateutil`**: estás corriendo la propuesta `b` con tu entorno. Ese paquete lo pide ella; la práctica dice cómo correrla aparte, si querés.
- **`destination path 'copias/a' already exists`**: ya hay una copia. Para empezarla de nuevo, borrá esa carpeta y repetí los dos comandos.
- **`patch does not apply`**: esa copia ya tiene el parche, o cambiaste alguna de esas líneas en `trabajo`. Las copias se arman con lo que hay en tus commits: revisá las propuestas antes de empezar tu cambio.
- **`duplicate column name: cerrado_en`**: la columna está en `esquema.sql` y también en la migración. Va solo en la migración.
- **`no such column: cerrado_en`**: a esa base le falta la migración. Corré `python -m flask --app app migrar`.
- **`migrar` dice que no hay nada que hacer y falta la columna**: aplicaste el paso 2 y después lo cambiaste. Un paso aplicado no vuelve a correr. En la práctica, volvé a la copia que dejó: borrá `arreglos.db` y poné la copia con ese nombre.
- **Perdiste las contraseñas, o borraste `arreglos.db`**: corré `crear-base` otra vez, con la base borrada. Si para la parte 5 necesitás una base de antes del cambio, corré `crear-base` adentro de `copias/a` y copiá su `arreglos.db` a `trabajo`.
- **`Address already in use`**, o en Windows un error de acceso al puerto: otro programa usa el 8066, o quedó abierto un servidor. Cerralo, o cambiá el número en el comando y en la dirección.
- **«hay cambios sin guardar en un commit»**: `git status` dice cuáles. Si es un archivo de notas, llamalo `notas.txt`, que Git ignora.
- **Cambiaste el código y la página sigue igual**: cerrá el servidor y volvé a levantarlo.
- **Querés empezar todo de nuevo**: cambiale el nombre a `trabajo` y corré `preparar` otra vez. En la carpeta nueva hay que crear el entorno de nuevo.

## Mantenimiento

`bash probar.sh` necesita Linux o macOS, Git e internet: arma un entorno en una carpeta temporal, instala lo que dice `requirements.txt` y corre el código que publica la clase, en los dos idiomas. Prueba el revisor con versiones válidas e inválidas y compara las salidas publicadas con las de la corrida. `PUERTO=8070 bash probar.sh` cambia el puerto.

Los hashes de `requirements.txt`, y los dos paquetes que suma la propuesta `b`, son los que publica PyPI para los archivos de esas versiones.
