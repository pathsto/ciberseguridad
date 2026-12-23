**Ayuda permitida:** Sin ayuda. Usá el diagrama de La Hornalla (clase 10), las tablas de esta página y la primera lectura.

# Por dónde entra el texto ajeno

## El asistente de La Hornalla (30 min)

**Caso ficticio: La Hornalla.** La rotisería sumó un agente a su app de pedidos. Se llama Asistente y es una pieza nueva, P4. Todas las noches, después del cierre, la encargada le da el mismo encargo:

> Armame el resumen del día: cuántos pedidos hubo, qué productos salieron, qué indicaciones se repiten y qué dicen las opiniones nuevas. Marcá como agotados en la carta los productos que faltan. Avisame cuando el resumen esté listo.

Los códigos A son de esta clase:

| Código | Constancia |
|---|---|
| A1 | El pedido tiene un campo nuevo, «indicaciones». La clienta escribe ahí lo que quiere, hasta 200 letras. Viaja en F1 y se guarda con el pedido en F6. |
| A2 | P4 y su modelo corren en el servidor de la rotisería. Para funcionar no le mandan nada a otra empresa. |
| A3 | Las opiniones están en el sitio de otra empresa. Cualquiera puede escribir una. |
| A4 | El cocinero tilda en la tablet los productos que faltan. Es una lista fija de casilleros: no se puede escribir texto. Se guarda en D4 Faltantes. |
| A5 | El resumen se guarda en D5 Resúmenes. La encargada lo lee en administración (P3). |

Y estos son los flujos de P4, según las herramientas que tiene conectadas:

| Flujo | De → a | Datos | Herramienta |
|---|---|---|---|
| F19 | D1 Pedidos → P4 | Pedidos completos del día: número, productos, importe, nombre, teléfono, dirección, resultado del pago, indicaciones | H1 Leer pedidos |
| F20 | E6 Sitio de opiniones → P4 | Texto de las opiniones | H2 Leer opiniones |
| F21 | D4 Faltantes → P4 | Productos tildados | H3 Leer faltantes |
| F22 | P4 → D5 Resúmenes | El resumen | H4 Guardar resumen |
| F23 | P4 → D2 Menú | Cualquier cambio: nombres, descripciones, precios, agotados | H5 Cambiar la carta |
| F24 | P4 → E7 Cualquier celular | Un mensaje desde la cuenta de la rotisería: el modelo elige número y texto | H6 Enviar mensaje |
| F25 | P4 → E8 Cualquier sitio | La dirección que el modelo quiere abrir | H7 Abrir página |
| F26 | E8 → P4 | El contenido de esa página | H7 Abrir página |

Cómo llegan los tildes a D4 y cómo lee P3 el resumen no llevan código acá: alcanza con A4 y A5.

De los flujos anteriores vas a necesitar cuatro: F1 (clienta → toma de pedidos), F6 (toma de pedidos → pedidos), F5 (menú → toma de pedidos) y F2 (toma de pedidos → clienta, que incluye la carta con los precios).

**1. Predecí (3 min).** Anotá por cuántas herramientas le puede llegar texto ajeno al modelo. No lo borres.

**2. Dibujá (12 min).** Hacé un diagrama chico, a mano: P4 en el centro y las piezas con las que se comunica. Agregá el camino de F1 y F6 hasta D1, y el de F5 y F2 desde D2. Rotulá cada flecha con su código.

**3. Seguí el texto hacia atrás (12 min).** Para cada cosa que P4 lee, buscá quién la escribió.

| Lo que lee P4 | Flujo | Quién lo escribió, y por qué camino llegó | ¿Texto ajeno? |
|---|---|---|---|
| | | | |

**4. Cerrá (3 min).** F19 sale de una lista propia y no cruza el límite del servidor. Escribí en dos líneas si eso lo vuelve confiable.

Escribí la tabla y las dos líneas en el campo de resultado. Recién entonces abrí la referencia. Si te trabaste con un flujo, anotá la duda y seguí: la referencia la contesta.

**Para retomar:** guardá el diagrama con las entradas de la referencia marcadas. Es el que usan los próximos tramos.
