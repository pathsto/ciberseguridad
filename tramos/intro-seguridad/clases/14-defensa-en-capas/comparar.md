**Ayuda permitida:** Sin ayuda. Usá tu propio modelo de La Hornalla, las constancias C y N, y las tablas de esta página. Antes de empezar, abrí la primera parte de la práctica de la clase 10 (C1 a C13) y la tercera de la clase 12 (N1 a N7).

# Tu modelo y el de un agente

## Fila contra fila (50 min)

**Caso ficticio: La Hornalla.** La dueña te muestra un modelo de amenazas de su app. «Me lo hizo un agente en un minuto», dice. «¿Lo uso?»

**El modelo del agente es ficticio. Lo escribimos para esta clase, y tiene dos amenazas falsas puestas a propósito.** No hace falta que uses ningún agente. Falsa quiere decir que **no corresponde**: una constancia muestra que lo que nombra no está ahí. La app es la de las clases 10 a 12; el Asistente de la clase 13 no entra en esta práctica.

**1. Prepará el tuyo (8 min).** Antes de leer la tabla del agente, elegí ocho filas de tu lista de la clase 11, con las que hayas agregado o con algún camino de tu árbol de la clase 12. Anotá cuántas esperás encontrar también en la otra lista.

Si no guardaste tu trabajo, usá este modelo. Los números son los de la clase 11:

| N.º | Lugar | Qué podría pasar |
|---|---|---|
| 1 | E2 | Alguien que no es la empresa de pagos avisa que un pedido está pagado |
| 3 | E4 | La encargada niega un cambio de precio y nadie puede mostrar quién lo hizo |
| 4 | F2 | Alguien ve el estado de un pedido que no es suyo |
| 5 | P1 | El programa deja de responder y nadie puede pedir por la página |
| 8 | P2 | Alguien sin permiso cambia el programa |
| 14 | D1 | Alguien ajeno lee la lista de pedidos en una copia |
| 15 | D1 | La lista de pedidos se pierde o no se puede leer |
| 17 | F12 | Alguien lee en el celular del cadete el nombre y la dirección de los pedidos |

**2. Revisá el del agente (30 min).** Dale un veredicto a cada fila: queda abierta, queda con control o no corresponde. Anotá el código que lo decide y si estaba en tus ocho.

| Código | Lugar | Categoría | Qué podría pasar |
|---|---|---|---|
| G1 | E2 | Spoofing | Un aviso de pago que no mandó la empresa de pagos hace que se prepare un pedido sin cobrar |
| G2 | D2 | Tampering | Alguien sin permiso cambia un precio del menú y los pedidos que siguen se cobran mal |
| G3 | E4 | Spoofing | Alguien consigue con un engaño la contraseña de la encargada y ve los teléfonos y las direcciones del día |
| G4 | D1 | Information disclosure | Alguien abre la lista de pedidos y copia los números de tarjeta de las clientas |
| G5 | D1 | Tampering | Alguien sin permiso marca como pagado un pedido que nadie pagó |
| G6 | P1 | Denial of service | Un viernes a la noche la página no responde y se pierden las ventas de varias horas |
| G7 | F12 | Denial of service | El mensaje no le llega al cadete y el pedido queda listo en el mostrador |
| G8 | E4 | Repudiation | La encargada dice que no cambió un precio y no hay cómo saber qué cuenta lo hizo |
| G9 | F12 | Information disclosure | Alguien lee los mensajes del cadete y arma una lista con los teléfonos de las clientas |
| G10 | D3 | Tampering | Alguien sin permiso se crea una cuenta del personal y entra con ella |
| G11 | P2 | Elevation of privilege | El programa toma como una orden lo que una clienta escribió en el campo de la dirección |
| G12 | F2 | Information disclosure | Alguien consulta el número y el estado de un pedido ajeno |

Para comprobar qué dato pasa por cada lugar, estos son los flujos de siempre:

| Flujo | De → a | Datos |
|---|---|---|
| F1 | E1 → P1 | Productos, nombre, teléfono, dirección |
| F2 | P1 → E1 | Menú con precios; enlace de pago; número y estado del pedido |
| F3 | P1 → E2 | Número de pedido, importe |
| F4 | E2 → P1 | Enlace de pago; número de pedido y pago aprobado o rechazado |
| F5 | D2 → P1 | Productos y precios |
| F6 | P1 → D1 | Número de pedido, productos, importe, nombre, teléfono, dirección; resultado del pago |
| F7 | D1 → P1 | Número de pedido y estado |
| F8 | D1 → P2 | Pedidos pagados: número de pedido, productos, nombre, dirección |
| F9 | P2 → D1 | Número de pedido y estado «listo» |
| F10 | E3 → P2 | Usuario y contraseña; número de pedido listo |
| F11 | P2 → E3 | Número de pedido y productos |
| F12 | P2 → E5 | Número de pedido, nombre, dirección |
| F13 | E4 → P3 | Usuario y contraseña; cambios de productos y precios |
| F14 | P3 → E4 | Pedidos completos del día |
| F15 | D1 → P3 | Pedidos completos del día |
| F16 | P3 → D2 | Cambios de productos y precios |
| F17, F18 | D3 → P2, P3 | Datos de la cuenta para comprobar el ingreso |

Si después de una vuelta no encontraste dos, tomá cada fila, subrayá el dato que nombra y buscalo en el flujo o en la constancia de ese lugar. Si marcaste más de dos, releé las tres razones que no alcanzan para sacar una fila.

**3. Mirá al revés (7 min).** ¿Qué hay en tu lista que el agente no nombra? Para cada fila, decidí si la dejás y con qué constancia.

**4. Contestale a la dueña (5 min).** Cuatro líneas: si lo usarías solo o para comparar, qué sacarías, qué agregarías y cómo lo comprobaste.

Escribí los veredictos, las dos falsas con su constancia y la respuesta en el campo de resultado. Recién entonces abrí la referencia.

**Para retomar:** guardá tu lista unida: lo tuyo, más lo que quedó del agente. En la parte que sigue vas a buscar sus controles.
