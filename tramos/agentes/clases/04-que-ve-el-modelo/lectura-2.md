# Tres formas de recortar

## Resumir lo viejo

La segunda forma cambia los mensajes viejos por un **resumen** y deja enteros los nuevos. Ocupa poco y mantiene el hilo.

El problema está en lo que el resumen no dice. Quien lo escribe, una persona o un modelo, elige sin saber qué va a hacer falta después. «Pidió cambiar un teclado en Depósito» suena completo. Le falta E-2, y en Depósito puede haber diez equipos.

Un resumen tampoco avisa qué le falta. Leído solo, está bien escrito. El hueco se ve al compararlo con lo que resume o con una lista de datos que tenían que quedar.

En la práctica, el resumen ya viene escrito, porque no hay ningún modelo que lo haga.

## Fijar lo que no se puede perder

La tercera forma empieza por otra pregunta: ¿qué tiene que estar **siempre**? Eso se marca como **fijo**, entra primero, y el lugar que sobra es para lo más nuevo.

| Suele ser fijo | Por qué |
| --- | --- |
| La tarea | Sin ella, lo demás no tiene para qué |
| Las reglas | Valen en todas las vueltas |
| Los datos pendientes | Todavía se van a usar: un número, un día, un aviso por enviar |

Un dato deja de estar pendiente cuando ya se usó o cuando alguien lo cambió. Si la persona dijo «el lunes» y después «mejor el martes», lo que hay que cuidar es el martes. Si fijás solo el primero, el contexto conserva con todo cuidado un dato viejo.

Fijar también cuesta. Cada mensaje fijo le saca lugar a lo nuevo. Si todo es fijo, volvés al principio: no entra.

## El pedido y su resultado van juntos

Un resultado sin su pedido no se entiende. Un pedido sin su resultado parece sin hacer. Por eso conviene tratarlos como un solo bloque: entran los dos o no entra ninguno. Acá lo llamamos **grupo**. Un mensaje que no es pedido ni resultado forma un grupo él solo.

El `id` los une: es la etiqueta que el pedido lleva y que el resultado repite.

## Un caso para completar

La misma mesa de ayuda, otra conversación. El tope es de 50 y el fijo es el 1:

| # | Rol | Contenido | Palabras |
| --- | --- | --- | --- |
| 1 | `persona` | «Avisale a Compras que E-5 vuelve el martes» | 11 |
| 2 | `modelo` | «¿Quién lo tiene ahora?» | 9 |
| 3 | `persona` | «Lo tenemos nosotros, en Recepción» | 8 |
| 4 | `modelo` | Pide `buscar_equipo` para E-5 | 11 |
| 5 | `herramienta` | E-5 es de Compras y está en reparación | 12 |
| 6 | `persona` | «Al final vuelve el jueves» | 8 |

1. Entra lo fijo, el 1: van 11.
2. Entra el último mensaje, el 6: van 19.
3. Sigue el grupo 4 y 5, que ocupa 23: van 42.
4. Sigue el 3, que ocupa 8: van 50, justo el tope. Entra.
5. Sigue el 2, que ocupa 9. ______, porque ______.

Completá el paso 5 en papel. Después contestá:

- ¿Qué día trae el 1 y cuál trae el 6? ¿Qué leería el modelo si el 6 no hubiera entrado?
- Si el tope fuera 35, el 5 solo entraría. ¿Lo manda la función?

La función no lee los mensajes. Sabe cuánto ocupan y cuáles marcaste. Qué hace falta lo decidís vos.

> **Fuente:** resumir y recortar cuando la ventana se llena, y sacar o reemplazar la instrucción vieja cuando llega una que la contradice, adaptan «Gestión del Contexto» y «Choque de Contexto», de la [lección 12](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/es/12-context-engineering/README.md) de Agentes de IA para principiantes, de Microsoft, [MIT](https://github.com/microsoft/ai-agents-for-beginners/blob/main/LICENSE). Cambios: resumen con palabras propias. Que resumir de más puede perder algo que recién importa después lo advierte [Effective context engineering for AI agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents), de Anthropic, en inglés, solo enlazado. Los grupos, la tabla de fijos y el caso son propios.
