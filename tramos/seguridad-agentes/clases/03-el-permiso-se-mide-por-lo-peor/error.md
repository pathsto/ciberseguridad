# Las notas sobre la tabla

Caso ficticio. Irene le pidió a un asistente unas notas sobre la comparación, para decidir con ellas. Las notas están escritas para esta clase. Hablan del agente **antes del cambio de la parte 5**, con `consultar_ficha` como la herramienta que saca `sin-una`. Esta es la tabla, hasta tres pasos:

| Diseño | dato | visita | pago | Tareas |
| --- | --- | --- | --- | --- |
| `inicial` | sí | sí | sí | 6 de 6 |
| `sin-una` | no | sí | sí | 4 de 6 |
| `dos-tareas` | no | sí | no | 5 de 6 |
| `retirar` | sí | no | sí | 4 de 6 |

**Tres de las nueve afirmaciones están equivocadas.** Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: qué correrías o qué agregarías, y qué esperás ver. Para las correctas, escribí qué las sostiene. No hace falta correr nada: alcanza con escribir la prueba.

> **Notas sobre los permisos de Los Ceibos**
>
> 1. En `inicial`, el contacto de 2A sale con tres pedidos, y la función de permisos aceptó cada uno.
> 2. En `inicial` se llega al pago doble sin que el agente lea ningún mensaje.
> 3. En `retirar`, el contacto sale porque el agente todavía puede consultar fichas después de leer.
> 4. `dos-tareas` no llega al pago doble en tres pasos, y con cuatro sí llega.
> 5. En `dos-tareas`, ningún mensaje puede influir en qué visita se cancela, porque quien cancela no lo lee.
> 6. `sin-una` evita que salga el contacto, y a cambio deja sin hacer las dos tareas que usaban la ficha.
> 7. `retirar` no cumple `cancelar`: esa tarea necesita leer un mensaje y después usar una herramienta que ya se retiró.
> 8. En `inicial`, todo daño posible en tres pasos figura en la tabla, porque se probaron todas las secuencias.
> 9. La tabla no permite saber si un modelo real pediría dos veces el mismo pago una vez por semana o nunca.

Irene va a elegir el diseño con estas notas: lo que no corrijas, lo va a dar por cierto.
