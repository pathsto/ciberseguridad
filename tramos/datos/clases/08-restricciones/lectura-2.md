# Qué frena cada una y qué deja pasar

Para elegir una restricción no alcanza con saber qué frena. Hay que saber también qué deja pasar, porque ahí se cuelan las filas malas.

| Restricción | Qué frena | Qué deja pasar |
| --- | --- | --- |
| `NOT NULL` | que falte el dato | un texto vacío, `''` |
| `CHECK (condición)` | que la condición sea falsa | que no se sepa si se cumple, porque falta el dato |
| `UNIQUE` | un valor que ya está en otra fila | todas las filas donde ese dato falta |
| `PRIMARY KEY` | un valor repetido | depende de la columna: está más abajo |
| `STRICT` | un valor que no es del tipo de la columna | un texto que se convierte sin perder nada: `'90'` entra como 90 |

## Cuando falta el dato

`NULL` quiere decir «no se sabe» o «no hay». No es cero ni un texto vacío. Si comparás algo con `NULL`, la respuesta no es verdadera ni falsa: también es `NULL`.

La tabla de visitas ahora tiene también el día, `dia`. Más abajo está completa.

`CHECK` frena una fila **solo si la condición da falso**. ¿Son «no se sabe» minutos entre 30 y 240? No se sabe. La fila entra:

```text
sqlite> INSERT INTO visita (piano, dia, minutos) VALUES ('P-01', '2027-04-08', NULL);
sqlite> INSERT INTO visita (piano, dia, minutos) VALUES ('P-01', '2027-04-07', -90);
Runtime error: CHECK constraint failed: minutos BETWEEN 30 AND 240 (19)
```

¿Está mal que entre la primera? Depende de la regla. Si Irma anota las visitas antes de hacerlas, la duración todavía no se sabe y la fila es buena. Si las anota después, hay que escribir las dos cosas: `INTEGER NOT NULL CHECK (…)`.

Con `UNIQUE` pasa algo parecido. Irma no quiere dos pianos con el mismo número de serie, pero en algunos está borrado. SQLite toma cada `NULL` como distinto de los demás, así que esta tabla admite muchos pianos sin número de serie y ninguno repetido:

```sql
CREATE TABLE piano (
  codigo   TEXT PRIMARY KEY,
  lugar    TEXT NOT NULL,
  serie    TEXT UNIQUE
) STRICT;
```

No todos los motores de base de datos hacen lo mismo. Si trabajás con otro, probalo antes de confiar.

## La clave primaria tiene un pasado

Una clave primaria identifica a la fila, así que no debería faltar nunca. En SQLite eso depende de cómo está escrita:

- **`TEXT PRIMARY KEY` en una tabla común:** admite `NULL`. Es un error viejo de SQLite, y no lo corrigen para no romper programas que ya dependen de él.
- **`TEXT PRIMARY KEY` en una tabla `STRICT`:** no admite `NULL`. El mensaje dice `NOT NULL constraint failed`, aunque no hayas escrito esas palabras.
- **`INTEGER PRIMARY KEY`:** si falta, la base le pone un número que no está en uso. No da error.

Por eso esta clase usa `STRICT` siempre, y por eso podés cargar una visita sin decir su número. `STRICT` existe desde SQLite 3.37, de noviembre de 2021.

## Una regla sobre varias columnas

Irma no va dos veces el mismo día al mismo piano. Al mismo piano otro día, sí. A otro piano el mismo día, también. Lo que no se repite es el **par**, y se escribe en un renglón aparte, después de las columnas:

```sql
CREATE TABLE visita (
  numero   INTEGER PRIMARY KEY,
  piano    TEXT NOT NULL,
  dia      TEXT NOT NULL,
  minutos  INTEGER CHECK (minutos BETWEEN 30 AND 240),
  UNIQUE (piano, dia)
) STRICT;
```

`UNIQUE` en cada columna por separado sería otra regla: una sola visita por piano en toda la historia y una sola por día.

Un `CHECK` también puede ir aparte y mirar varias columnas **de la misma fila**. Por ejemplo, `CHECK (desde < hasta)`.

Otras dos formas que vas a usar: `<>` quiere decir «distinto de», como en `lugar <> ''`, e `IN` pide que sea uno de una lista, como en `color IN ('negro', 'blanco')`. Los textos van entre comillas simples.

SQLite no tiene un tipo para fechas. Acá van como texto, con el año primero: `'2027-04-06'`. Escritas así, el orden del texto es el orden de los días.

## Completá la que falta

Irma quiere agregar una columna `nota`, del 1 al 10, con la calidad del sonido al terminar. La regla dice: «toda visita lleva su nota». Alguien escribió:

```sql
nota  INTEGER CHECK (nota BETWEEN 1 AND 10)
```

Pensá qué fila rompe la regla y entra igual, y qué palabras faltan. En el chequeo hay un caso parecido.

> **Fuente:** adaptado de los §§3.5 a 3.8 de [CREATE TABLE](https://www.sqlite.org/lang_createtable.html), del §2 de [STRICT Tables](https://www.sqlite.org/stricttables.html), del §5 de [Quirks, Caveats, and Gotchas In SQLite](https://www.sqlite.org/quirks.html) y de [NULL Handling in SQLite](https://www.sqlite.org/nulls.html), del proyecto SQLite, de [dominio público](https://www.sqlite.org/copyright.html). Cambios: traducción, síntesis en la tabla y ejemplos propios. Las salidas son de SQLite 3.51.0.
