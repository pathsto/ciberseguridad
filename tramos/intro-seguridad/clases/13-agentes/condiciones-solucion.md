# Referencia: condiciones

**Caso ficticio: La Hornalla.**

| Herramienta | ¿Trae texto ajeno? | ¿Da datos reservados? | ¿Es una salida? | ¿Cambia algo? |
|---|---|---|---|---|
| H1 Leer pedidos | **Sí**: indicaciones, nombre, teléfono y dirección | **Sí**: nombre, teléfono y dirección de todos, y lo que digan las indicaciones | No | No |
| H2 Leer opiniones | **Sí** | No: ya son públicas | No | No |
| H3 Leer faltantes | No | No | No | No |
| H4 Guardar resumen | No | No | No: lo ve solo la encargada, como texto (A5, A6) | El resumen con el que ella decide |
| H5 Cambiar la carta | No | No | **Sí** | La carta y los precios |
| H6 Enviar mensaje | No | No | **Sí** | Alguien recibe un mensaje en nombre de la rotisería |
| H7 Abrir página | **Sí** | No | **Sí** | No consta |

**A quién le llega por cada salida:**

- **H5:** a cualquiera que abra la página. F23 → D2 → F5 → P1 → F2 → E1. Una descripción de producto puede llevar un dato escrito.
- **H6:** al celular que elija el modelo, por F24. La línea del prompt (A7) es un pedido, no un control.
- **H7:** a quien administre el sitio abierto, por F25. El dato va en la dirección pedida.

**H1 cumple dos condiciones sola.** Trae en la misma lectura el texto ajeno y lo que ese texto podría querer llevarse. Falta una salida, y hay tres.

**Un camino completo.** Una clienta escribe una indicación (F1, F6). P4 la lee junto con las direcciones del día (F19). Si el modelo le hace caso, las direcciones salen por F23, F24 o F25. Son **tres salidas**: cerrar una deja dos. En cambio, las direcciones entran por un solo lugar, H1.

**El otro daño.** Dos ejemplos:

- Un precio de la carta pasa a ser muy bajo. P1 cobra con esos precios (A9), así que pierde la rotisería.
- El resumen dice que nadie se quejó, cuando sí hubo quejas. La encargada decide con eso.

También valen: un producto agotado que no falta, una descripción ofensiva o un mensaje falso a un número cualquiera.

**Lo que no demuestra.** No dice que alguien lo haya intentado ni cada cuánto el modelo haría caso. Dice que, si le hace caso, no consta ningún control que lo frene.

## Diferencias frecuentes

| Si te pasó esto | Mirá esto |
|---|---|
| Contaste una sola salida, los mensajes | La carta la ve cualquiera. Abrir una página también manda algo: la dirección. |
| Pusiste H4 como salida | Sería cierto si P3 cargara imágenes o abriera enlaces. A6 dice que se probó y no. Si P3 cambia, hay que volver a probarlo. |
| Pusiste la carta como cambio y no como salida | Es las dos cosas. |
| Pusiste los importes o la cantidad de pedidos como datos reservados | Es defendible: puede no querer que se sepan. Agregalos. Entran también por H1. |
