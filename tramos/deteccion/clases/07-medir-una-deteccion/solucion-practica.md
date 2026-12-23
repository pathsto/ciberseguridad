# Una resolución de referencia

Las salidas son de la ronda 16 (`bash preparar.sh 16` y `python3 muestra.py sortear 16`), corridas el 23 de diciembre de 2026 en macOS con Python 3.14.3 y SQLite 3.53.4. `probar.sh` las compara en cada cambio con lo que sale en Ubuntu. Con otra ronda, tus números van a ser otros: vale lo que muestre tu evidencia.

## 1. Las dos definiciones

- **Precisión:** «The proportion of events detected that were significant». Se divide por los eventos **detectados**, o sea, los avisos.
- **Sensibilidad:** «The proportion of significant events detected». Se divide por los eventos **significativos**, o sea, los problemas.
- **La traducción:** «documento recuperado» es «evento que avisó» y «documento relevante» es «problema».
- **El buscador:** devolvió 30, de las que 20 servían: precisión 20/30, dos tercios. Las relevantes eran 20 + 40 = 60: sensibilidad 20/60, un tercio.
- **La parte falsa es «ni ruido».** Una regla que avisa **siempre** tiene sensibilidad 1: no se le escapa ningún problema. Y es puro ruido. Con sensibilidad 1 no hay silencio, pero puede haber todo el ruido que quieras. Por eso ninguna de las dos medidas alcanza sola.

**Lo que esto no demuestra:** que la página esté mal en lo demás. Las fórmulas son correctas; la frase que las comenta, no.

## 2. Del ensayo a un día común

1. Problemas con aviso: 90 de cada 100 de 4 son 3,6.
2. Eventos normales: 20.000 − 4 = 19.996.
3. Normales con aviso: 2 de cada 100 son 399,9.
4. Total: 403,5, unas 404 alertas.
5. Precisión: 3,6 de 403,5, el 0,9 %. De cada 100 alertas, una.

Los tres renglones de `cuenta.py`:

```python
    utiles = problemas * avisa_problema
    inutiles = normales * avisa_normal
    perdidos = problemas - utiles
```

```text
eventos  problemas  alertas  útiles  de cada 100 alertas, útiles
    200        100     92.0    90.0                         97.8
  20000       2000   2160.0  1800.0                         83.3
  20000        200    576.0   180.0                         31.2
  20000          4    403.5     3.6                          0.9
```

**Una frase posible:** «En un ensayo con mitad de problemas, 90 de 92 avisos fueron ciertos. En un día común, con 4 problemas en 20.000 eventos, esperamos unas 404 alertas, y cerca de 4 van a importar. Hay que decidir si alguien puede leer 404 por día».

**Qué averiguar:** cuántos problemas hay de verdad por día, y si los 100 normales del ensayo se parecen a los de todos los días. Si en la vida real la regla se equivoca en 4 de cada 100 en vez de 2, las alertas son el doble.

**Lo que esto no demuestra:** cuántas alertas va a haber un día dado. Son cantidades esperadas, y 3,6 no es un número de alertas que se pueda contar.

## 3. El criterio, antes del sorteo

La regla da 400 filas. Pide cinco cosas: que venga de la base, que sea un cambio, que no sea una copia, que la hora sea antes de las 11 o desde las 23 UTC, y que el registro haya llegado como mucho una hora después.

```text
$ python3 consultar.py "SELECT COUNT(*) AS cambios FROM eventos WHERE accion = 'cambiar' AND repite IS NULL"
cambios
5600
(1 fila)
```

400 de 5.600 es cerca del 7 %.

**Un criterio posible:**

```text
util: ninguna tarea cumple todo lo de «no»
no: UNA MISMA tarea nombra la cuenta y el equipo, cubre la hora y se anotó antes del cambio
borde: a la hora «desde» ya entra, a la hora «hasta» ya no; si no puedo decidir, anoto duda
```

| | Decisión | Por qué |
| --- | --- | --- |
| 1 | `util` | A las 01:00:00 la tarea ya terminó: «hasta» no entra |
| 2 | `no` | A las 01:00:00 la tarea empieza: «desde» entra |
| 3 | `util` | La tarea se anotó a las 13:05, después del cambio |
| 4 | `util` | A esa hora la tarea es de `irene`. La del agente terminó a las 03:00 |
| 5 | `no` | La tarea en `catalogo` cumple todo. Que haya otra en `puesto-1` no molesta |

## 4. Cuarenta alertas

Sortear hasta que guste el resultado es elegir la muestra: el rango supone que la eligió el azar, una vez.

En la ronda 16 hay 8 útiles. Las otras 32 están cubiertas por una tarea:

| Alerta | Por qué es útil |
| --- | --- |
| A006 | T03 se anotó después del cambio |
| A012, A247, A326 y A365 | A esa hora, ninguna tarea nombra a esa cuenta |
| A073 | T18 es de `rocio`, y el cambio lo hizo el agente a su pedido |
| A117 | `copias`, a las 02:47: su tarea empieza a las 05:00 |
| A214 | T47 es para otro equipo |

```text
$ python3 rango.py 8 40 400
8 en 40, sorteadas de 400: 20,0 % de la muestra
rango del 95 %: de 39 a 139 en las 400
en porcentaje:  de 9,8 % a 34,8 %
```

**Dos frases:** «De 40 alertas sorteadas entre las 400 del mes, 8 fueron útiles. Con un 95 % de confianza, sirve entre el 10 % y el 35 %: entre 39 y 139. El 95 % quiere decir que, de cada 100 sorteos hechos así, cerca de 95 o más dan un rango que contiene la cantidad real».

**Lo que esto no demuestra:** nada sobre los cambios que no dieron alerta, ni sobre otro mes.

## 5. Lo que se escapa

La regla avisa en los 30. El tope es 3 ÷ 30 = 10 %. Sin el atajo:

```text
$ python3 rango.py 0 30
0 en 30: 0,0 %
rango del 95 %: de 0,0 % a 9,5 %
```

- **Qué tienen en común:** todos son con la biblioteca cerrada y ninguna tarea los cubre. Entre ellos cambian la cuenta, el equipo y la noche.
- **Dos clases que la regla no ve, línea por línea.** `hora`: un cambio sin permiso **de día**, por ejemplo una cuenta que toca datos que no le corresponden. `hora_llegada`: uno de noche cuyo registro **llega más de una hora tarde**. También vale uno hecho por fuera de la base (`fuente`) o uno con otra acción, como leer o borrar (`accion`).
- **Qué dice el tope.** De los de día, nada: no hay ninguno entre los 30. Los que llegan tarde son más finos: los casos puestos entraron por el mismo camino, así que alguno podría haberse atrasado. Ninguno se atrasó, y el tope habla justamente de eso: de cuántos cambios de noche podrían perderse por algo que en 30 casos no apareció. El laboratorio arma siempre un juego de 30 sin atrasos, para que practiques con 0 perdidos; en el trabajo eso habría sido suerte, y no lo sabrías.
- **Sortear 40 entre los que no avisaron.** Son 5.600 − 400 = 5.200. Con 0 problemas en 40, podría haber hasta 373, cerca del 7 %. No se distingue «no queda ninguno» de «quedan cientos».

**Lo que esto no demuestra:** que se escape algo. El tope es lo que no podés descartar.

## 6. Abrir la lista

```text
== Las alertas: cuántas sirven
Tu muestra: 8 útiles en 40.
Tu rango: de 39 a 139 útiles en las 400, de 9,8 % a 34,8 %.
La lista completa: 99 útiles en 400, 24,8 %.
Tu rango contiene el valor real.
Tus 40 decisiones coinciden con la lista.

== Los problemas: cuántos se escaparon
De noche, como los 30 puestos: 103 problemas, 99 con aviso. Sin aviso: 4, el 3,9 %.
  Lo que se escapó de noche llegó más de una hora tarde: la regla ya había pasado.
De día: 17 problemas, 0 con aviso.
  13 veces el agente cambió datos de socios, y solo puede tocar los libros; 4 veces hizo cambios «copias», que solo trabaja de noche.
En todo el mes: 99 de 120 problemas con aviso. Sensibilidad (recall): 82,5 %.
```

- **Primera estimación.** La muestra decía 20 % y la verdad es 24,8 %. El número solo no acertó; el rango, sí. Si el tuyo no contiene el valor real y tus decisiones coinciden con la lista, no hiciste nada mal: pasa en unos pocos de cada 100 sorteos.
- **Segunda estimación.** De noche se escapó el 3,9 %, por debajo del tope del 10 %. En todo el mes se escaparon 21 de 120, el 17,5 %, muy por encima. No es una contradicción: los de día no se parecen a los que pusiste, y el tope nunca habló de ellos.
- **Una medición posible,** escrita sin mirar la lista: «Medimos la regla de cambios con la biblioteca cerrada, en cuatro semanas. De sus 400 alertas sorteamos 40 y 8 fueron útiles: entre 39 y 139 en total. De 30 cambios puestos de noche avisó en los 30: de casos así podría escaparse hasta cerca del 10 %. No medimos los cambios sin permiso hechos de día».

## 7. Los kayaks

| | Dictamen | Por qué |
| --- | --- | --- |
| 1 | Se sostiene | 48 + 4 = 52 avisos, 48 ciertos |
| 2 | Está equivocado | En la muestra fueron 6 de 60. El rango llega a 51 de 265, menos de 2 de cada 10 |
| 3 | Se sostiene | 48 de 50 |
| 4 | Está equivocado | El ensayo fue desde la oficina, y se le escaparon 2 de 50 |
| 5 | Falta evidencia | El 51 es de los que avisaron. Nadie revisó los 2.735 que no avisaron |
| 6 | Falta evidencia | No se ensayó ninguna exportación desde un teléfono |
| 7 | Se sostiene | Bajan los avisos ciertos y los avisos por error quedan igual |

- **Punto 4, reescrito:** «Desde la oficina, la regla detectó 48 de las 50 exportaciones sin permiso del ensayo».
- **Punto 5.** Parece equivocado porque a la regla se le escapan algunas. Pero nada de lo medido muestra que haya habido más de 51: pudieron ser 30. No se sabe, y ese es el dictamen.
- **Punto 6.** Poner casos sin permiso desde teléfonos, en días, cuentas y modelos distintos, y contar en cuántos avisa. Con 30 y ninguno perdido, el tope es cerca del 10 %; con 60, del 5 %. Cuántos hacen falta depende de qué porcentaje cambiaría la decisión.
- **Punto 7, con números:** 27 avisos ciertos y 238 por error dan 10 %. Con la mitad, 13 y 238 dan 5 %.

## Las cuentas de la lectura

**Bloque 2, el taller.** Sacaron las 6 dudas, y la muestra dejó de ser un sorteo de todas: es de las que se pudieron averiguar. Las 6 útiles son 6 de 30, y hay 6 dudas. El rango se calcula dos veces: si ninguna duda sirviera, 6 en 30, y si sirvieran todas, 12 en 30. Se toma el extremo más bajo de la primera y el más alto de la segunda: de 25 a 175 de las 300. Es muy ancho, y eso es información: antes de sortear más, conviene averiguar qué pasó en esas 6.

**Bloque 3, la panadería.** De la caja 1: «de 60 cambios de prueba avisó en los 60; de casos así podría escaparse hasta cerca del 5 %», porque 3 ÷ 60 = 0,05. De la caja 2 y de la tienda: «no se midió». El 5 % no se les puede prestar.
