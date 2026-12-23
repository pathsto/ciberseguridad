# Referencia: doce filas

**Caso ficticio: La Hornalla.**

| N.º | Lugar | Categoría | Qué podría pasar | ¿Consta un control? | Qué falta preguntar |
|---|---|---|---|---|---|
| 7 | P2 | Spoofing | El cadete recibe un mensaje que parece de la rotisería y no lo mandó P2 | No consta | ¿Cómo reconoce el cadete un mensaje verdadero? |
| 8 | P2 | Tampering | Alguien sin permiso cambia el programa P2 | No consta. C9 dice quién administra el servidor, no quién puede cambiar los programas | ¿Quién puede cambiarlos y cómo se notaría? |
| 9 | P2 | Repudiation | La rotisería dice que P2 no mandó un aviso que el cadete asegura haber recibido, y nadie puede mostrar si P2 lo mandó | En parte. C6: queda anotado «listo» | ¿Se anota también que el mensaje se envió, a qué número y cuándo? |
| 10 | P2 | Information disclosure | La tablet muestra la dirección, que el cocinero no necesita | Sí, C5: muestra solo número y productos. Lo dijeron; no hay prueba | ¿Se miró la tablet con un pedido real de prueba? |
| 11 | P2 | Denial of service | P2 deja de responder: la cocina no ve los pedidos y el cadete no recibe avisos, aunque la página siga tomando pedidos | No consta | ¿Cómo se entera la cocina de que hay pedidos sin ver? |
| 12 | P2 | Elevation of privilege | P2 toma como orden un texto que escribió la clienta y hace algo que ella no puede pedir | No consta | ¿Trata P2 el nombre y la dirección solo como texto? |
| 13 | D1 | Tampering | Alguien sin permiso cambia la dirección o el pago de un pedido guardado | En parte. C2, C3 y C6 dicen qué escriben P1 y P2 | ¿Puede cada programa cambiar solo lo suyo? ¿Puede escribir alguien más? |
| 14 | D1 | Information disclosure | Alguien ajeno lee la lista, en el servidor o en una copia | En parte. C4, C5 y C7 dicen qué lee cada programa. C12: hay copias | ¿Dónde están las copias y quién las lee? (Q1) |
| 15 | D1 | Denial of service | La lista se pierde o no se puede leer | En parte. C12: hay copias | ¿Alguien probó recuperar los pedidos desde una copia? |
| 16 | F12 | Tampering | La dirección cambia entre P2 y el celular del cadete | No consta. C10 nombra los caminos con TLS y este no está | ¿Qué protege el mensaje en el camino? |
| 17 | F12 | Information disclosure | Otra persona lee el mensaje, en el camino o porque salió hacia otro número | En parte. C6: lleva solo número, nombre y dirección | ¿Qué protege el mensaje en el camino? ¿De dónde sale el número del cadete? (Q5) |
| 18 | F12 | Denial of service | El mensaje no llega | No consta | ¿Cómo se entera la cocina de que no llegó? |

Quedan una en «Sí», cinco en «En parte» y seis en «No consta». Con las del tramo anterior, 18 filas: dos, siete y nueve.

F12 es el único flujo hacia afuera que no figura en C10. No hay ninguna fila de F12 en «Sí», y tampoco de D1.

## Lo que hacía dudar

- **Fila 7 y la tablet.** El cocinero se conecta con TLS (C10), que le permite comprobar el servidor. El mensaje de texto va por otro camino.
- **Fila 9.** Acá se niega algo que hizo P2. Un programa no miente: alguien habla por él. Si escribiste que el cadete niega haber recibido el aviso, también es Repudiation, pero va en E5.
- **Fila 12.** El hecho es que P2 haga algo que la clienta no puede pedir: el permiso es lo que se pierde. Si escribiste «alguien sin cuenta usa P2», también es Elevation of privilege, y C8 dice que se comprueba usuario y contraseña.
- **Filas 14 y 15.** La copia aparece en las dos. Ayuda a no perder la lista y agrega un lugar donde leerla. No sabemos si cumple lo primero ni quién llega a lo segundo.
- **Filas 13 y 16.** Las dos hablan de la dirección. En una está guardada; en la otra, viajando. Lo que se compruebe en D1 no dice nada del camino.

## Si tu fila es distinta

Entre «En parte» y «No consta» decide la razón. Decir qué hace un programa no prueba que otro no pueda hacerlo. Si por eso pusiste «No consta» en las filas 4, 9, 13, 14 o 17, vale. Tus totales pueden ser otros. No vale un «Sí» sin constancia ni un «no aplica» sin una razón.

Si encontraste otro hecho para el mismo lugar y categoría, agregalo. La referencia muestra uno por casilla; no son los únicos.
