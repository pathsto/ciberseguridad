# Lo seguro, lo posible y lo que no llegó (9 min)

Una regla que solo puede contestar «avisa» o «no avisa» obliga a inventar cuando el registro no alcanza. Hay tres situaciones donde pasa.

## Líneas repetidas y empates

En la tabla `eventos` que usa este tramo, la columna `repite` marca una línea igual a otra anterior de la misma fuente: guarda el `id` de la primera. Puede ser un lote que se mandó dos veces, o dos hechos iguales en el mismo segundo. El registro no permite saberlo.

Con los empates pasa algo parecido. Si un fallo y el ingreso correcto tienen la misma hora, hasta el segundo, no se sabe cuál fue primero. El orden en que aparecen en la tabla no lo dice.

La salida es contar dos veces:

- **Fallos seguros:** sin `repite`, y al menos un segundo antes del ingreso correcto.
- **Fallos posibles:** todos los de la ventana, también los repetidos y los empatados.

Volvamos a la regla del vivero, tres fallos en cinco minutos:

| Seguros | Posibles | Resultado |
| --- | --- | --- |
| 3 o más | — | **avisa** |
| menos de 3 | 3 o más | **dudoso**: va a una lista aparte |
| menos de 3 | menos de 3 | **no** |

En SQL son dos ventanas. La de los posibles termina en `CURRENT ROW`, que arrastra los empates. La de los seguros termina un segundo antes, y su `FILTER` pide además `repite IS NULL`:

```sql
RANGE BETWEEN 300 PRECEDING AND 1 PRECEDING
```

Un caso dudoso no es un aviso débil. Dice que el registro no alcanza, y qué habría que averiguar.

## Dos horas en cada fila

`hora` dice cuándo pasó algo. `hora_llegada` dice cuándo lo recibió el sistema que guarda los registros. Casi siempre difieren en segundos. Si un equipo se queda sin conexión, pueden ser horas.

La ventana se mide con `hora`, porque la pregunta es qué pasó cerca de qué. Medirla con `hora_llegada` junta lo que **viajó** junto: un equipo que estuvo desconectado un día entrega todo en el mismo segundo.

`hora_llegada` contesta otra pregunta: **qué se sabía en cada momento**. Con `WHERE hora_llegada <= '2026-11-18T15:10:00Z'` se ve la tabla como estaba a las 15:10. Una regla que a esa hora no avisaba puede avisar después, sin que nadie la toque. Por eso un «no avisó» lleva la hora en que se miró.

## Elegir el plazo

Ningún plazo es gratis:

| Si el plazo es… | Qué se gana | Qué se pierde |
| --- | --- | --- |
| Más corto | Menos avisos por gente que se equivoca de a ratos | Quien prueba una clave cada tanto, sin apuro |
| Más largo | Aparecen secuencias más lentas | Atención: también junta fallos que no tienen que ver entre sí |

Alguien que conoce el plazo puede esperar. Eso no vuelve inútil a la regla: hay que escribir al lado qué no ve.

## Cerca no es a causa de

**Caso ficticio.** En el vivero, el riego se apaga todos los días a las 06:00:00. Hoy, a las 06:00:03, falló el ingreso de Dino a la computadora de la entrada. ¿Lo causó el riego?

Tres segundos llaman la atención y no prueban nada. Hay que buscar un dato que hable de la relación: si el fallo trae anotada su propia causa, si esa causa es anterior al riego, si las dos cosas comparten un equipo. Si la línea original dice que la cuenta de Dino está suspendida desde ayer, el riego sobra en la explicación.

## Para decidir sin ayuda

**Caso ficticio.** Otra mañana en el vivero, con la misma regla: tres fallos y después un ingreso correcto, en cinco minutos. Todo llegó en el momento, salvo donde se indica.

```text
id   hora      identidad  resultado  repite  nota
w1   07:30:00  Marga      fallo
w2   07:31:10  Marga      fallo
w3   07:31:10  Marga      fallo      w2
w4   07:33:00  Marga      fallo              llegó a las 08:20:00
w5   07:34:00  Marga      éxito
```

¿Qué contestaba la regla a las 07:40? ¿Y a las 08:30? Escribilo con las dos cuentas, antes del chequeo. La respuesta está al final de la solución de la práctica.

## Para llevarte

- «Cerca» se escribe con un número, un borde y un orden, antes de mirar los datos.
- La ventana sale de cada evento. El cambio de hora del reloj no tiene por qué cortar nada.
- Si para llegar al número hace falta una línea repetida o un empate, el caso queda dudoso.
- Un «no avisó» vale para lo que había llegado hasta ese momento, y con ese plazo.
