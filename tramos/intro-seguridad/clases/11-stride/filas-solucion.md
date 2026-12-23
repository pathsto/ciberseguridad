# Referencia: seis filas

**Caso ficticio: La Hornalla.** Tus palabras pueden ser otras. Compará el hecho, la constancia y lo que falta.

| N.º | Lugar | Categoría | Qué podría pasar | ¿Consta un control? | Qué falta preguntar |
|---|---|---|---|---|---|
| 1 | E2 | Spoofing | Alguien que no es la empresa de pagos avisa que un pedido está pagado | No consta | ¿Cómo comprueba P1 que el aviso de F4 viene de la empresa? (Q3) |
| 2 | D2 | Tampering | Alguien sin permiso cambia un precio guardado | En parte. C7: lo escribe P3. C8: la cuenta del cocinero no abre P3 | ¿Algún otro programa o persona puede escribir el menú? |
| 3 | E4 | Repudiation | La encargada niega un cambio de precio y nadie puede mostrar quién lo hizo | No consta | ¿Queda anotado qué cuenta cambió qué precio y cuándo? ¿Quién puede borrar esa anotación? |
| 4 | F2 | Information disclosure | Alguien ve el estado de un pedido que no es suyo | En parte. C4: muestra número y estado del pedido | ¿Cómo sabe P1 qué pedido mostrarle a quien vuelve? (Q4) |
| 5 | P1 | Denial of service | El programa deja de responder y nadie puede pedir por la página | No consta | ¿Quién se entera si se cae y qué se hace mientras tanto? |
| 6 | P3 | Elevation of privilege | La cuenta del cocinero logra hacer algo reservado a la encargada | Sí, C8: esa cuenta no abre administración. Lo dijeron; nadie mostró una prueba | ¿Se probó? ¿Cuándo? |

Quedan una en «Sí», dos en «En parte» y tres en «No consta».

## Lo que hacía dudar

- **Fila 1 y TLS.** C10 dice que la empresa se comunica por internet con TLS. Eso cuida el aviso en el camino. TLS siempre permite comprobar el servidor; comprobar al que se conecta es opcional, y ninguna constancia dice que se haga.
- **Fila 3.** C8 dice que se comprueba el usuario al entrar. Es un comienzo, pero no dice que el cambio quede anotado con ese usuario. Si pusiste «En parte» con esa razón, tu fila vale.
- **Fila 4.** C4 limita qué se ve. No dice cómo se evita que lo vea otra persona. Si tu hecho es que alguien lea F2 en el camino, C10 da un «Sí», dicho y no probado. Es otra fila: TLS no decide a quién le responde P1.
- **Fila 5.** El cuaderno (C11) permite tomar pedidos por teléfono. Ayuda al negocio, pero no evita que la página se caiga ni avisa. Si pusiste «En parte» y explicaste eso, vale.
- **Fila 6.** Si escribiste «alguien usa la clave de la encargada», eso es Spoofing en E4. Acá la cuenta es la propia y el permiso es de más.

## Si tu fila es distinta

Vale si cumple tres cosas: el hecho pierde lo que dice la categoría, ocurre en ese lugar y la constancia citada dice lo que afirmás. En la fila 2, por ejemplo, también sirve «se borra un producto del menú sin permiso».

Entre «En parte» y «No consta» decide la razón. Decir qué hace un programa no prueba que otro no pueda hacerlo. Si por eso pusiste «No consta» en la fila 4 y nombraste Q4, vale. Tus totales pueden ser otros. No vale un «Sí» sin constancia ni un «no aplica» sin una razón.

Tampoco vale completar un hueco con lo que suele hacerse. «Seguro que guarda un historial» no es una constancia.
