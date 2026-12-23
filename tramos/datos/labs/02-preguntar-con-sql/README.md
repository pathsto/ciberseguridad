# Preguntarle a una base con SQL

Una base de SQLite con dos tablas de un caso ficticio, el funicular de un cerro, y un verificador para cuatro consultas. No abre conexiones y no necesita permisos de administrador ni internet.

Hacen falta Python 3.7 o más nuevo, Bash para `preparar.sh` y `check.sh`, y la consola `sqlite3`.

Desde la raíz de tu copia del camino:

```sh
cd tramos/datos/labs/02-preguntar-con-sql
bash preparar.sh
sqlite3 -header -column trabajo/funicular.db
```

`preparar.sh` crea la carpeta `trabajo/` con la base, `funicular.db`, y un archivo para cada pedido, de `p1.sql` a `p4.sql`. Las tablas son `avisos`, la de las lecturas, y `equipos`, la de la práctica. Se arman con `funicular.sql`, que podés leer.

Para salir de la consola, `.quit`. Para correr una consulta guardada en un archivo:

```sh
sqlite3 -header -column trabajo/funicular.db < trabajo/p1.sql
```

Para comprobar las cuatro:

```sh
bash check.sh
```

- **`bien`**: la consulta cumple el pedido con los doce equipos y con una tabla de 96 filas. Puede no ser igual a la de la solución.
- **`MAL`, con los doce equipos**: dice si sobran o faltan filas y muestra una.
- **`MAL`, bien con los doce y mal con la tabla grande**: la condición acertó por los datos que había. La fila de ejemplo muestra dónde falla.
- **`SQLite contestó`**: no entendió la consulta, o hay más de una en el archivo.
- **`No pude leer`**: falta el archivo. Corré `preparar.sh`.

Sale con 0 si las cuatro cumplen, con 1 si alguna no y con 2 si no pudo leer un archivo.

Que las cuatro cumplan no dice nada de si los datos de la tabla están al día.

Sin la consola, con Python 3.12 o más nuevo: `python3 -m sqlite3 trabajo/funicular.db "SELECT id, nombre FROM equipos;"`. Sin Bash, creá la carpeta `trabajo/` y los cuatro archivos con un editor, y corré `python3 comprobar.py`. La base se arma, desde la consola, abriendo `sqlite3 trabajo/funicular.db` y escribiendo `.read funicular.sql`. En Windows el comando puede ser `py` en lugar de `python3`.

Para empezar de nuevo, mové `trabajo/` a otro lugar y corré `preparar.sh` otra vez.

## Mantenimiento

`bash probar.sh` resuelve la práctica en una carpeta temporal, prueba que se acepten varias consultas válidas y que cada error se detecte. También corre todas las consultas que la clase muestra con su salida, en español y en inglés, y compara. No toca `trabajo/`.
