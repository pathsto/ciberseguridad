# Referencia completa del diagrama

**Caso ficticio: La Hornalla.** Esta es la versión que usa la clase 11. Las piezas y los 18 flujos son los del tramo anterior. Acá se suman los límites.

![Diagrama con dos cajas de línea cortada. L1, Servidor de la rotisería, encierra P1, P2, P3, D1, D2 y D3. L2, Personal con cuenta, está dentro de L1 y encierra P2, P3 y D3. Las cinco entidades externas quedan afuera de L1. Los cruces de F1 a F18 están en la tabla.](img/pedidos-limites.svg)

## Límites

| Código | Nombre | Encierra | Qué cambia | Constancia |
|---|---|---|---|---|
| L1 | Servidor de la rotisería | P1, P2, P3, D1, D2, D3 | Quién controla la pieza: adentro, la rotisería; afuera, otras personas y empresas | C9 |
| L2 | Personal con cuenta | P2, P3, D3 | Quién tiene permiso: a P1 le escribe cualquiera; a P2 y P3 se entra con cuenta | C1, C5, C7, C8 |

D1 y D2 quedan afuera de L2 porque también los usa P1, que atiende a cualquiera. D3 queda adentro: solo la leen P2 y P3.

## Tabla de cruces

| Flujo | De → a | L1 | L2 |
|---|---|---|---|
| F1 | E1 → P1 | Entra | — |
| F2 | P1 → E1 | Sale | — |
| F3 | P1 → E2 | Sale | — |
| F4 | E2 → P1 | Entra | — |
| F5 | D2 → P1 | — | — |
| F6 | P1 → D1 | — | — |
| F7 | D1 → P1 | — | — |
| F8 | D1 → P2 | — | Entra |
| F9 | P2 → D1 | — | Sale |
| F10 | E3 → P2 | Entra | Entra |
| F11 | P2 → E3 | Sale | Sale |
| F12 | P2 → E5 | Sale | Sale |
| F13 | E4 → P3 | Entra | Entra |
| F14 | P3 → E4 | Sale | Sale |
| F15 | D1 → P3 | — | Entra |
| F16 | P3 → D2 | — | Sale |
| F17 | D3 → P2 | — | — |
| F18 | D3 → P3 | — | — |

- **Solo L1 (4):** F1, F2, F3, F4.
- **Solo L2 (4):** F8, F9, F15, F16.
- **Los dos (5):** F10, F11, F12, F13, F14.
- **Ninguno (5):** F5, F6, F7, F17, F18.

Cruzan al menos un límite 13 de los 18.

## Los seis cruces

| Flujo | Qué cambia al cruzar | Qué habría que comprobar o decidir | ¿Consta? |
|---|---|---|---|
| F1 | Escribe alguien sin cuenta, desde su equipo | Que los productos existan y que el importe salga del menú, no del envío | En parte. C2 dice que P1 lee los precios y calcula el importe. No dice cómo trata el nombre y la dirección. |
| F4 | Avisa otra organización | Que el aviso venga de la empresa de pagos y corresponda a ese pedido | No consta (Q3). |
| F8 | Un texto que escribió la clienta pasa a una zona del personal | Que el nombre y la dirección se traten como texto y nada más | No consta. |
| F12 | Los datos salen hacia un celular ajeno | Que se envíe solo lo que hace falta para entregar | En parte. C6 dice qué lleva: no incluye teléfono, productos ni importe. No dice cuánto tiempo queda el mensaje en ese celular. |
| F13 | Una persona pide entrar a la zona del personal | Que la cuenta sea válida y que esa cuenta pueda usar administración | Sí, C8. Es lo que se dice; nadie mostró una prueba. |
| F16 | Un cambio hecho por la encargada llega a una lista que después ve cualquiera | Que solo una cuenta de administración pueda escribir el menú | Consta que P3 escribe el menú (C7) y que la cuenta del cocinero no abre P3 (C8). No consta si otro programa también puede escribirlo. |

**El que no sale del servidor es F8.** (F16 tampoco sale, pero lleva lo que escribió la encargada, que tiene cuenta.) El nombre y la dirección los escribió la clienta en F1, quedaron en D1 y recién en F8 entran en la zona del personal. Que estén guardados en una lista propia no cambia quién los escribió. F15 repite la situación hacia P3.

## Otra respuesta defendible

C8 dice que la cuenta del cocinero no abre administración. Entonces también cambia quién tiene permiso entre P2 y P3, y podrías agregar un L3 alrededor de P3. Lo cruzarían F13, F14, F15, F16 y F18. No cambia ninguna pieza ni ningún flujo. La consigna pidió tratar al personal como un solo grupo para que todos lleguen al mismo diagrama: para la clase 11 usá L1 y L2.

Si dejaste D3 afuera de L2, F17 y F18 también lo cruzan: 6 flujos cruzan solo L2 y 3 no cruzan ninguno. La regla de los data stores lo pone adentro, porque los únicos procesos que consta que lo usan son P2 y P3. No se sabe quién lo escribe (Q2): si fuera un programa de afuera de L2, habría que sacarlo. Para la clase 11, dejalo adentro.

En cambio, estas líneas no se sostienen:

- **Un límite por ciudad.** El servidor está lejos, pero lo administra la rotisería (C9).
- **La tablet adentro de L1 porque está en la cocina.** L1 encierra lo que está en el servidor. Lo que llega de la tablet lo escribe una persona.
- **Ningún límite en los flujos con TLS.** C10 habla del camino. No dice nada de quién escribe ni de sus permisos.

## Alcance y límites de esta referencia

Representa solo lo que dicen C1 a C13. Q1 a Q5 siguen abiertas y acompañan al diagrama. No demuestra que la app funcione así ni que los controles existan.
