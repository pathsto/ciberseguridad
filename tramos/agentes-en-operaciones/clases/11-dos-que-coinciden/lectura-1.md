# Cuántos se les escapan a los dos

## Qué se cuenta

Un **revisor** automático es un programa que le da un caso a un modelo de lenguaje y recibe una de dos respuestas: `escalar`, que lo pasa a una investigación, o `cerrar`. Puede fallar de dos maneras:

- **deja pasar** un problema, si lo cierra;
- **escala de más**, si manda a investigar algo que no era nada.

Cuando uno solo no alcanza, la idea que aparece es sumar otro. Si los dos dicen «cerrar», parece que hay dos pruebas. Depende de una cosa: **si suelen equivocarse en los mismos casos**.

## Un caso resuelto

Caso ficticio. Una fábrica de globos terráqueos juntó 100 avisos que eran un problema. Dos revisores los leyeron por separado, y cada uno dejó pasar 10.

Dos fallas son **independientes** si saber que uno falló en un caso no cambia la probabilidad de que falle el otro. Si fuera así, la cuenta sale sola:

- el primero deja pasar 10 de 100;
- de esos 10, el segundo dejaría pasar también 1 de cada 10, o sea **1**.

**Problemas × parte que deja pasar uno × parte que deja pasar el otro** = 100 × 0,1 × 0,1 = 1.

Ahora se cuenta, caso por caso, qué pasó:

| | El segundo lo deja pasar | El segundo lo escala |
| --- | --- | --- |
| **El primero lo deja pasar** | **7** | 3 |
| **El primero lo escala** | 3 | 87 |

Cada uno sigue dejando pasar 10: 7 + 3. Pero a los dos juntos se les escapan 7, y no 1. De los 10 que se le habían escapado al primero, el segundo encontró 3. Se pagó por dos defensas y se tiene poco más que una.

## Tres cuidados con esta cuenta

- **Se cuenta sobre los problemas, no sobre todos los avisos.** Si se miran mil avisos y casi todos son inofensivos, dos revisores buenos coinciden en casi todos porque eran fáciles. Eso no dice nada de sus fallas.
- **El 1 es lo que daría un supuesto.** En los datos puede salir 0 o 2 sin que haya nada raro. Entre 1 y 7 la distancia es grande; entre 1 y 2, no.
- **Contar 1 tampoco prueba que las fallas sean independientes.** Dice que en esos casos no se ve que fallen juntos.

La cuenta muestra **cuánto** fallan juntos. No dice por qué: eso se busca después.

Antes del chequeo, tapá la página y calculá cuántos se les escaparían a los dos si fueran 200 problemas, uno dejara pasar 20 y el otro 40, con fallas independientes.

> **Fuente:** que conviene medir la coincidencia en los errores, porque dos modelos buenos coinciden en muchas respuestas correctas, adaptado del §3.1 de [Correlated Errors in Large Language Models](https://arxiv.org/abs/2506.07962), de Kim, Garg, Peng y Garg, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: traducción, resumen y otra medida: acá se cuenta en cuántos problemas fallan los dos. El caso y las cuentas son propios.
