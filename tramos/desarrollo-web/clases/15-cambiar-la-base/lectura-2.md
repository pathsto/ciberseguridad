# Todo o nada, con su número y su copia

## Dos cambios que son uno solo

La migración de los sobres tiene dos cambios: agregar la columna y subir el número. ¿Qué pasa si la computadora se apaga entre uno y otro?

Una **transacción** es un grupo de cambios que se guardan todos o ninguno: `BEGIN` la abre, `COMMIT` la confirma y `ROLLBACK` la deshace. En SQLite entran ahí también `ALTER TABLE` y `user_version`. Mirá la diferencia:

| Se corta después de | Sin transacción | Con transacción |
| --- | --- | --- |
| la copia | Sin columna, versión 0 | Sin columna, versión 0 |
| el `ALTER` | **Con columna, versión 0** | Sin columna, versión 0 |
| el `PRAGMA` | Con columna, versión 1 | Sin columna, versión 0 |
| el `COMMIT` | | Con columna, versión 1 |

La fila en negrita es la que duele. La base dice que falta migrar, así que la próxima corrida lo intenta y se frena: `duplicate column name: origen`. Y se va a frenar siempre, hasta que alguien la arregle a mano. Con la transacción hay solo dos finales posibles, y desde los dos se puede volver a correr.

## Python no abre la transacción por vos

Este código parece correcto:

```python
con = sqlite3.connect("semillas.db")
with con:
    con.execute("ALTER TABLE sobres ADD COLUMN origen TEXT NOT NULL DEFAULT 'sin dato'")
    con.execute("PRAGMA user_version = 1")
```

No protege nada. `with con:` confirma o deshace la transacción **que esté abierta**; no abre ninguna. Y el módulo `sqlite3`, tal como viene hoy, abre una por su cuenta solo antes de `INSERT`, `UPDATE`, `DELETE` o `REPLACE`. Acá no hay ninguno, así que el `ALTER` queda guardado apenas termina.

La salida es escribirla vos. Con `isolation_level=None`, Python no abre transacciones por su cuenta, y `con.execute("BEGIN")` abre la tuya. Cuidado también con `executescript`: antes de empezar, confirma lo que estaba pendiente.

## La copia va antes

La transacción cubre un corte. No cubre una migración que termina bien e hizo algo que no querías. Para eso está la copia:

```sql
VACUUM INTO 'antes-de-1.db';
```

Crea un archivo nuevo con todo lo confirmado, en un momento coherente. Tiene tres condiciones:

- **Va antes del `BEGIN`.** Dentro de una transacción, SQLite contesta `cannot VACUUM from within a transaction`.
- **El archivo tiene que ser nuevo.** Si ya existe y tiene datos, contesta `output file already exists` y no lo toca. Una migración que se corta y se reintenta necesita **otro nombre en cada intento**, por ejemplo con la fecha y la hora.
- **Tiene que haber terminado.** Si se corta la luz mientras copia, ese archivo puede quedar incompleto.

Queda un hueco: lo que alguien cargue entre la copia y el `BEGIN` no está en la copia. Por eso se cierra la aplicación antes de migrar.

## Para completar

Pensá qué va en cada `…` y por qué. `nombre_nuevo` devuelve un nombre que no se usó. La primera razón está escrita.

```python
def migrar(ruta):
    con = sqlite3.connect(ruta, isolation_level=None)
    if con.execute("PRAGMA user_version").fetchone()[0] >= …:
        return
    con.execute("VACUUM INTO ?", (nombre_nuevo(ruta),))
    con.execute("…")
    try:
        con.execute("ALTER TABLE sobres ADD COLUMN origen TEXT NOT NULL DEFAULT 'sin dato'")
        con.execute("PRAGMA user_version = 1")
        con.execute("COMMIT")
    except Exception:
        con.execute("…")
        raise
```

1. En el primer hueco va `1`: es el número que deja esta migración, así que una base que ya lo tiene no la necesita.
2. En el segundo va … Está después de la copia porque …
3. En el tercero va … Y el `raise` de abajo hace falta porque, sin él, quien corre el programa …

> **Fuente:** `VACUUM INTO`, que pide un archivo nuevo o vacío y que un corte puede dejarlo incompleto, de «VACUUM with an INTO clause», en [VACUUM](https://www.sqlite.org/lang_vacuum.html), del proyecto SQLite, de dominio público; cambios: traducción, resumen y ejemplos propios. Cuándo abre una transacción el módulo de Python, qué hacen `with` y `executescript`, de la [documentación de sqlite3](https://docs.python.org/es/3/library/sqlite3.html), de Python Software Foundation, que solo se enlaza; avisa que ese modo va a cambiar en una versión futura. En la 3.15 sigue como se cuenta acá. Cuando cambie, Python va a abrir la transacción solo, y el programa de «Para completar» se va a frenar en `VACUUM INTO` con `cannot VACUUM from within a transaction`. La tabla de cortes, el ejemplo con `with` y los mensajes se comprobaron en la prueba del laboratorio.
