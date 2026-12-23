# Referencia: permisos

**Caso ficticio: La Hornalla.**

## Las cinco propuestas, de a una

| Propuesta | Qué condición toca | ¿Control? | Si se hace sola, ¿qué queda abierto? |
|---|---|---|---|
| R1 | Ninguna. Le pide al modelo que no haga caso | No: baja la probabilidad | Las tres salidas |
| R2 | Salida, solo H6 | Sí, mientras la encargada mire de verdad | La carta (H5) y las páginas (H7) |
| R3 | Datos reservados | Sí, si lo hace el programa | Las tres salidas, para lo que una clienta haya escrito en sus indicaciones. También los cambios en la carta y los mensajes falsos |
| R4 | Salida y texto ajeno, solo H7 | Sí | La carta (H5) y los mensajes (H6) |
| R5 | Texto ajeno, en parte | No: la misma idea se escribe de muchas maneras | Las tres salidas, para lo que el filtro no reconoce y para las opiniones |

**R3 es la que más corta sola**, porque los nombres, teléfonos y direcciones de todos entran por un único lugar. No corta los cambios: un precio se puede tocar sin leer ninguna dirección.

## Herramienta por herramienta

| Herramienta | Cambio | Cómo queda | Parte del encargo |
|---|---|---|---|
| H1 Leer pedidos | Achicar | Productos e indicaciones de cada pedido. Sin nombre, teléfono, dirección ni importe | Contar y resumir |
| H2 Leer opiniones | Dejar | Igual. Sigue siendo texto ajeno | Resumir opiniones |
| H3 Leer faltantes | Sacar del agente | Un programa sin modelo copia los tildes de D4 a la carta | Agotados |
| H4 Guardar resumen | Dejar | Igual, y P3 lo sigue mostrando como texto | Resumen |
| H5 Cambiar la carta | Sacar del agente | El mismo programa solo puede marcar o desmarcar «agotado» | Agotados |
| H6 Enviar mensaje | Fijar | El programa manda «El resumen está listo» al número de la encargada. El modelo no elige nada | Aviso |
| H7 Abrir página | Sacar | Desconectada | Ninguna |

Copiar tildes no pide interpretar nada. **Lo que no necesita un modelo no necesita pasar por un agente.** Tampoco hace falta para contar los pedidos: el programa puede dar el número y evitar una cuenta equivocada.

## Una prueba posible

En una copia, sin usar el modelo, pedirle a la herramienta de mensajes que escriba a otro número, inventado, con el envío real desactivado. **Espero** que la rechace o que no tenga dónde recibir un número. **Si lo acepta**, el control no está puesto, aunque el agente nunca lo haya intentado.

Para H1, se mira lo que la herramienta entrega, no lo que el agente cuenta: no tiene que aparecer ningún teléfono en los campos.

## Una nota posible

> Primero le sacaría al Asistente los nombres, teléfonos y direcciones: no los usa y hoy podrían salir por tres lados. El mismo día desconectaría la función de abrir páginas. Después, los agotados y el aviso pasan a un programa que no decide nada. Usted sigue recibiendo el resumen, los agotados y el aviso. Lo comprobamos en una copia, intentando lo que ya no tiene que poder. Queda algo: el resumen puede venir torcido por lo que alguien escriba, así que antes de tomar una decisión importante mire los pedidos o las opiniones de donde sale.

## Qué queda

- **El resumen torcido.** El texto ajeno sigue entrando: es la tarea.
- **Datos en las indicaciones.** Una clienta puede escribir ahí un teléfono o una dirección. Llegan al resumen, que ve la encargada. Si más adelante se agrega una salida, vuelven a importar.
- **El próximo cambio.** Cada herramienta nueva obliga a hacer la tabla otra vez.

## Otras respuestas

- **Achicar H5 en vez de sacarla:** el agente puede marcar «agotado» y nada más. También vale. Un texto ajeno todavía podría marcar algo que no falta. Hoy nadie revisa la carta (A9): habría que compararla con los tildes de D4.
- **Dejar H6 con R2.** Funciona y suma trabajo todas las noches para un mensaje que siempre dice lo mismo.
- **R1 como agregado.** Bien. Como única medida, no.
- **Pausar H5** con la encargada mirando cada cambio antes de que se publique. Vale si ve el cambio exacto. Es menos firme que sacarla.
- **Dejar los nombres en H1 «porque ya no hay salidas».** Se sostiene hoy y depende de que nunca se agregue una. La tarea no los usa: conviene sacarlos igual.
