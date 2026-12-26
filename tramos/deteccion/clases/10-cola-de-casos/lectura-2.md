# Un criterio escrito para ordenar (8 min)

Con los casos armados, alguien tiene que decidir cuál va primero. La guía del NIST para responder a incidentes dice que no conviene atenderlos por orden de llegada, porque los recursos no alcanzan para todo. Propone decidir con factores de riesgo: qué importancia tiene el equipo, qué impacto hay, si se puede recuperar.

## Por qué no usar la gravedad de la herramienta

Cada herramienta pone la gravedad con su propia escala y sus propias razones. Una marca «alta» lo que otra marca «2». Y ninguna sabe qué guarda tu equipo ni qué estaba previsto hoy. Sirve como dato, no como orden.

## Tres factores y sus pesos

Cada factor vale 3, 2 o 1:

| Factor | 3 | 2 | 1 |
| --- | --- | --- | --- |
| **Importancia:** qué está en juego | alta | media | baja |
| **Evidencia:** qué tan firme es | dos fuentes | una fuente | indicio |
| **Espera:** si esperar empeora las cosas | ahora | hoy | igual |

- **Dos fuentes** son dos registros distintos que muestran lo que preocupa. Un **indicio** puede apuntar a un problema, pero no lo muestra: una contraseña equivocada, o una dirección que figura en una lista. Doce alertas de la misma regla siguen siendo una fuente que habla doce veces.
- **Ahora** quiere decir que sigue y cada rato es peor. **Hoy**, que hay una hora conocida a partir de la cual es peor.

El **peso** dice cuánto cuenta cada factor. El puntaje es la suma de peso por valor, y el más alto va primero.

## Un ejemplo resuelto

**Caso ficticio.** En el observatorio de aves eligieron estos pesos: importancia 2, evidencia 1, espera 2. `veleta` es un equipo que mide el viento.

| Caso | Gravedad | Alertas | Importancia | Evidencia | Espera | Cuenta | Puntaje |
| --- | --- | --- | --- | --- | --- | --- | --- |
| B1, fichas | media | 3 | alta | dos fuentes | ahora | 2×3 + 1×3 + 2×3 | 15 |
| B5, camara | baja | 1 | **sin dato** | una fuente | igual | 2×3 + 1×2 + 2×1 | 10? |
| B2, fichas | media | 1 | alta | indicio | igual | 2×3 + 1×1 + 2×1 | 9 |
| V1, veleta | alta | 25 | baja | indicio | igual | 2×1 + 1×1 + 2×1 | 5 |

V1 tiene la gravedad más alta y 25 alertas, y va último. La cantidad no entra en la cuenta: mide cuánto insiste una regla, no cuánto daño hay.

Falta el caso B6: importancia alta, una fuente, y a las 12:00 se pisa la copia que tiene esas fichas. Hacé la cuenta antes de seguir.

## Cuando falta un dato

`camara` no figura en el inventario. Que falte no quiere decir que sea poco importante. Si contara 1, los equipos que nadie anotó quedarían siempre al final, y son los que menos se conocen.

En este ejemplo cuenta 3, y el puntaje lleva un signo de pregunta. Hay otra opción razonable: contarlo 2. Lo que no se hace es tratarlo como el valor más bajo, ni esconder que falta.

Contarlo alto tiene un costo: si faltan muchos datos, todo sube. Por eso el signo también es una tarea: averiguar ese dato puede llevar menos tiempo que investigar el caso.

## Cuando el calendario lo explica

Un caso que el calendario explica **entero** va después de los otros. No se cierra solo: alguien compara antes la hora, el equipo y la cantidad. Si una sola alerta del caso queda sin explicar, el caso no es previsto, aunque las otras cinco lo sean.

> **Fuente:** no atender por orden de llegada, usar factores de riesgo y los ejemplos de factores salen de RS.MA, R1, R2 y N2, de la [SP 800-61r3](https://doi.org/10.6028/NIST.SP.800-61r3); que cada herramienta usa escalas y razones distintas, de §5.2.2 de la [SP 800-92](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-92.pdf). Las dos son del NIST, dominio público en Estados Unidos. Cambios: resumen en español. Los tres factores con sus valores, los pesos y el caso son propios.
