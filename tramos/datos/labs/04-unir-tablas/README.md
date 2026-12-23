# Unir dos tablas y controlar el resultado

Tres bases chicas de SQLite y un programa corto en Python que las prepara, corre una consulta y comprueba las tuyas. No abre conexiones, no cambia nada fuera de esta carpeta y no necesita permisos de administrador ni internet. Los casos son ficticios.

Hace falta Python 3.8 o más nuevo. La consola `sqlite3` (3.33 o más nueva) es opcional. Para `preparar.sh` y `check.sh`, además, Bash.

Desde la raíz de tu copia del camino:

```sh
cd tramos/datos/labs/04-unir-tablas
bash preparar.sh
```

`preparar.sh` crea la carpeta `trabajo/`:

- `ejemplo.db`: las tablas de las lecturas 1 y 2, para el error plantado;
- `agrupacion.db`: las de las partes 2, 3 y 4 de la práctica;
- `accesos.db`: las de la parte 5;
- cinco archivos `.sql`, uno por consulta. El comentario del principio dice qué filas y qué columnas se piden.

Para correr una consulta, con la consola o con Python:

```sh
sqlite3 -readonly -box -nullvalue NULL trabajo/agrupacion.db < trabajo/1-con-socio.sql
python3 uniones.py correr trabajo/agrupacion.db trabajo/1-con-socio.sql
```

Las dos abren la base solo para leer.

Para comprobar las cinco:

```sh
bash check.sh
```

- **`bien`**: la consulta trae las filas pedidas con tus tablas y con otras que el programa inventa en cada corrida. No importan el orden de las filas ni los nombres de las columnas. Puede no ser la misma consulta que la de la solución.
- **`MAL`**: dice cuántas filas faltan y cuántas sobran, o por qué SQLite no la pudo correr. El programa sale con 1.
- **«No existe…»**: falta correr `preparar.sh`. Sale con 2.

`check.sh` no revisa las partes 4 y 5 ni sabe si entendiste por qué una fila falta.

Si no tenés Bash, corré `python3 uniones.py preparar` y `python3 uniones.py comprobar`. En Windows el comando puede ser `py` en lugar de `python3`.

Para empezar de nuevo, mové `trabajo/` a otro lugar y corré `preparar.sh` otra vez.

## Mantenimiento

`bash probar.sh` resuelve la práctica en una carpeta temporal, comprueba las cantidades de filas que dice la clase, prueba los errores más comunes de a uno y, si está `sqlite3`, compara su salida con la de la clase. No toca `trabajo/`.
