# Lo que no se sabe · práctica local

Para la clase 3 de Datos y bases de datos. Corre en tu computadora, sin red y como usuario común. Los casos son ficticios.

**Qué necesitás:** Python 3.9 o más nuevo y la consola `sqlite3`. En Debian, `sudo apt install sqlite3`; macOS suele traerla. En Windows, usá una máquina virtual Linux.

| Archivo | Qué es |
| --- | --- |
| `ejemplo.sql` | La tabla `mediciones` de las lecturas |
| `accesos.sql` | Las tablas `accesos` y `equipo` de las partes 2 y 3 |
| `taller.sql` | Las tablas `llaves` y `responsables` de la parte 4 |
| `preparar.sh` | Arma `trabajo/`, con las tres bases y un archivo para cada consulta |
| `check.sh` y `comprobar.py` | Revisan tus consultas |
| `probar.sh` | Prueba el laboratorio entero, para quien lo mantiene |

```sh
bash preparar.sh                           # arma trabajo/, sin pisar otra
sqlite3 -readonly trabajo/accesos.db       # abre una base, sin poder cambiarla
bash check.sh tres                         # vera.sql, otra.sql y no-se-sabe.sql
bash check.sh revisar                      # revisar.sql
bash check.sh sin-aprobar                  # sin-aprobar.sql
bash check.sh                              # las cinco
```

Ya en la consola, `.mode column` muestra las filas en columnas, `.nullvalue -null-` hace visibles los NULL, `.read trabajo/vera.sql` corre un archivo y `.quit` sale.

**Cómo revisa.** Cada archivo lleva una sola consulta, sin órdenes de la consola. Las cuatro primeras tienen que mostrar la columna `id`; la de `sin-aprobar.sql`, `nombre`. El orden y las otras columnas no importan. `check.sh` corre la consulta sobre los datos de la práctica y sobre sesenta bases con la misma forma y datos al azar, distintos en cada corrida. Por eso una consulta con los números escritos a mano no pasa. Dice cuántas filas faltan o sobran, no cuáles, y sale con 0 solo si está todo bien. Es para practicar, no para probar quién lo escribió: lo que tiene que salir se puede leer en `comprobar.py`.

**Qué no revisa.** La tabla de verdad, la explicación de la parte 3 y la parte 4 entera. Eso lo comparás con la solución.

**Si querés empezar de nuevo,** cambiale el nombre a `trabajo/` y corré `bash preparar.sh`.

**Versiones.** `bash probar.sh` compara valores y no espacios, porque la alineación de `.mode column` cambia entre versiones de SQLite. La primera línea que muestra dice con qué versiones se corrió.
