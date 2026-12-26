# Cambiar la base de los arreglos sin perder lo que hay

Caso ficticio. Una cooperativa de vivienda anota en una aplicación los arreglos que hay que hacer, y la base ya tiene 300. Escribís la migración que les agrega una prioridad, la cortás a la mitad, la reintentás y contás qué se pierde si hay que volver a la copia.

Hace falta Python 3.10 o posterior. SQLite viene con Python. Para la parte 4 se instala Flask, una vez y por Internet. No hay que usar permisos especiales ni tener una cuenta, y no se levanta ningún servidor. Los comandos dicen `python3`; en Windows, escribí `py`. Con el entorno activado, `python` en todos los sistemas.

## Los archivos

| Archivo | Qué es |
| --- | --- |
| `inicial/` | La versión de la que partís. No trabajes acá, sino en la copia que deja `preparar`. |
| `laboratorio.py` | Arma tu copia y revisa tu migración y tu tabla de cuentas. |

En tu copia, `trabajo`:

| Archivo | Qué es |
| --- | --- |
| `migrar.py` | La migración. Le falta la función principal: la escribís vos. |
| `esquema.sql`, `crear.py` | Las tablas en la versión 0, y el programa que crea `arreglos.db` con 300 arreglos inventados. |
| `consultar.py` | Corre SQL sobre una copia en memoria. No cambia ningún archivo. |
| `cortar.py` | Corre tu migración y mata el proceso entre sus dos cambios. |
| `app_vieja.py`, `app_nueva.py`, `templates/` | La aplicación antes y después de la prioridad, recortada a dos rutas. |
| `probar_codigo.py` | Prueba los dos códigos con las dos bases, sin servidor y sobre copias. |
| `despues.py` | Hace lo que hizo la gente en los días siguientes a la migración. |
| `cuentas.txt` | Tu tabla de lo previsto y lo observado. |
| `requirements.txt` | Flask y sus paquetes, con la versión y los hashes. |

Las tablas `sesiones` y `tokens` y la columna `clave_operacion` son de otras partes de la aplicación. Acá no se usan, y la migración las tiene que dejar como están.

`preparar.sh` y `check.sh` hacen lo mismo que `laboratorio.py preparar` y `laboratorio.py revisar`, para quien usa Bash. `probar.sh` y `mantenimiento.py` son para quien mantiene la clase y resuelven la práctica: no los abras antes de terminar.

## Usarlo

Desde esta carpeta:

```sh
python3 laboratorio.py preparar
cd trabajo
python3 crear.py arreglos.db
python3 consultar.py arreglos.db "PRAGMA user_version"
```

Cuando hayas escrito `migrar.py`, sin salir de `trabajo`:

```sh
python3 cortar.py arreglos.db
python3 migrar.py arreglos.db
python3 ../laboratorio.py revisar
```

`python3 laboratorio.py preparar en` deja la tabla, los comentarios de `migrar.py` y los avisos en inglés.

## Si algo falla

- **`arreglos.db ya existe`**: `crear.py` no pisa una base. Si querés empezar de nuevo, borrá `arreglos.db`, su `-journal` si quedó y las copias `antes-de-1*.db`. Son datos inventados; con datos de verdad, eso no se hace.
- **`output file already exists`**: ya hay una copia con ese nombre. Es lo que se resuelve en la parte 3. Si aparece al correr `cortar.py`, quedó una copia de un intento anterior: borrala y repetí.
- **`duplicate column name: prioridad`**: la columna está y el número no. Un intento anterior dejó la mitad. Mirá quién abre tu transacción, creá la base otra vez y repetí el corte.
- **`cannot VACUUM from within a transaction`**: la copia quedó después del `BEGIN`. Va antes.
- **`cannot start a transaction within a transaction`**: hay un `BEGIN` de más, o falta cerrar el anterior.
- **`migrar.py terminó y no hubo corte`**: la base ya estaba migrada, o tu migración no hace los dos cambios por separado.
- **`database is locked`**: otro programa tiene la base abierta con un cambio sin confirmar. Cerralo y repetí.
- **`unable to open database file`** en `consultar.py`: no hay un archivo con ese nombre en la carpeta.
- **`Primero la base en la versión 0`** en `probar_codigo.py`: el orden es la copia y después la migrada.
- **`No module named 'flask'`**: el entorno no está activado en esa terminal. Activalo otra vez.
- **En Debian o Ubuntu, `ensurepip is not available`** al crear el entorno: falta el paquete de sistema `python3-venv`. Instalarlo pide permisos de administración. Si no los tenés, seguí la parte 4 con las salidas guardadas de la práctica.
- **En Windows, PowerShell no deja correr `activate`**: no hace falta activarlo. Escribí `.venv\Scripts\python` en lugar de `python`.
- **`pip` avisa que los paquetes no coinciden con los hashes** (`DO NOT MATCH THE HASHES`): el archivo que llegó no es uno de los que figuran en la lista. No lo instales de otra manera. Probá en otra red y, si se repite, seguí con las salidas guardadas.
- **`Esto ya pasó: no lo repito`** en `despues.py`: ya lo corriste. Seguí con las consultas.
- **Querés empezar todo de nuevo**: cambiale el nombre a `trabajo` y corré `preparar` otra vez.

## Mantenimiento

`bash probar.sh` necesita Linux o macOS e Internet: arma un entorno en una carpeta temporal, instala lo que dice `requirements.txt` y corre el código que publica la clase, en los dos idiomas. Prueba el revisor con versiones válidas e inválidas y compara las salidas guardadas de la práctica con las de la corrida; de la fecha y la hora de cada copia compara solo la forma.

Los hashes de `requirements.txt` son los que publica PyPI para los archivos de esas versiones, sin los que son solo para Python 3.9.
