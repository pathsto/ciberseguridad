# Referencia de La Volea

**Caso ficticio.** Seis filas, una por cada cosa que contó la dueña. Hay más: estas son las que tienen algo dicho.

| N.º | Lugar | Categoría | Qué podría pasar | ¿Consta un control? | Qué falta preguntar |
|---|---|---|---|---|---|
| 1 | F2 | Information disclosure | Cualquiera ve el nombre, el teléfono y el horario de quien reservó | No consta ninguno. Sí consta que la página los muestra | ¿Los jugadores saben que se publica? ¿Hace falta el teléfono para cambiar turnos? |
| 2 | E2 | Repudiation | Un empleado niega una cancelación y nadie puede mostrar quién fue | En parte: queda la cuenta y la hora. No distingue a los tres | ¿Se puede dar una cuenta a cada uno? |
| 3 | E4 | Spoofing | Otro manda un consumo con el nombre de Luz Norte | No consta. El nombre lo escribe quien manda | ¿Qué comprueba P2, además del nombre? |
| 4 | P2 | Elevation of privilege | La cuenta «mostrador» cambia precios | Sí: se probó el martes y no dejó | ¿Se repite la prueba cuando cambia el programa? |
| 5 | P1 | Denial of service | La página se cae y nadie puede reservar | En parte: la hoja impresa permite jugar lo ya reservado, no reservar | ¿Quién se entera de la caída y cómo se toman reservas mientras tanto? |
| 6 | D1 | Tampering | Alguien sin permiso cambia o borra una reserva guardada | No consta | ¿Quién puede escribir la agenda sin usar los programas? |

En estas seis hay un solo «Sí», y tiene una prueba. Si agregaste que alguien lea o cambie F13 en el camino, también es «Sí», por TLS: la dueña lo dijo, nadie lo probó.

## Los criterios que hacían dudar

- **La cuenta compartida no es Spoofing.** Los tres la usan con permiso: que uno entre con ella no es hacerse pasar por otro. Lo que falta es poder mostrar quién fue. Si un extraño usara la cuenta, esa sería otra fila, de Spoofing en E2.
- **«Nadie hackeó nada» no saca la fila 1.** El dato llega a quien no debería, porque la página se hizo así. Que se haya decidido a propósito se anota; quienes dejaron su teléfono pueden no saberlo.
- **Lo que ya pasó no sale de la lista.** Las filas 1, 2 y 5 cuentan algo que ya pasó. Siguen porque puede volver a pasar o, como en la 1, sigue pasando. La lista no es de sospechas: anota qué se puede perder y qué lo frena. Que haya ocurrido va en la nota.
- **TLS no contesta la fila 3.** Protege el mensaje en el camino. No dice quién lo mandó, salvo que P2 lo compruebe.
- **La hoja impresa cubre una parte.** Es fácil anotarla como un «Sí» porque el domingo se jugó.

## Una nota posible

«Ya pasó: los teléfonos se ven en la página; un turno se canceló el sábado desde “mostrador”; el domingo nadie pudo reservar. Podría pasar: que alguien imite a Luz Norte o cambie la agenda. No se sabe: quién canceló, por qué se cayó la página ni quién puede escribir la agenda sin los programas. Que un empleado cambie precios tiene un control probado el martes.»

No pueden faltar estos seis hechos, porque la dueña los contó o dijo que no los sabe: los teléfonos a la vista, la cancelación que nadie puede atribuir, el mensaje que cualquiera podría firmar como Luz Norte, los precios con la cuenta «mostrador», la página caída y la agenda que quizá se cambie por fuera. Podés haberlos escrito con otras palabras o en más filas.

Tu lista vale con otras filas si cada una nombra un lugar, un hecho y su constancia. Si escribiste que un empleado mintió o que la caída fue un ataque, sacalo: ninguna constancia lo dice.
