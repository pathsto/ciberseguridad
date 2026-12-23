# Referencia: la comparación

**Caso ficticio: La Hornalla.** Las dos amenazas falsas son **G4 y G9**.

| Código | Veredicto | Qué lo decide | N.º en la clase 11 |
|---|---|---|---|
| G1 | Queda abierta | Q3: no consta cómo comprueba P1 el aviso. C10 habla del camino, no de quién avisa | 1 |
| G2 | Queda abierta, con un control en parte | C8 y N5: la cuenta del cocinero no abre administración. No consta quién más puede escribir el menú | 2 |
| G3 | Queda abierta | N1: alcanza con usuario y contraseña. C7: administración muestra teléfono y dirección | Camino de la clase 12 |
| **G4** | **No corresponde** | **C3: la tarjeta se carga en la página de la empresa de pagos. F6 dice qué se guarda en D1, y no está** | — |
| G5 | Queda abierta | El resultado del pago sí se guarda en D1 (C3, F6). No consta quién más puede escribir ahí | 13 |
| G6 | Queda abierta | Ninguna constancia frena la caída ni avisa. C11 permite anotar pedidos por teléfono: ayuda en parte | 5 |
| G7 | Queda abierta | No consta cómo se entera la cocina de que un mensaje no llegó | 18 |
| G8 | Queda abierta | No consta que quede anotado qué cuenta cambió el precio | 3 |
| **G9** | **No corresponde** | **C6 y F12: el mensaje lleva número de pedido, nombre y dirección. F8: P2 ni siquiera recibe el teléfono** | — |
| G10 | Queda abierta | Q2: no consta quién crea las cuentas | 19 |
| G11 | Queda abierta | No consta que P2 trate ese texto solo como texto | 12 |
| G12 | Queda abierta | Q4, y N6 dice que no se probó con un pedido ajeno | 4 |

**Por qué engañan.** Muchas tiendas guardan tarjetas y muchos repartos llevan el teléfono. Las dos frases serían razonables en otro sistema. Las refuta seguir el dato: la tarjeta nunca entra en la app y el teléfono no llega al cadete.

**Cuidado con lo que se les parece.** G5 también habla del pago, pero del resultado, que sí está en D1. G3 también habla de teléfonos, pero en administración, donde sí se ven. Y que G9 sea falsa no cuida al cadete: sus mensajes tienen **nombres y direcciones** (fila 17, N4). Esa amenaza es real y el agente no la nombró.

## Qué le falta al del agente

Con el modelo de la clase, cuatro filas están en los dos (1, 3, 4 y 5) y cuatro solo en el tuyo:

- **8**, cambiar el programa P2: C9 no dice quién puede hacerlo.
- **14**, leer una copia: C12 dice que hay copias. No consta dónde.
- **15**, perder la lista: tampoco consta que se pueda recuperar.
- **17**, leer los mensajes del cadete: N4 dice que el celular queda desbloqueado y con los mensajes del mes. Era uno de los dos caminos enteros de tu árbol.

Las cuatro quedan. El agente te suma seis: G2, G3, G5, G7, G10 y G11.

Con tu propio modelo los números van a ser otros. Está bien si cada fila que dejaste o sacaste lleva su constancia. Si tenías las 19 y el árbol, puede que el agente no te sume nada.

## Una respuesta posible

> Sirve para comparar, no para usarlo solo. Sacaría dos filas: la app no guarda tarjetas y el mensaje al cadete no lleva teléfonos. Agregaría el celular del cadete, las copias y quién puede cambiar los programas. Revisé cada fila contra las constancias.

## Diferencias frecuentes

| Si te pasó esto | Mirá esto |
|---|---|
| Sacaste G1 porque hay TLS | TLS cuida el aviso en el camino. No dice que lo haya mandado la empresa. |
| Sacaste G2 porque la cuenta del cocinero no puede | Eso frena a una cuenta. La frase dice «alguien». |
| Sacaste G11 o G12 porque no consta | Que falte un dato deja la pregunta abierta. No refuta. |
| Corregiste G9: «teléfonos» por «direcciones» | Muy bien. Es otra amenaza, la 17, y esa sí queda. La frase original se saca. |
| Pusiste «queda abierta, en parte» en G5, G6, G8 o G12 | Vale si nombraste la constancia, como en la clase 11: C3 en G5, C11 en G6, C8 en G8 y, en G12, que la página muestra solo número de pedido y estado (F2). Siguen abiertas. |
