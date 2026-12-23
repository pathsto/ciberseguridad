# Referencia: capas y causas comunes

**Caso ficticio: La Hornalla.**

## La grilla de hoy

| | Previene | Detecta | Se responde con |
|---|---|---|---|
| 1 Engaño | Vacío. K2 está empezada; K1 no cubre este hecho | Vacío. K5 existe y nadie la mira | Vacío |
| 2 Pago falso | Vacío: no consta cómo se comprueba el aviso (Q3) | Vacío. K9 está disponible y nadie compara | Vacío |
| 3 Precio | En parte: K1, para quien tenga la contraseña filtrada. Además, la cuenta del cocinero no abre administración (C8, N5). No consta quién más puede escribir el menú | K8 | Vacío: no consta quién lo corrige ni qué se hace con lo mal cobrado |
| 4 Caída | Vacío | K6, si el servidor sigue andando | K7 |
| 5 Pérdida | Vacío | Vacío | Vacío. K4 está empezada: nunca se recuperó nada |

Las filas 1, 2 y 5 no tienen ningún casillero lleno. «Vacío» dice que no consta nada que cuente. No dice que la app no tenga nada.

Si en la fila 5 pusiste K6 en «Detecta», aclará cuándo: si la lista se pierde y además la página deja de responder. Si se pierde sin que la página se caiga, no avisa.

Si pusiste K7 en «Se responde con», aclará para qué: sirve para tomar pedidos nuevos si también se cayó la página. No devuelve los que estaban en la lista.

## Las dos fallas

| | Falla A: se rompe el servidor | Falla B: alguien usa mal «hornalla» |
|---|---|---|
| La lista de pedidos | Cae | Cae: puede borrarla |
| K4 Copias | Cae: están en el mismo servidor | Cae: se abren con esa cuenta |
| K5 Lista de ingresos | Cae | Cae: puede borrarla |
| K6 Aviso de caída | Cae: el programa vive ahí | Cae: puede detenerlo |
| K7 Hoja de la cocina | Queda | Queda |
| K8 Control de precios | Queda la hoja, sin página para comparar | Queda: muestra un precio cambiado |
| K9 Pagos | Queda: está en otra empresa | Queda |

**La oración.** La lista, sus copias, la lista de ingresos y el aviso están en el mismo servidor y dependen de la misma cuenta: una sola falla se lleva las cuatro. Para esas dos causas, la lista y la copia cuentan como una.

## Las propuestas

| Código | Qué llena | Con qué comparte la causa |
|---|---|---|
| W1 | Fila 5, responder | Con nada del servidor, si «hornalla» no puede borrar ahí |
| W2 | Fila 2, detectar y responder. Avisa al cierre, cuando el pedido quizá ya salió | Con nada del servidor en cuanto a los pagos. Necesita la lista para comparar |
| W3 | Nada nuevo frente a A o B | Mismo servidor y misma cuenta que K4 |
| W4 | Fila 4, detectar también si se apaga el servidor | Con nada del servidor |
| W5 | Nada: es un pedido | — |
| W6 | Fila 1, detectar en parte: muestra la cuenta y la hora, no quién la usó | El servidor y «hornalla»: quien la use puede borrar la lista de ingresos |

W3 puede servir si una copia sale dañada. No agrega una capa para las dos fallas que miraste.

**La elección.** **W1 va primero**: hoy una sola falla borra la lista y no queda de dónde recuperarla. Sobran 30 minutos y hay dos opciones buenas:

- **W1 y W2.** Llena un casillero vacío: le da a la fila 2 una forma de enterarse y un paso para seguir.
- **W1 y W4.** Cubre el casillero que la falla A deja vacío: el aviso deja de depender de lo que tiene que vigilar.

Las dos suman dos horas. Con W1 y W6, también defendible porque la fila 1 no tiene cómo detectar, sobran diez minutos; la fila 1 tiene además la llave el jueves. W2, W4 y W6 juntas entran y llenan más casilleros, pero la lista se sigue perdiendo con una sola falla: no siguen la regla.

## Una nota posible

> Esta semana dejamos una copia fuera del servidor y comparamos los pagos al cierre. La copia se comprueba recuperando un pedido de prueba; la comparación, con una hoja firmada por día. Siguen vacíos qué hacer si alguien entra con la contraseña de la encargada y cómo corregir un precio cambiado. La copia de afuera también hay que cuidarla: es otro lugar donde alguien puede leer la lista.

## Una causa común que no es una máquina

K8 lo hace la encargada, que es quien puede cambiar los precios. Si el cambio lo hizo ella, por error o a propósito, quien controla es la misma persona. No dice nada malo de ella. La hoja la puede mirar la dueña un día por semana.
