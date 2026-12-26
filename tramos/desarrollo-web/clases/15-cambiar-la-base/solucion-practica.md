# Una resolución de referencia

Hay muchas soluciones correctas. Compará qué queda en la base, no los renglones. Las salidas son de la prueba del laboratorio, corrida en el CI el 26 de diciembre de 2026 con Python 3.12.3, Flask 3.1.3 y SQLite 3.45.1.

## 1. Leer y preparar

- La frase: «If a NOT NULL constraint is specified, then the column must have a default value other than NULL». Si la columna es `NOT NULL`, tiene que tener un valor por defecto que no sea `NULL`.
- Las dos tablas son la vieja y la nueva, y durante un momento la vieja ya se borró y la nueva todavía no tiene su nombre. Sin transacción, un corte ahí deja una base sin la tabla que busca la aplicación.
- **a** entra: puede faltar, y las filas viejas quedan en `NULL`. **b** no: la columna no puede tener `UNIQUE`. **d** no, en una tabla con filas: el valor por defecto no puede ser `CURRENT_TIMESTAMP`. **c** no agrega ninguna columna; cambia una regla que ya está, y va por los pasos de «Making Other Kinds Of Table Schema Changes». Para **b** hay otro camino que también vale: sumar la columna sin `UNIQUE` y crear después un índice único.
- SQLite no hace nada con `user_version`. Lo guarda para la aplicación.

## 2. Predecir y escribir la migración

- `prioridad TEXT`: entra, y las 300 filas quedan en `NULL`.
- `prioridad TEXT NOT NULL`: no entra. `Cannot add a NOT NULL column with default value NULL`.
- La misma, con la tabla vacía: entra sin ningún aviso. No hay ninguna fila que quede en falta. Quien prueba en una base recién creada no se entera, así que la prueba tiene que tener filas.
- La instrucción del paso 4 es la que está en `migrar.py`, acá abajo. Con ella, `UPDATE arreglos SET prioridad = 'urgente' WHERE id = 1` se frena: `CHECK constraint failed`. Sin el `CHECK`, ese `UPDATE` pasa.

`migrar.py`, completo, con el cambio de `copiar` que se hace en la parte 3:

```python
"""Migración 1: agrega la prioridad a los arreglos.

    python3 migrar.py arreglos.db
"""
import sqlite3
import sys
from datetime import datetime
from pathlib import Path

NUEVA = 1


def leer_version(con):
    return con.execute("PRAGMA user_version").fetchone()[0]


def copiar(con, ruta):
    """Copia la base en un archivo nuevo, al lado de ella, y devuelve su nombre."""
    momento = datetime.now().strftime("%Y%m%d-%H%M%S")
    destino = Path(ruta).with_name(f"antes-de-1-{momento}.db")
    con.execute("VACUUM INTO ?", (str(destino),))
    return destino.name


def migrar(ruta):
    # Con isolation_level=None, Python no abre ninguna transacción por su cuenta.
    con = sqlite3.connect(ruta, isolation_level=None)
    try:
        if leer_version(con) >= NUEVA:
            print("Nada que hacer: la base ya está en la versión", leer_version(con))
            return
        print("Copia:", copiar(con, ruta))
        con.execute("BEGIN")
        try:
            con.execute(
                "ALTER TABLE arreglos ADD COLUMN prioridad TEXT NOT NULL DEFAULT 'normal'"
                " CHECK (prioridad IN ('alta', 'normal', 'baja'))"
            )
            con.execute(f"PRAGMA user_version = {NUEVA}")
            con.execute("COMMIT")
        except Exception:
            con.execute("ROLLBACK")
            raise
        print("Migrada a la versión", NUEVA)
    finally:
        con.close()


if __name__ == "__main__":
    if len(sys.argv) != 2 or not Path(sys.argv[1]).is_file():
        sys.exit("Decime qué base, por ejemplo: python3 migrar.py arreglos.db")
    migrar(sys.argv[1])
```

- El número no puede ir con `?`: SQLite no acepta parámetros en esa instrucción. Es una constante del programa, no un dato que llega de afuera.
- También vale subir el número antes del `ALTER`, numerar las copias en lugar de fecharlas, o crear una tabla nueva y pasarle las filas, si conserva todas las reglas.
- Con el `raise`, el programa termina en error y quien lo corrió se entera.

## 3. Cortar, reintentar y repetir

- Después del corte, 300 filas, ninguna columna `prioridad` y versión 0. El `ALTER` ya había corrido, y se deshizo porque nadie llegó al `COMMIT`.
- La corrida siguiente falla con `output file already exists`. La copia se hizo **antes** de la transacción, así que el corte no la deshizo, y `VACUUM INTO` no escribe sobre un archivo con datos. Es un error bueno: la base sigue como estaba.
- Con otro nombre, migra: 300 filas, las 300 en `normal`, versión 1.
- La siguiente no hace nada. Había tres archivos `.db`, la base y dos copias, y sigue habiendo tres: el número se mira antes de copiar.

| Cuenta | Observado |
| --- | --- |
| 1. Filas antes | 300 |
| 2. ¿Quedó la columna? | no |
| 3. Versión después del corte | 0 |
| 4. Filas después | 300 |
| 5. Prioridad de las viejas | normal |
| 6. Copias nuevas de la corrida siguiente | 0 |
| 7. Cargados después, sin copia | 5 |
| 8. Con otro estado en la copia | 2 |

**Lo que esto no demuestra:** qué pasa si se corta la luz mientras se escribe la copia. El corte del laboratorio llega después, y mata un programa, no la computadora.

## 4. El código viejo y el nuevo

| Código | Base | `GET /arreglos` | `POST /arreglos` | Prioridad guardada |
| --- | --- | --- | --- | --- |
| viejo | vieja | 200 | 303 | No hay columna |
| viejo | nueva | 200 | 303 | `normal` |
| nuevo | vieja | 500 | 500 | No se guardó nada |
| nuevo | nueva | 200 | 303 | `alta` |

- Los dos 500 son distintos: la lista da `no such column: prioridad`, y la carga, `table arreglos has no column named prioridad`.
- El `INSERT` viejo nombra sus columnas: `INSERT INTO arreglos (titulo, detalle, …)`. Escrito como `INSERT INTO arreglos VALUES (…)`, con los ocho valores de antes, se rompería: la tabla tiene nueve.
- **El orden:** cerrar la aplicación, migrar, comparar las cuentas, poner en marcha el código nuevo.
  - Si no se cierra, lo que se cargue entre la copia y el cambio no está en la copia.
  - Si el código nuevo va antes de migrar, da 500 hasta que la migración termine.
  - Si las cuentas se comparan con la aplicación abierta, una diferencia puede ser un arreglo recién cargado.
  - El código nuevo puede ir más tarde: el viejo se lleva bien con la base migrada. Por eso vale también migrar un día, reabrir con el viejo y cambiar el código otro día.

**Lo que esto no demuestra:** que se lleven bien en todo lo demás. Se probaron dos rutas; la aplicación completa tiene más, y cada consulta puede tener el mismo problema.

## 5. El camino de vuelta

- La copia es **la del intento que terminó bien**, la última. La primera es de antes del corte: si entre un intento y otro se hubiera usado la aplicación, le faltaría eso.
- Los que no están en la copia son cinco, del 301 al 305. La segunda consulta puede ser esta:

  ```sh
  python3 consultar.py arreglos.db --copia NOMBRE-DE-LA-COPIA.db "SELECT a.id, c.estado, a.estado FROM arreglos AS a JOIN copia.arreglos AS c ON c.id = a.id WHERE a.estado <> c.estado"
  ```

  ```text
  id | estado | estado
  4 | nuevo | cerrado
  7 | en_curso | cerrado
  ```

- Las consultas no muestran las **prioridades** que alguien puso: tres arreglos viejos pasaron a `alta`, y la copia no tiene esa columna. Un cambio en el título o en el detalle tampoco aparecería, porque la segunda mira solo el estado.
- `vuelta.db` da `ok`, versión 0 y 300 filas. Necesita el código viejo: con el nuevo, la tabla de la parte 4 dice 500.

Un plan posible:

> 1. Si falla la página nueva y los datos están bien, cerramos y volvemos al código viejo con la base migrada. No se pierde ningún arreglo. Las prioridades siguen guardadas, pero no se ven.
> 2. Si la migración dañó los datos y no se pueden corregir de otra manera, volvemos a la última copia, en un archivo nuevo, con el código viejo.
> 3. Con lo de hoy, eso pierde 5 arreglos cargados, 2 cambios de estado y 3 prioridades.
> 4. La base migrada se guarda aparte, sin tocar. De ahí se vuelven a cargar los 5 y los 2.
> 5. Antes de abrir contamos las filas y probamos la lista y una carga.
> 6. Volver a la copia sirve los primeros días. Más adelante conviene otra migración que corrija hacia adelante, porque cada día suma cosas para rescatar.

## 6. La encuadernación

1. **Falsa.** `with con` no abre una transacción, y acá no hay ningún `INSERT` ni `UPDATE` que haga que Python la abra. El `ALTER` queda guardado solo: la columna está y la versión sigue en 3.
2. **Falsa.** La versión dice 3, así que lo intenta otra vez y se frena: `duplicate column name: tapa`.
3. **Cierta.** Lo decide `DEFAULT 'sin elegir'`.
4. **Cierta.** El `SELECT` nombra cuatro columnas, y las cuatro siguen ahí.
5. **Falsa.** El `INSERT` no nombra las columnas: `table trabajos has 5 columns but 4 values were supplied`.
6. **Cierta.** El `return` está antes del `VACUUM INTO`.

**Los cambios.** En la migración, abrir la transacción a mano:

```python
def migrar(ruta):
    con = sqlite3.connect(ruta, isolation_level=None)
    if con.execute("PRAGMA user_version").fetchone()[0] >= 4:
        return
    momento = datetime.now().strftime("%Y%m%d-%H%M%S")
    con.execute("VACUUM INTO ?", (str(Path(ruta).with_name(f"antes-de-4-{momento}.db")),))
    con.execute("BEGIN")
    try:
        con.execute("ALTER TABLE trabajos ADD COLUMN tapa TEXT NOT NULL DEFAULT 'sin elegir'")
        con.execute("PRAGMA user_version = 4")
        con.execute("COMMIT")
    except Exception:
        con.execute("ROLLBACK")
        raise
```

Vale también dejar el `with con:` y agregar `con.execute("BEGIN")` como primera línea de adentro: ahí sí hay una transacción abierta para confirmar o deshacer. En el programa viejo:

```python
con.execute("INSERT INTO trabajos (titulo, paginas, entregar_el) VALUES (?, ?, ?)", (titulo, paginas, entregar_el))
```

**El orden.** Con los arreglos se podía migrar y reabrir con el código viejo. Acá, no: el viejo muestra la lista y falla al cargar. Hay dos caminos buenos. Uno, corregir primero ese `INSERT`, que anda con las dos bases, y después seguir como con los arreglos. Otro, no tocar el viejo, y tener la aplicación cerrada desde antes de migrar hasta que el nuevo esté en marcha. El primero deja además un código al que se puede volver.

**El jueves.** No. Los datos están bien; lo que falla es la página. Volver a la copia pierde los 9 trabajos y las tapas ya elegidas, y no arregla nada: con esa base, el programa nuevo ni siquiera muestra la lista. Alcanza con corregir la página o volver al programa viejo ya corregido, con la base como está.

> **Fuente:** las frases citadas, de [ALTER TABLE](https://www.sqlite.org/lang_altertable.html), del proyecto SQLite, de dominio público. El código y los casos son propios, y se corrieron en la prueba del laboratorio.
