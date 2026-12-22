# Referencia: raíz y lugares

**Caso ficticio: La Hornalla.**

**Tres lecturas posibles.** Quedarse con la comida o con el dinero: se pierde mercadería. Borrar la lista: se pierde la disponibilidad. Llevarse una copia de los datos: se pierde la confidencialidad, y la lista sigue en su lugar. La dueña habla de la última.

**La raíz.** *Tener, sin permiso, el nombre y la dirección de todos los pedidos pagados del día.*

- «Tener»: alcanza con una copia.
- «Sin permiso»: la encargada ve esos datos por su trabajo. Eso no es la raíz.
- «Todos»: leer un solo pedido también es un problema, pero es otro árbol, con otro daño.
- «Pagados»: son los que se preparan y se entregan.

Tu frase puede ser otra. Tiene que permitirte decir de cada rama si llega o no llega.

## Lugares

| Lugar | Flujo | ¿Nombre y dirección? | ¿De cuántos pedidos? |
|---|---|---|---|
| P1 Toma de pedidos | F1, F6 | Sí | De a uno, cuando entran |
| D1 Pedidos | F6 | Sí | De todos |
| P2 Cocina y reparto | F8 | Sí | De todos los pagados |
| E3 Cocinero, en la tablet | F11 | No: número y productos | — |
| E5 Cadete, en su celular | F12 | Sí | Uno por mensaje; todos, si al cierre conserva los mensajes |
| P3 y E4 Encargada | F15, F14 | Sí | De todos |
| Las copias | Q1 | No consta qué traen | No consta |
| P1, cuando muestra el estado | F7, F2 | No: número y estado | — |

**La lista entera consta en cuatro lugares:** D1, P2, P3 con la encargada, y el celular del cadete al cierre. De las copias no consta. Si contaste P3 y la encargada por separado, son cinco.

**Lo que más se pasa por alto es el cadete.** Cada mensaje lleva un solo pedido. A la noche, si no borró nada, su celular tiene la lista entera. Los pedidos que todavía no se marcaron como listos no tienen mensaje: por eso hay que mirar el cierre del día.

**Lo que más se agrega de más es la tablet.** El programa lee la dirección (F8), pero no la muestra (F11).
