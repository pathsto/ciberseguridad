# Índices · práctica local

Para la clase 11 de Datos y bases de datos. Corre en cualquier computadora con Python 3.9 o más nuevo, sin red, sin instalar nada y con tu usuario común. La consola `sqlite3` es opcional.

```sh
bash preparar.sh     # arma trabajo/pasadas.db y trabajo/respuestas.txt, sin pisar los que haya
bash check.sh        # revisa los diez planes, el índice y las filas; sale con 0 si está todo bien
```

| Orden de `pasadas.py` | Qué hace |
| --- | --- |
| `sql BASE SQL` | corre una consulta y la muestra como la consola de SQLite, también los planes |
| `pasos BASE SQL` | cuenta las instrucciones que ejecuta SQLite por dentro y da el tiempo del medio de cinco corridas, sin mostrar las filas |
| `costo` | arma la tabla sin el índice y con él, tres veces cada una, en una carpeta temporal que borra |
| `semillas` | arma `trabajo/semillas.db`, la base de la parte 5 |

`SQL` es una consulta entre comillas o un archivo `.sql`. Si le das una base que no existe, avisa. La consola `sqlite3`, en cambio, la crea vacía.

| Archivo | Qué trae |
| --- | --- |
| `mini.sql` | las ocho filas de las lecturas 1 y 2. Se corre con `python3 pasadas.py sql :memory: mini.sql` |
| `consultas.sql` y `planes.sql` | las cinco consultas de la práctica, y las mismas con `EXPLAIN QUERY PLAN` |
| `resultado.sql` | la comparación de la lectura 3 |

Para repetir la comparación de la lectura 3, hacela en una copia: `check.sh` espera un solo índice en `pasadas.db`.

```sh
cp trabajo/pasadas.db trabajo/copia.db
python3 pasadas.py sql trabajo/copia.db "CREATE INDEX pasadas_resultado ON pasadas (resultado);"
python3 pasadas.py pasos trabajo/copia.db resultado.sql
```

## Los datos

Son inventados y salen de una semilla fija: 300 000 pasadas de 20 000 pases por 12 molinetes, del 1 de junio al 28 de septiembre de 2026. El molinete M12 manda las suyas al cierre de cada día, así que su `id` no sigue la hora. Los sorteos son parejos; un teleférico de verdad tendría horas pico y pases que se usan mucho más que otros.

`check.sh` calcula los planes esperados con tu propia versión de SQLite: sirve para practicar, no para demostrar quién contestó. Acepta también `before` y `after`.

## Versiones

Los planes se compararon por SCAN y SEARCH con SQLite 3.45.1, 3.51.0 y 3.53.4. Los pasos cambian de una versión a otra y los tiempos, de una máquina a otra.

## Mantenimiento

`bash probar.sh`, con un usuario común, comprueba en una carpeta temporal los datos, los planes, las filas, las bases que `check.sh` tiene que rechazar y las cuentas que cita la clase. No comprueba los tiempos.
