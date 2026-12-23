# El último taladro

**Ayuda permitida: documentación** en las partes 1 a 5: los textos de la clase y la documentación de PostgreSQL. Sirve para buscar cómo se escribe algo, no para que te den la predicción hecha. En la parte 6, **sin ayuda**. Todo es gratis y sin cuenta.

Son 150 minutos en seis partes. Podés cortar al terminar cualquiera y seguir otro día con lo que guardaste en «Para retomar».

**Elegí una vía** y anotala:

- **Con máquina virtual:** un Linux propio con PostgreSQL y dos ventanas abiertas. Los pasos están escritos para Debian 13. Hacés todo.
- **Sin máquina virtual:** escribís las mismas predicciones y las mismas correcciones. Donde dice «corré», leés la transcripción guardada que se nombra ahí. Son sesiones de verdad, corridas con este laboratorio. Anotá «leído en una transcripción», no «ejecutado».

**Antes de correr o de abrir una transcripción**, escribí qué esperás. **Después** compará y explicá la diferencia.

## 1. Seguir «Read Committed Isolation Level» (20 min)

Abrí el [§13.2.1 de la documentación de PostgreSQL](https://www.postgresql.org/docs/17/transaction-iso.html#XACT-READ-COMMITTED), en inglés. Leé los dos primeros párrafos y el que empieza con «Because Read Committed mode starts each command with a new snapshot». No hace falta leer los de `INSERT ... ON CONFLICT` ni `MERGE`.

1. ¿Qué frase dice que dos `SELECT` de una misma transacción pueden dar distinto? Copiala y contala con tus palabras.
2. El segundo párrafo habla de un «second updater». ¿Qué hace si el primero cancela? ¿Y si confirma?
3. ¿Qué parte de la instrucción se vuelve a revisar, y sobre qué versión de la fila?
4. ¿Qué dice que recibe quien usó `SELECT FOR UPDATE` y tuvo que esperar?

Si la página no abre, usá las tres lecturas para contestar y anotalo.

**Para retomar:** guardá las cuatro respuestas.

## 2. Predecir paso por paso (20 min)

En papel. Caso ficticio: es el mismo grupo de espeleología. Queda **un** taladro, el equipo 1, y la tabla `prestamos` está vacía. Ema lo pide en la ventana A y Ciro, en la B. En las dos se escribe lo mismo: mirar, descontar, anotar el préstamo y confirmar.

Completá la tabla. En «espera», escribí sí o no.

| Paso | Ventana | Instrucción | Qué responde | ¿Espera? |
| --- | --- | --- | --- | --- |
| 1 | A | `BEGIN;` | | |
| 2 | A | `SELECT disponibles FROM equipos WHERE id = 1;` | | |
| 3 | B | `BEGIN;` | | |
| 4 | B | `SELECT disponibles FROM equipos WHERE id = 1;` | | |
| 5 | A | `UPDATE equipos SET disponibles = disponibles - 1 WHERE id = 1;` | | |
| 6 | A | el mismo `SELECT` | | |
| 7 | B | el mismo `SELECT` | | |
| 8 | A | `INSERT INTO prestamos VALUES (1, 'Ema');` | | |
| 9 | B | `UPDATE equipos SET disponibles = disponibles - 1 WHERE id = 1;` | | |
| 10 | A | `COMMIT;` | | |
| 11 | B | el mismo `SELECT` | | |
| 12 | B | `INSERT INTO prestamos VALUES (1, 'Ciro');` | | |
| 13 | B | `COMMIT;` | | |

Después escribí:

1. Cuánto va a decir `disponibles` y cuántas filas va a tener `prestamos`.
2. Con qué número decidió B, y en qué paso dejó de valer.
3. La cuenta de control: disponibles + préstamos tiene que dar 1. ¿Cuánto va a dar?

**Para retomar:** guardá la tabla sin corregirla. Las correcciones van al lado.

## 3. Correr la falla (40 min)

**Con máquina virtual.** En la máquina virtual, con un usuario que pueda usar `sudo`:

```sh
sudo apt update
sudo apt install postgresql git python3
git clone https://github.com/pathsto/ciberseguridad.git
cd ciberseguridad/tramos/datos/labs/10-dos-sesiones
bash preparar.sh
bash base.sh arrancar
```

El `git clone` hace falta solo si todavía no tenés el camino ahí. `base.sh` crea una base tuya dentro de `trabajo/`, con tu usuario y sin abrir puertos de red. No usa la base general que Debian deja encendida al instalar PostgreSQL.

Abrí dos ventanas en esa carpeta. En una máquina sin escritorio, podés pasar de una pantalla a otra con [Alt izquierdo y F1 a F6](https://www.debian.org/doc/manuals/debian-reference/ch01.en.html#_virtual_consoles): entrá con tu usuario en dos de ellas. En la primera corré `bash base.sh consola A` y en la segunda, `bash base.sh consola B`.

1. Hacé los trece pasos de tu tabla, uno por vez, en ese orden y en la ventana que toca. Anotá cada respuesta antes de pasar al siguiente.
2. Al terminar, en cualquiera de las dos: `SELECT * FROM equipos;` y `SELECT * FROM prestamos;`.
3. Compará con tu predicción y hacé la cuenta de control. ¿Alcanza esa cuenta para notar la falla? Si no, ¿qué otro dato la muestra?
4. Corré `bash base.sh de-nuevo` en una tercera ventana, o salí de una consola con `\q` y volvé a entrar. Repetí todo con un solo cambio: en los pasos 5 y 9 escribí `UPDATE equipos SET disponibles = 0 WHERE id = 1;`. Es lo que hace un programa que leyó 1, restó por su cuenta y guarda el resultado. **Antes**, escribí qué va a cambiar en el final. ¿Cuál de las dos fallas es más difícil de notar, y por qué?

**Si algo falla, no sigas con el paso siguiente:**

- Una ventana no responde y no es el paso 9: la otra tiene una transacción abierta sobre esa fila. Cerrala ahí con `ROLLBACK;`. También podés cortar la espera con Ctrl+C.
- El prompt muestra `A!>`: hubo un error y la transacción ya no acepta nada. Escribí `ROLLBACK;`, corré `de-nuevo` y empezá otra vez desde el paso 1.
- El prompt termina en `..>`, por ejemplo `A*..>`: falta el punto y coma. Escribilo y apretá Enter. Si sigue igual, quedó una comilla sin cerrar: apretá Ctrl+C y escribí la orden otra vez.
- `de-nuevo` dice que no pudo: hay una transacción abierta. Escribí `ROLLBACK;` en las dos ventanas.
- `base.sh` no encuentra PostgreSQL o no puede encender la base: leé el mensaje y el final de `trabajo/base.log`. Si no lo resolvés, seguí sin máquina virtual y anotalo.

**Sin máquina virtual.** Compará tu tabla con `1-falla.txt` y el punto 4 con `2-numero-calculado.txt`. Están en [guardado/](https://github.com/pathsto/ciberseguridad/tree/main/tramos/datos/labs/10-dos-sesiones/guardado), dentro del laboratorio.

**Para retomar:** guardá las respuestas y las dos cuentas de control. Cerrá las consolas con `\q` y apagá la base con `bash base.sh apagar`. Otro día, `bash base.sh arrancar` la enciende como quedó.

## 4. Primera corrección: la condición en el cambio (25 min)

1. Escribí un solo `UPDATE` que descuente un taladro **si queda alguno**. Si seguís la vía de la máquina virtual, guardalo en `trabajo/1-condicion.sql`.
2. Escribí qué va a hacer cada ventana al leer la respuesta: qué sigue si cambió una fila y qué sigue si cambió cero.
3. Predecí, y después corré, estos dos finales. Volvé las tablas al principio antes de cada uno:
   - A descuenta, B descuenta, A anota y confirma;
   - A descuenta, B descuenta, A cancela con `ROLLBACK;`.
4. En cada final, terminá la transacción de B según lo que respondió y comprobá cuántas filas tiene `prestamos`.

**Sin máquina virtual:** compará con `3-condicion.txt` y `4-condicion-y-la-primera-cancela.txt`.

**Para retomar:** guardá tu instrucción, qué respondió a B en cada final y la cuenta de control.

## 5. Segunda corrección: leer y reservar (25 min)

1. Escribí un solo `SELECT` que lea `disponibles` del taladro y reserve su fila. Guardalo en `trabajo/2-bloqueo.sql`.
2. Predecí en qué paso espera ahora B y qué número recibe. Después corré la secuencia: las dos leen con tu `SELECT`; A descuenta, anota y confirma; B decide.
3. Volvé al principio y probá qué pasa si **solo A** reserva y B lee con un `SELECT` común. Mandá el `UPDATE` de B antes de que A confirme. Escribí antes qué esperás.
4. Compará las dos correcciones: en qué instrucción espera B en cada una y qué tiene que mirar para saber que no hay taladro.
5. Anotá qué esperás de `bash check.sh`, y correlo. Prueba tus dos archivos con dos sesiones de verdad, en una base aparte: con un taladro, con tres, sin ninguno y con la primera que cancela. No te da la respuesta: dice qué se prestó de más o de menos.

**Sin máquina virtual:** compará con `5-bloqueo.txt` y `6-uno-reserva-y-el-otro-no.txt`. `check.sh` necesita PostgreSQL: en su lugar, revisá tus dos instrucciones con esta lista. Eligen solo la fila 1; el `UPDATE` revisa la cantidad y resta desde el valor de la fila; el `SELECT` trae `disponibles` y reserva.

**Para retomar:** guardá las dos instrucciones, la salida de `check.sh` y tu comparación.

## 6. Caso nuevo: el cupo de la cueva (20 min)

**Sin ayuda y en papel.** Las reglas del caso son las que ya conocés, pero la decisión no sale de una columna.

La salida 1 tiene un cupo de 3 personas, escrito en la columna `cupo` de la tabla `salidas`. La tabla `anotados` tiene una fila por persona, y ya hay dos: Nora e Iván. Ema y Ciro se anotan a la vez. `count(*)` cuenta filas. `INSERT ... SELECT ... WHERE` agrega la fila solo si se cumple la condición. Un agente propuso tres maneras de no pasarse, y cada sesión sigue la misma:

> **Propuesta 1.** Todo en una instrucción, como en la primera corrección:
> `INSERT INTO anotados SELECT 1, 'Ema' WHERE (SELECT count(*) FROM anotados WHERE salida = 1) < 3;`
> y después `COMMIT;`.
>
> **Propuesta 2.** Reservar a los anotados, como en la segunda corrección:
> `SELECT persona FROM anotados WHERE salida = 1 FOR UPDATE;`
> Si vienen menos de 3 filas, el `INSERT` y `COMMIT;`.
>
> **Propuesta 3.** Reservar la salida:
> `SELECT cupo FROM salidas WHERE id = 1 FOR UPDATE;`
> Recién entonces, `SELECT count(*) FROM anotados WHERE salida = 1;`. Si da menos que el cupo, el `INSERT` y `COMMIT;`.

Para cada propuesta, entregá:

- si pueden quedar 4 anotados;
- si pueden, un orden de pasos entre las dos ventanas que lo muestre; si no, en qué paso espera B y qué ve cuando le toca;
- la fila por la que pasan las dos sesiones, o por qué no hay ninguna.

Terminá con cuál elegirías y qué tendría que cumplir cualquier otro programa que anote gente.

Recién entonces comprobalo con `7-cupo-propuesta-1.txt`, `8-cupo-propuesta-2.txt` y `9-cupo-propuesta-3.txt`. Si tenés la máquina virtual y querés, repetí una en tus dos ventanas.

**Para retomar:** guardá tu dictamen antes de abrir la solución. Si usaste la base, apagala con `bash base.sh apagar`.

> **Fuente:** la parte 1 sigue [PostgreSQL 17, §13.2.1](https://www.postgresql.org/docs/17/transaction-iso.html#XACT-READ-COMMITTED), Copyright © The PostgreSQL Global Development Group, [PostgreSQL License](https://www.postgresql.org/about/licence/). Cambios: preguntas propias. Las pantallas con Alt y F1 a F6, de [Debian Reference, §1.1.6](https://www.debian.org/doc/manuals/debian-reference/ch01.en.html#_virtual_consoles), solo enlace. El caso, las tablas y los programas son propios.
