# Cortar un traslado por la mitad

La práctica suma 155 minutos en cinco partes. Podés cortar al terminar cualquiera: la nota «Para retomar» dice qué guardar para seguir otro día.

**Ayuda permitida: documentación** en las partes 1 a 4: los textos de la clase, el README del laboratorio y las páginas enlazadas. Sirve para buscar cómo se escribe algo, no para que te den el resultado. En la parte 5, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

**Qué necesitás:** Python 3.8 o posterior y una consola de SQLite, que puede ser `sqlite3` o, desde Python 3.12, `python3 -m sqlite3`. Sirve cualquier computadora. En Windows, donde dice `python3` probá con `py`. Todo pasa en archivos de tu máquina, con datos inventados.

**Si algo falla, no sigas con el paso siguiente.** Anotá el comando y el mensaje, y mirá «Si algo falla» en el README. `python3 taller.py nueva` vuelve la base al comienzo cuando quieras y no toca tu programa.

## 1. Lo que dicen dos manuales (20 min)

1. Leé en la documentación de PostgreSQL, en inglés, [«Transactions»](https://www.postgresql.org/docs/17/tutorial-transactions.html), hasta donde empieza a hablar de *savepoints*. Después, el §2 de [«Transaction»](https://www.sqlite.org/lang_transaction.html) de SQLite, sin los subtítulos 2.1 a 2.3.
2. Contestá con tus palabras y copiá la frase en inglés que lo sostiene:
   - ¿Qué pasa en cada una si corrés una instrucción sin `BEGIN`?
   - Además de `COMMIT` y `ROLLBACK`, ¿qué otra cosa termina una transacción en SQLite?
   - PostgreSQL avisa algo sobre las bibliotecas que usan los programas. ¿Qué es, y por qué te importa antes de probar con Python?
3. En el ejemplo del banco hay cuatro `UPDATE`. Elegí uno y decí qué cuenta dejaría de dar si faltara solo ese.

**Para retomar:** guardá las tres frases.

## 2. El corte, sin y con transacción (35 min)

1. Conseguí el laboratorio. Con Internet, `git clone --depth 1 https://github.com/pathsto/ciberseguridad` trae el repositorio. Entrá en `ciberseguridad/tramos/datos/labs/09-transacciones` y corré:

   ```sh
   python3 taller.py nueva
   python3 taller.py ver
   ```

   Tiene que mostrar 20 en el galpón, 10 en la plaza y 30 de suma. En `trabajo/` quedaron la base, `gubias.db`, y tu copia del programa, `mover.py`.
2. Abrí `trabajo/mover.py` y leelo entero. No hace falta que sepas escribirlo. `import` trae herramientas que ya vienen con Python. Cada `?` es un lugar donde la base pone uno de los valores que van después. `try` y `except` quieren decir «probá esto, y si la base lo rechaza, hacé esto otro». Marcá los dos cambios y el lugar del corte.
3. **La predicción.** Anotá qué va a mostrar `ver` después de cada uno de estos dos comandos, empezando los dos con la base nueva:

   ```sh
   python3 trabajo/mover.py galpon plaza 4
   python3 trabajo/mover.py galpon plaza 4 --cortar
   ```

   `--cortar` cierra el programa de golpe entre los dos cambios, sin darle tiempo a nada más.
4. Comprobá: el primero, `ver`, `nueva`, el segundo, `ver`. ¿Cuántas gubias faltan? ¿Algún mensaje avisa que faltan?
5. Agregá dos líneas a `trabajo/mover.py`: `con.execute("BEGIN")` justo antes del primer cambio y `con.execute("COMMIT")` justo después del segundo. No toques nada más.
6. Predecí y repetí el paso 4. Después del corte, y **antes** de `ver`, mirá qué archivos hay en `trabajo/`. Terminá con un traslado sin corte y fijate qué pasó con el archivo que no esperabas.

**Para retomar:** guardá tu tabla con las cuatro corridas y tu `mover.py`.

## 3. Una restricción en el medio (30 min)

Esta parte va en la consola, sin Python en el medio. Los ganchos de la plaza son 15.

1. Con la base nueva, abrí la consola: `sqlite3 trabajo/gubias.db`, o `python3 -m sqlite3 trabajo/gubias.db`. Escribí una instrucción por línea, con su punto y coma, y Enter después de cada una:

   ```sql
   BEGIN;
   UPDATE sedes SET gubias = gubias - 6 WHERE sede = 'galpon';
   UPDATE sedes SET gubias = gubias + 6 WHERE sede = 'plaza';
   SELECT sede, gubias FROM sedes;
   ```

   **Antes del `SELECT`**, anotá qué dos números esperás.
2. Sin cerrar la consola, abrí otra terminal en la misma carpeta y corré `python3 taller.py ver`. ¿Por qué no coinciden? ¿Cuál de los dos está guardado?
3. Volvé a la consola. Escribí `BEGIN;` otra vez. ¿Qué te dice el mensaje sobre la transacción?
4. Predecí qué queda si ahora escribís `COMMIT;`. Hacelo, salí con `.quit` y comprobá con `ver`.
5. Volvé la base al comienzo y repetí los pasos 1 y 3, pero terminá con `ROLLBACK;`. Después escribí `COMMIT;` y leé el mensaje. Salí con `.quit` y comprobá con `ver`.
6. Una vez más, con la base nueva y la consola abierta de nuevo: las tres primeras instrucciones, y `.quit` sin cerrar la transacción. ¿Qué queda?

**Para retomar:** guardá las salidas de los tres finales, con lo que habías predicho.

## 4. Que el programa decida (40 min)

1. Con la base nueva y tu `mover.py` de la parte 2, el que ya tiene `BEGIN` y `COMMIT`, predecí y corré cada pedido. Volvé la base al comienzo antes de cada uno:

   ```sh
   python3 trabajo/mover.py galpon plaza 6
   python3 trabajo/mover.py galpon plasa 4
   python3 trabajo/mover.py plaza galpon 12
   ```

   Para cada uno anotá qué quedó, cuánto da la suma y qué dijo el programa en su última línea.
2. En una hoja, escribí la regla que falta: qué tiene que ser cierto para hacer `COMMIT`, y qué se hace si no.
3. Corregí `trabajo/mover.py`. `cambiar` ya devuelve `True` si cambió una fila y `False` si no, pero nadie usa esa respuesta. El programa tiene que terminar en `ROLLBACK` cuando algo salió mal, y en ese caso no puede decir «Traslado terminado».
4. **Antes de comprobar**, anotá qué prueba te da más dudas. Corré `bash check.sh`, o `python3 taller.py revisar` si no tenés Bash. Prueba tu programa con cinco pedidos, en bases temporales y con números distintos cada vez. Además lo corta antes de cada instrucción. No da la respuesta: muestra qué quedó y qué instrucciones le llegaron a la base.
5. Si dice «REVISAR», buscá en la lista de instrucciones cuál sobra o cuál falta antes de tocar el código. Terminás cuando dice «Todo o nada en todas las pruebas».
6. Volvé a correr los tres pedidos del paso 1 y compará con tu tabla.

**Para retomar:** guardá tu regla, tu `mover.py` y la salida final de `check.sh`.

## 5. El informe de Ramiro (30 min)

Caso ficticio. El taller empezó a anotar cada traslado en otra tabla, `traslados`, con un número que no se puede repetir. Antes de empezar, el galpón tenía 20 gubias; la plaza, 10, y el último traslado anotado era el 7. La tabla `sedes` es la misma de antes: en la plaza sigue habiendo 15 ganchos. Ramiro tenía que mandar 3 más y corrió este archivo en la consola:

```sql
BEGIN;
UPDATE sedes SET gubias = gubias - 3 WHERE sede = 'galpon';
UPDATE sedes SET gubias = gubias + 3 WHERE sede = 'plaza';
INSERT INTO traslados VALUES (7, 'galpon', 'plaza', 3);
COMMIT;
SELECT sede, gubias FROM sedes;
SELECT * FROM traslados;
```

`INSERT` agrega una fila: número, desde, hacia y cantidad. `SELECT *` muestra todas las columnas. La salida:

```text
Runtime error near line 4: UNIQUE constraint failed: traslados.numero (19)
galpon|17
plaza|13
6|plaza|galpon|2
7|galpon|plaza|5
```

Este es su informe:

1. «La suma daba 30 y sigue dando 30: el traslado quedó completo.»
2. «El archivo empieza con `BEGIN` y termina con `COMMIT`, así que no puede haber quedado nada a medias.»
3. «La restricción hizo su trabajo: no entró un segundo traslado 7.»
4. «Para anotar el que falta, cambio el 7 por un 8 y corro el archivo de nuevo.»
5. «Si lo hubiera corrido con `sqlite3 -bail`, la base estaría como al principio.»

Entregá:

- un dictamen de cada punto: qué lo sostiene o lo contradice en la salida;
- qué quedaría, número por número, si Ramiro hace lo que dice en el 4;
- qué hay que hacer para dejar la base bien, y cómo lo comprobarías;
- un control que habría avisado, y que la suma no reemplaza;
- qué no podés saber con esta evidencia.

**Recién entonces** comprobalo. `python3 taller.py caso` arma la base, `trabajo/caso.db`, y `registro.sql` es el archivo de Ramiro:

```sh
sqlite3 trabajo/caso.db < registro.sql
```

Con la consola de Python es `python3 -m sqlite3 trabajo/caso.db < registro.sql`; no tiene `-bail`, así que el punto 5 anotalo como «leído», no como «ejecutado». En PowerShell, `<` no funciona: escribí las instrucciones de a una.

Para el punto 4, cambiá el 7 por un 8 en `registro.sql` y correlo otra vez, sin volver a armar la base. Para el 5, volvé a poner el 7, armá la base de nuevo con `python3 taller.py caso` y corré `sqlite3 -bail trabajo/caso.db < registro.sql`.

**Para retomar:** guardá tu dictamen antes de abrir la solución.

> **Fuente:** las dos lecturas de la parte 1 son de la documentación de PostgreSQL 17, con [licencia PostgreSQL](https://www.postgresql.org/about/licence/), y de la de SQLite, de dominio público. El laboratorio, los programas y los casos son propios. La salida de la parte 5 es real, de SQLite 3.45.1.
