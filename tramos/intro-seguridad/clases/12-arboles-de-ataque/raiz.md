**Ayuda permitida:** Sin ayuda. Usá tu diagrama de La Hornalla (clase 10) y las tablas de esta página.

# Los pedidos del día

## La raíz y los lugares (25 min)

**Caso ficticio: La Hornalla.** La dueña de la rotisería te pide ayuda: «Quiero saber cómo nos podrían robar los pedidos del día y qué arreglo primero». Vas a trabajar sobre el diagrama, en papel. No se prueba nada en ningún sistema.

Estos son los flujos que importan acá, con los códigos de siempre:

| Flujo | De → a | Datos |
|---|---|---|
| F1 | E1 Clienta → P1 Toma de pedidos | Productos, nombre, teléfono, dirección |
| F2 | P1 → E1 | Menú, enlace de pago, número y estado del pedido |
| F6 | P1 → D1 Pedidos | Pedido completo y resultado del pago |
| F7 | D1 → P1 | Número y estado del pedido |
| F8 | D1 → P2 Cocina y reparto | Pedidos pagados: número, productos, nombre, dirección |
| F11 | P2 → E3 Cocinero | Número y productos |
| F12 | P2 → E5 Cadete | Número, nombre, dirección; un mensaje por cada pedido listo |
| F14 | P3 Administración → E4 Encargada | Pedidos completos del día |
| F15 | D1 → P3 | Pedidos completos del día |

Siguen abiertas dos preguntas que importan acá. **Q1:** hay copias de la lista de pedidos y no consta dónde están ni quién las lee. **Q4:** la clienta puede volver a mirar el estado sin tener una cuenta, y no consta cómo sabe P1 qué pedido mostrarle.

**1. Escribí la raíz (10 min).** «Robar los pedidos del día» puede querer decir varias cosas. Anotá dos lecturas distintas y qué se pierde en cada una. La dueña aclara: «No me preocupa la comida. Me preocupa que alguien se quede con los nombres y las direcciones de todos los que compraron». Escribí la raíz en una oración, de modo que diga qué datos, de cuántos pedidos y en qué condición.

**2. Buscá los lugares (15 min).** Antes de mirar flujo por flujo, anotá en cuántos lugares esperás encontrar la lista entera. Después completá la tabla. Incluí las personas y lo que no consta.

| Lugar | Flujo | ¿Tiene nombre y dirección? | ¿De cuántos pedidos? |
|---|---|---|---|
| | | | |

Escribí tu raíz y tu tabla en el campo de resultado. Recién entonces abrí la referencia.

**Para retomar:** copiá la raíz de la referencia en una hoja apaisada, arriba y al centro. Es la que usan los próximos tramos.
