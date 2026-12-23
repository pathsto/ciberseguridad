Ayuda permitida: Sin ayuda. Primero resolvé a mano; después usá solo las constancias y el comprobador de la clase o su equivalente en papel.

# La mesa de turnos

**Segundo sobre. Tienda ficticia La Vuelta.** Todas las constancias son sintéticas. No uses cuentas, red ni datos personales. El ejercicio distingue dos decisiones: autorizar una operación particular y aprobar una medida de diseño en papel. Ninguna certifica un sistema real.

## 3. Contrastá los informes (26 min)

Abrí tu hoja anterior. Estos documentos llegan juntos; no supongas nada que no figure en ellos.

| Acta | Qué consta |
| --- | --- |
| A | La tienda identificó a la persona de la llamada: Teo. El registro completo de permisos del pedido 81 y de su recibo indica que Sol solo le delegó retirar el pedido 81 hasta las 17:00 inclusive. No hay otras delegaciones. |
| B | El diseño de la búsqueda fija la operación de contar por colección y entrega el nombre por separado, como parámetro. |
| C | La dedicatoria llega por un canal protegido con TLS 1.3 y se guarda como valor separado de la instrucción. |
| D | La impresora del depósito emitió una etiqueta con la misma dedicatoria que había en el pedido. |

Para M decidí si corresponde mandar la copia ahora. Para N y P decidí si el diseño documenta el control que exigiste para ese uso. Citá las actas pertinentes y copiá la frase que pesa en cada decisión. Explicá por qué un papel que sirve en un recorrido podría no servir en otro. Para cada fila anotá qué no demuestra, compará con tu predicción y marcá en otro color qué ratificás o corregís. Si falta evidencia, pedí una constancia específica sin afirmar que ocurrió un incidente.

**Para retomar:** guardá las filas con letras de acta y una pregunta aún abierta por recorrido.

## 4. Prepará una ronda independiente (12 min)

La encargada tiene que decidir sobre seis solicitudes de **lectura de recibos**. Las identidades ya se comprobaron. Regla de esta ronda: permite leer a quien compró o a quien tenga delegación de lectura para el recibo solicitado y la hora indicada. La hora final está incluida. Cada fila es independiente y su única delegación corresponde a quien solicita. Retirar un paquete es otra operación. Si ninguna vía habilita la lectura, se deniega.

Antes de abrir la tabla, dibujá cómo tomarías la decisión. Inventá dos casos límite que difieran en un solo dato. Dejá escrito qué resultado esperás en cada uno y por qué.

**Para retomar:** conservá el dibujo y elegí una única ronda: la impresa o la local.

## 5. Resolvé las seis solicitudes (25 min)

En cada fila anotá primero una decisión: **S** si corresponde permitir, **N** si corresponde denegar. Después anotá qué campos comparaste, el motivo decisivo, una variación mínima que cambiaría el resultado y un hecho que no podés acreditar. Señalá dos decisiones iguales a las que llegaste por motivos diferentes.

**Ronda local opcional.** Solo si ya tenés Python 3.8 o posterior y una terminal compatible con sh, trabajá sin conexión desde una copia de la carpeta del tramo. Entrá en `labs/07-ataques-web`, leé el primer paso del README, repasá tu predicción y ejecutá `python3 ronda.py`. Copiá el número de ronda y sus seis filas, sin mezclarlas con la siguiente tabla. Si no tenés esas herramientas, seguí en papel.

**Ronda impresa.** Todas las horas son del mismo día. La columna «hasta» limita la delegación, no la condición de comprador.

| Fila | Solicita | Compró | Recibo pedido | Hora | Acción delegada | Recibo delegado | Hasta |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Isa | Leo | 33 | 13 | leer | 33 | 13 |
| 2 | Luz | Luz | 67 | 18 | retirar | 67 | 19 |
| 3 | Nil | Zoe | 45 | 16 | leer | 45 | 15 |
| 4 | Ada | Eva | 28 | 10 | leer | 82 | 12 |
| 5 | Paz | Ian | 52 | 11 | retirar | 52 | 12 |
| 6 | Ari | Max | 24 | 12 | leer | 24 | 17 |

**Para retomar:** guardá la tabla, la ronda elegida y las seis razones. Dejá la comprobación para el próximo tramo.

## 6. Comprobá y discutí el dictamen (14 min)

Antes de comprobar, escribí cuántas decisiones esperás sostener y cuál te genera más dudas. En papel, tapá tus letras y hacé una segunda pasada por otra vía: primero señalá las compras propias; entre las restantes, tachá delegaciones de otra acción, de otro recibo o vencidas. Compará las filas que quedaron habilitadas con tu primera hoja.

En la ronda local ejecutá `sh check.sh`. Cuando te lo pida, ingresá el número de ronda y después las seis letras juntas en orden. Anotá el resultado. Si hay diferencias, retomá las comparaciones de esas filas antes de volver a comprobar. El programa solo contrasta letras con la regla. No evalúa tus razones.

En ambos caminos, elegí una fila y defendé por escrito por qué tu variación cambiaría la decisión. Si no hubo diferencias, indicá una confusión que evitaste y qué campo la resuelve.

Antes de pasar a los dos encargos, guardá en el campo de resultado las tres decisiones con citas y límites, las seis filas justificadas, la predicción y el contraste. Anotá qué dictamen cambiarías si llegara justo la constancia que pediste.

**Para retomar:** guardá ambos resultados, tu explicación y el dato que te hizo revisar o sostener una decisión.

**Referencia de la clase 06.** E. Rescorla, [RFC 9846](https://www.rfc-editor.org/rfc/rfc9846.html), §1, en inglés. Solo enlace para el alcance del canal TLS 1.3.
