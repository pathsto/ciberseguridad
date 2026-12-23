# Cambiar datos y comparar con la original · práctica local

Para la clase 6 de Datos y bases de datos. Caso ficticio: la utilería y los títeres de una compañía, y las radios de un museo. Todo pasa en archivos de tu computadora: no hay servidor, ni red, ni cuentas, ni `sudo`.

Necesitás Python 3.9 o más nuevo y la consola `sqlite3`, versión 3.35 o más nueva, que es la que sumó `RETURNING`. Fijate con `sqlite3 --version`.

## Qué hay

| Archivo | Qué hace |
| --- | --- |
| `preparar.sh` | Arma `trabajo/` con las bases y `cuentas.txt`. No pisa una carpeta empezada. |
| `comparar.sql` | Compara la copia abierta con la original. Se corre desde la consola, con `.read comparar.sql`. |
| `titeres.py copiar ORIGEN DESTINO` | Copia una base que nadie tiene abierta. No pisa archivos. |
| `check.sh pedidos` | Dice qué fila de `trabajo/copia.db` o qué número de `trabajo/cuentas.txt` revisar. |
| `check.sh caso` | Lo mismo con `trabajo/caso-corregido.db`, la parte 5. |
| `datos/` | Las tablas, en SQL. |

`probar.sh` es para quien mantiene la clase y resuelve la práctica: no lo abras antes de terminar.

| Base de `trabajo/` | Para qué | ¿Se cambia? |
| --- | --- | --- |
| `ejemplo.db` | La utilería de las lecturas y del error plantado | Mejor una copia |
| `original.db` | Los títeres, como al principio | No: solo lectura |
| `copia.db` | Los títeres, para cumplir los cinco pedidos | Sí |
| `caso-antes.db` y `caso-despues.db` | Las radios, antes y después de los cambios del informe | No: solo lectura |

## Usarlo

Desde esta carpeta:

```sh
bash preparar.sh
sqlite3 trabajo/copia.db
```

Ya en la consola:

```text
.mode column
.nullvalue NULL
SELECT * FROM titeres;
.read comparar.sql
.quit
```

La primera orden alinea las columnas y la segunda escribe `NULL` donde no hay valor. Hay que darlas cada vez que abrís la consola.

## Si algo falla

- **No tengo `sqlite3`.** En Debian y Ubuntu está en el paquete `sqlite3`. macOS lo trae. Para Windows, hay un `.zip` con `sqlite3.exe` en [sqlite.org/download.html](https://www.sqlite.org/download.html).
- **No puedo instalar nada.** Python 3.12 y los más nuevos traen una consola simple: `python3 -m sqlite3 trabajo/copia.db`. Muestra cada fila entre paréntesis, sin los nombres de las columnas, y escribe `None` por NULL. No entiende `.mode`, `.nullvalue` ni `.read`: pegá las tres instrucciones de `comparar.sql`, de a una. Mirá que su versión de SQLite, que dice al abrir, sea 3.35 o más nueva.
- **No tengo Bash.** Usá `python3 titeres.py preparar`, `python3 titeres.py revisar pedidos` y `python3 titeres.py revisar caso`. En Windows, el comando puede llamarse `py`.
- **`no such table`.** La consola abrió un archivo que no existía y creó uno vacío. Salí, borrá ese archivo vacío y revisá la ruta.
- **`database original is already in use`.** Una comparación quedó a medias. Corré `DETACH original;` y repetila.
- **`attempt to write a readonly database`.** Estás cambiando una de las bases de solo lectura. Salí y abrí la copia.
- **`database is locked`.** Hay otra consola con un cambio sin terminar. Cerrala.
- **Quiero empezar de nuevo.** Cambiale el nombre a `trabajo/` y prepará otra vez.

## Mantenimiento

`bash probar.sh` trabaja en una carpeta temporal: corre los ejemplos de las lecturas, resuelve los cinco pedidos y el caso del museo, y comprueba que `check.sh` rechace cambios equivocados. Las filas y las cuentas esperadas están guardadas como huellas en `titeres.py`: alcanzan para comparar y evitan leer la respuesta sin querer, no la esconden de quien la busque.
