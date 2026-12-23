# Una resolución de referencia

Tus oraciones y tus ejemplos pueden ser otros. Las cantidades y los pares, no: salen de las filas.

## 1. Las palabras del libro

- *Row*: los datos que van juntos y afirman un hecho. El renglón del recibo 201.
- *Column*: el mismo dato para todas las filas. `vence`, el último día de cada préstamo.
- *Domain*: los valores aceptables de una columna. En `herramienta`, las etiquetas de las herramientas que tiene la biblioteca.

Valores de tipo texto que quedan fuera del dominio, por ejemplo: en `herramienta`, `'guitarra'`; en `salida`, `'ayer'` o `'2026-02-30'`; en `vence`, una fecha anterior a `salida`. La base aceptaría los tres, porque son textos.

El libro habla del modelo: ahí una tabla no tiene filas repetidas. SQLite, si nadie le da una clave, las acepta. Que no haya repetidas depende de haberlo pedido.

## 2. En papel

La oración: «Con el recibo ___, ___ se llevó la herramienta ___ el ___ y la tiene que devolver a más tardar el ___». La fila 204: «Con el recibo 204, Dalia se llevó la herramienta gubia-2 el 11 de marzo de 2026 y la tiene que devolver a más tardar el 18».

Ninguna fila dice, por ejemplo, si la herramienta ya volvió, en qué estado estaba ni quién la entregó. Que la gubia-2 haya salido de nuevo el 11 hace pensar que volvió, pero nadie lo anotó.

| Clave propuesta | Dos recibos que la descartan | Cuántas filas entrarían |
| --- | --- | --- |
| `socio` | 201 y 202, entre otros | 3 |
| `herramienta` | 201 y 204, entre otros | 4 |
| (socio, salida) | 201 y 202 | 7 |
| (socio, herramienta) | 201 y 207 | 7 |
| (herramienta, salida) | ninguno | 8 |
| `recibo` | ninguno | 8 |

En `socio` y en `herramienta` sirve cualquier par que repita el valor. En (socio, salida) y en (socio, herramienta) hay uno solo.

(socio, herramienta, salida) no se puede repetir. Si dos filas coincidieran en las tres columnas, también coincidirían en herramienta y salida, y ya vimos que eso no pasa. No hace falta volver a mirar.

## 3. Que lo diga la base

Las salidas son las del listado A. Los recibos rechazados:

- `socio`: 202, 205, 206, 207 y 208.
- `herramienta`: 204, 205, 206 y 207.
- (socio, salida): 202.
- (socio, herramienta): 207.
- (herramienta, salida) y `recibo`: ninguno.

(socio, salida) y (socio, herramienta) dejan entrar siete, pero pierden préstamos distintos. La primera pierde el 202: Ema se llevó dos herramientas el mismo día. La segunda pierde el 207: Ema volvió a llevarse la gubia-2 más adelante. La misma cuenta no quiere decir la misma falla. Los dos préstamos son verdaderos.

## 4. Una ronda nueva

Tu ronda es sorteada, así que la prueba es `check.sh`. Estos son los resultados de la **ronda impresa**. En las tres claves donde hay más de un par, vale cualquiera.

| Clave | Cuántas entran | Dos recibos que la descartan |
| --- | --- | --- |
| `socio` | 4 | 840 y 841, entre otros |
| `herramienta` | 3 | 840 y 842, entre otros |
| (socio, salida) | 8 | 841 y 842 |
| (socio, herramienta) | 5 | 840 y 842, entre otros |
| (herramienta, salida) | 9 | ninguno |

Si te sobró un «ninguno», seguramente comparaste cada fila solo con la de al lado: 843 y 848 están lejos y coinciden en socio y herramienta.

## 5. Las reglas

**Las dos que quedaban.** `recibo` tiene quien la respalde: los recibos vienen numerados, siguen de un talonario al otro y cada uno es de una sola herramienta. (herramienta, salida) no: una herramienta que vuelve se puede prestar otra vez el mismo día. Los ocho préstamos no lo mostraban porque en esos días no pasó.

**Los recibos 209 y 210.** Un ejemplo: la gubia-2 sale con Bruno a la mañana, vuelve, y sale con Dalia a la tarde.

```sql
INSERT INTO prestamos VALUES (209, 'Bruno', 'gubia-2', '2026-03-27', '2026-04-03');
INSERT INTO prestamos VALUES (210, 'Dalia', 'gubia-2', '2026-03-27', '2026-04-03');
```

Con `PRIMARY KEY (recibo)` entran las diez filas. Con `PRIMARY KEY (herramienta, salida)` entran nueve:

```text
Runtime error near line 21: UNIQUE constraint failed: prestamos.herramienta, prestamos.salida (19)
```

El número de línea depende de dónde las escribiste. El préstamo de Dalia existió y la tabla no lo tiene.

**El recibo 211.** Con la clave `recibo`, la base lo acepta: el número es nuevo. Con la tabla sola no se puede saber si es el mismo préstamo anotado dos veces o si Dalia devolvió la gubia y se la volvió a llevar ese día, porque las reglas lo permiten. Lo puede saber quien mire los recibos en papel o haya atendido. `recibo` impide usar dos veces un número. No impide anotar dos veces un hecho con números distintos.

Agregar columnas no lo arregla: (socio, herramienta, salida) rechazaría el 211, pero también rechazaría un segundo préstamo verdadero.

**El dictamen de Ciro.** De sus tres razones, una es un hecho y no alcanza: `id` no se repite en esas seis filas. Que «esté para eso» lo supone por el nombre. Que sea un número no importa: una clave puede ser de texto. La regla lo contradice: cada telescopio tiene su talonario, así que los dos pasan por los mismos números.

- **La clave:** (telescopio, noche), respaldada por «cada noche, cada telescopio se reserva para una sola persona».
- **Permitida, y la de Ciro la rechaza:** `4, Tobías, norte, 2026-04-15`. El talonario del norte va por el 3, así que la próxima reserva es la 4, y ese `id` ya está en una fila del sur.
- **Prohibida, y la nuestra la rechaza:** `7, Tobías, sur, 2026-04-13`. Esa noche el sur es de Ciro.
- **Prohibida, y la nuestra la deja entrar:** `4, Tobías, sur, 2026-04-15`. El talonario del sur ya usó el 4, pero esa noche estaba libre.

También es correcta (telescopio, id), respaldada por «nunca repite un número». Rechaza ese otro 4 del sur y deja entrar `7, Tobías, sur, 2026-04-13`, una segunda reserva para la misma noche. Las dos claves identifican cada reserva. Elegimos la primera porque frena que dos personas tengan el mismo telescopio la misma noche.

(persona, noche) tampoco se repite en las seis filas, y la tercera regla la descarta: una persona puede reservar los dos telescopios la misma noche. (id, persona) tampoco se repite, y no la respalda ninguna regla: Nadia podría tener el 4 del sur y el 4 del norte.
