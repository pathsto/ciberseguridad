# Primero cumplir, después comparar (8 min)

Cuando hay más pedidos que plata, la tentación es ordenar la lista por lo que rinde cada uno y cortar donde se acaba. Falta un paso antes: sacar las combinaciones que no se pueden hacer.

## Dos clases de pregunta

**¿Se puede?** Se contesta sí o no. Una combinación que no cumple una condición queda afuera, aunque prometa mucho. Hay tres condiciones comunes:

- **Es obligatorio.** Lo pide una ley o un contrato firmado. Está en todas las combinaciones, rinda lo que rinda.
- **Depende de otro.** Un pedido no sirve sin un segundo. Se puede elegir el segundo solo, pero no el primero solo.
- **Tiene que alcanzar.** Ningún mes termina en negativo.

**¿Cuál es mejor?** Recién acá se comparan los beneficios, y solo entre las que quedaron.

Mezclar las dos preguntas trae problemas. Si a lo obligatorio le ponés un puntaje, tarde o temprano otro pedido le gana, y el contrato se sigue sin cumplir.

## Un beneficio con mínimo y máximo

Nadie sabe con exactitud cuántas horas va a ahorrar algo que todavía no existe. Por eso cada beneficio viene con un **mínimo** y un **máximo**. Para sumar, sumá los mínimos por un lado y los máximos por el otro.

Después hace falta un **criterio** (*criterion*): la regla que dice qué combinación gana. Por ejemplo:

- **La de mayor mínimo:** la que más da si a todo le va mal.
- **La de mayor máximo:** la que más da si a todo le va bien.

Los dos se pueden defender. Lo que no va es mirar los resultados y elegir después el criterio que hace ganar al que te gustaba. Escribilo antes. Si con el otro ganaría una combinación distinta, decilo también: quien lee tiene que saber que la elección depende de eso.

## Un caso para completar

**Caso ficticio.** Un planetario tiene **3000** para el año, ya sin la reserva, y los recibe todos en enero. Como no hay otra entrada, alcanza con mirar el total. Su criterio es el mayor mínimo de horas ahorradas.

| Pedido | Cuesta en el año | Horas que ahorra, mínimo a máximo | Condición |
| --- | --- | --- | --- |
| P. Registro de quién entra a la sala de máquinas | 900 | 20 a 30 | Obligatorio por contrato |
| Q. Alta automática de cuentas | 1200 | 90 a 120 | |
| R. Avisos cuando falla un equipo | 850 | 100 a 160 | No sirve sin S |
| S. Lista de equipos al día | 700 | 30 a 40 | |

P va siempre y deja 2100. Las combinaciones que quedan por mirar son estas. Completá la última en tu hoja:

| Combinación | Cuesta | ¿Cumple? | Horas |
| --- | --- | --- | --- |
| P | 900 | Sí | 20 a 30 |
| P y Q | 2100 | Sí | 110 a 150 |
| P y S | 1600 | Sí | 50 a 70 |
| P y R | 1750 | No: falta S | |
| P, Q y S | 2800 | Sí | 140 a 190 |
| P, Q y R | 2950 | No: falta S | |
| P, Q, R y S | 3650 | No: no alcanza | |
| P, R y S | … | … | … |

Guardá tu fila y la combinación que elegirías para el chequeo.

## Cuántas combinaciones hay

Cada pedido está o no está. Con cuatro pedidos son 2 por 2 por 2 por 2: 16, contando la de no elegir nada. Acá quedaron 8 porque P no se discute. Con ocho pedidos son **256**. A mano es mucho y para un programa es un instante.

> **Fuente:** la idea de comprobar primero lo que una opción tiene que cumplir, y de contar entre eso que se pueda pagar y lo que exige la ley, sale de «Critical success factors», en [The Green Book 2026](https://www.gov.uk/government/publications/the-green-book--2/the-green-book-2026#critical-success-factors), de HM Treasury, [Open Government Licence 3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). Cambios: resumen, traducción y aplicación a una lista de gastos. El planetario, los números y los criterios son propios.
