**Ayuda permitida:** Sin ayuda. Trabajá a mano, con lápiz, y solo con estas constancias.

# La app de pedidos de La Hornalla

## Las piezas (36 min)

**Caso ficticio.** La Hornalla es una rotisería de barrio que recibe pedidos por una página web. Te piden un diagrama de flujo de datos de la app para poder revisarla. Estas son las constancias. Cada una lleva un código para citarla.

| Código | Constancia |
|---|---|
| C1 | La clienta abre la página en su celular y ve el menú con precios. Envía los productos elegidos, su nombre, su teléfono y su dirección. No necesita una cuenta. |
| C2 | El programa de toma de pedidos recibe ese envío. Lee productos y precios en el menú, calcula el importe, le asigna un número al pedido y lo guarda en la lista de pedidos. |
| C3 | Ese programa le manda a la empresa de pagos el número de pedido y el importe. La empresa le devuelve un enlace de pago y el programa se lo pasa a la clienta. Ella carga la tarjeta en la página de la empresa. Después, la empresa le avisa al programa el número de pedido y si el pago se aprobó o se rechazó. El programa anota ese resultado en la lista de pedidos. |
| C4 | La clienta puede volver a la página para ver el número y el estado de su pedido. El programa los busca en la lista de pedidos. |
| C5 | El cocinero entra al programa de cocina y reparto desde una tablet, con usuario y contraseña. El programa lee de la lista el número, los productos, el nombre y la dirección de los pedidos pagados. En la tablet muestra solo el número y los productos. |
| C6 | Cuando el cocinero marca un número como listo, el programa de cocina y reparto anota ese estado en la lista de pedidos. También le manda al cadete un mensaje de texto con el número, el nombre y la dirección. El cadete trabaja por su cuenta y usa su propio celular. |
| C7 | La encargada entra al programa de administración desde una computadora, con usuario y contraseña. El programa lee los pedidos completos del día y se los muestra, con teléfono y dirección. La encargada también envía cambios de productos y precios, y el programa los escribe en el menú. Para ver cómo quedó, ella abre la página como cualquier clienta. |
| C8 | Los programas de cocina y de administración leen la lista de cuentas para comprobar usuario y contraseña. La cuenta del cocinero no abre administración. |
| C9 | Los tres programas y las tres listas (pedidos, menú y cuentas) están en un servidor alquilado en otra ciudad. Lo administra la rotisería. |
| C10 | El celular de la clienta, la tablet, la computadora y la empresa de pagos se comunican con el servidor por internet, con TLS. |
| C11 | Los pedidos que llegan por teléfono se anotan en un cuaderno. No se cargan en la app. |
| C12 | La programadora dijo: «Hay copias de la lista de pedidos». No consta dónde están, qué programa las hace ni quién puede leerlas. |
| C13 | No consta quién crea o cambia las cuentas del personal, ni con qué programa. |

**Primero, tu predicción (6 de los 36 minutos).** Leé las constancias una vez y tapalas. Escribí cuántas piezas esperás dibujar de cada tipo (E, P y D) y a qué lugares creés que llega la dirección de la clienta. No borres esa hoja.

**Después, la lista de piezas (30 minutos restantes).** Destapá las constancias y completá una fila por pieza. Todavía no dibujes flechas.

| Código | Nombre | Tipo | Constancia | Por qué es de ese tipo |
|---|---|---|---|---|
| | | | | |

Agregá dos listas cortas:

- **Afuera del diagrama:** lo que aparece en las constancias y no es parte de la app, con la razón.
- **Preguntas abiertas:** lo que haría falta saber y no consta.

**Para retomar:** guardá la predicción, la tabla y las dos listas. Dejá a mano las constancias C1 a C13: las vas a usar en los dos tramos que siguen.
