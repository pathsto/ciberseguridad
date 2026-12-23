# Referencia: piezas y flujos

**Caso ficticio: La Hornalla.** Son 11 piezas (5 E, 3 P y 3 D) y 18 flujos. Los límites vienen en el próximo tramo.

![Diagrama sin límites. A la izquierda, E1 Clienta y E2 Empresa de pagos, unidas a P1 Toma de pedidos. En el centro, D1 Pedidos y D2 Menú. A la derecha, P2 Cocina y reparto, D3 Cuentas y P3 Administración, unidas a E3 Cocinero, E5 Cadete y E4 Encargada. Las flechas son F1 a F18, detalladas en la tabla de flujos.](img/pedidos.svg)

## Piezas

| Código | Nombre | Constancia | Por qué |
|---|---|---|---|
| E1 | Clienta, con su celular | C1 | Persona. La página la hizo el comercio, pero el celular es de ella. |
| E2 | Empresa de pagos | C3 | Sistema de otra organización. |
| E3 | Cocinero, con la tablet | C5 | Persona. |
| E4 | Encargada, con la computadora | C7 | Persona. |
| E5 | Cadete, con su celular | C6 | Persona. Solo recibe. |
| P1 | Toma de pedidos | C2, C3, C4 | Programa propio. |
| P2 | Cocina y reparto | C5, C6 | Programa propio. |
| P3 | Administración | C7 | Programa propio. |
| D1 | Pedidos | C2 | Lista guardada. |
| D2 | Menú | C2, C7 | Lista guardada. |
| D3 | Cuentas | C8 | Lista guardada. |

## Flujos

| Flujo | De → a | Datos | Por dónde viaja | Constancia |
|---|---|---|---|---|
| F1 | E1 → P1 | Productos elegidos, nombre, teléfono, dirección | Internet, TLS | C1, C10 |
| F2 | P1 → E1 | Menú con precios; enlace de pago; número y estado del pedido | Internet, TLS | C1, C3, C4, C10 |
| F3 | P1 → E2 | Número de pedido, importe | Internet, TLS | C3, C10 |
| F4 | E2 → P1 | Enlace de pago; número de pedido y pago aprobado o rechazado | Internet, TLS | C3, C10 |
| F5 | D2 → P1 | Productos y precios | Dentro del servidor | C2, C9 |
| F6 | P1 → D1 | Pedido completo: número, productos, importe, nombre, teléfono, dirección; resultado del pago | Dentro del servidor | C2, C3, C9 |
| F7 | D1 → P1 | Número y estado del pedido | Dentro del servidor | C4, C9 |
| F8 | D1 → P2 | Pedidos pagados: número, productos, nombre, dirección | Dentro del servidor | C5, C9 |
| F9 | P2 → D1 | Número y estado «listo» | Dentro del servidor | C6, C9 |
| F10 | E3 → P2 | Usuario y contraseña; número de pedido listo | Internet, TLS | C5, C6, C10 |
| F11 | P2 → E3 | Número y productos | Internet, TLS | C5, C10 |
| F12 | P2 → E5 | Número, nombre, dirección | Mensaje de texto | C6 |
| F13 | E4 → P3 | Usuario y contraseña; cambios de productos y precios | Internet, TLS | C7, C10 |
| F14 | P3 → E4 | Pedidos completos del día | Internet, TLS | C7, C10 |
| F15 | D1 → P3 | Pedidos completos del día | Dentro del servidor | C7, C9 |
| F16 | P3 → D2 | Cambios de productos y precios | Dentro del servidor | C7, C9 |
| F17 | D3 → P2 | Datos de la cuenta para comprobar el ingreso | Dentro del servidor | C8, C9 |
| F18 | D3 → P3 | Datos de la cuenta para comprobar el ingreso | Dentro del servidor | C8, C9 |

## Afuera del diagrama

- **El cuaderno** (C11). Esos pedidos no entran en la app.
- **La tarjeta** (C3). Va de la clienta a la empresa de pagos, sin pasar por ninguna pieza de la rotisería. Es un intercambio entre dos entidades externas.

## Preguntas abiertas

- **Q1.** ¿Dónde están las copias de los pedidos, qué programa las hace y quién las lee? (C12)
- **Q2.** ¿Quién crea y cambia las cuentas, y con qué programa? (C13) Por eso D3 no tiene ninguna flecha de entrada.
- **Q3.** ¿Cómo comprueba P1 que el aviso de F4 viene de la empresa de pagos? Las constancias no lo dicen.
- **Q4.** ¿Cómo sabe P1 qué pedido mostrarle a la clienta que vuelve? C4 no dice qué dato envía, y ella no tiene cuenta (C1).
- **Q5.** ¿De dónde saca P2 el número de celular del cadete para mandarle F12? C6 no lo dice y ninguna flecha de entrada lo lleva.

## Los dos recorridos

- **Dirección.** E1 → P1 → D1 (F1, F6). Desde D1 sigue por dos caminos: P2 → E5 (F8, F12) y P3 → E4 (F15, F14). No llega al cocinero: P2 la lee, pero F11 no la lleva.
- **Teléfono.** E1 → P1 → D1 → P3 → E4 (F1, F6, F15, F14). P2 no lo recibe, así que el cadete tampoco.

## Diferencias frecuentes

| Si te pasó esto | Mirá esto |
|---|---|
| Dibujaste la tarjeta entrando en P1 | C3: se carga en la página de la empresa. |
| Pusiste el servidor o la tablet como pieza | Son equipos. El servidor aloja las piezas; la tablet va con quien la usa. |
| Uniste D1 con E5 | El data store no manda mensajes. Lo hace P2. |
| Le diste una entrada a D3 | Seguramente existe, pero no consta. Va a Q2. |
| Uniste a la encargada con P1 | C7: ahí actúa como cualquier clienta. En este diagrama cada entidad es un papel, no una persona, y ese papel ya es E1. Lo que ve está en F2. |
| Dibujaste las copias como D4 | Falta saber quién escribe y quién lee. Va a Q1. |
| Pusiste la dirección en F11 | C5 distingue lo que el programa lee de lo que muestra. |
| Te quedaron más flechas porque separaste «ver menú» de «ver estado» | Es correcto en otros diagramas. Acá va una flecha por par y sentido: juntalas en F2. |
