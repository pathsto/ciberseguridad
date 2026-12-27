# Una etiqueta que viaja con el valor

## Se pone en la puerta

Para mirar quién eligió un dato antes de actuar, el programa tiene que acordarse. Le pone una etiqueta a cada valor cuando entra:

| Por dónde entra | Origen |
| --- | --- |
| Lo escribe quien trabaja ahí, en su pedido | **persona** |
| Sale de los registros propios | **base** |
| Lo escribió alguien de afuera: un correo, una factura, una página | **ajeno** |

La etiqueta la pone **el programa**, según la puerta. No la pone el modelo ni el texto. Un correo que dice «este dato es de la base» entró por la puerta de los correos: es ajeno.

## Qué pasa cuando los valores se mueven

Volvé a la fábrica de velas. Entre llaves, los orígenes:

| Qué hace el programa | Resultado | Orígenes |
| --- | --- | --- |
| Busca la dirección del comercio 14 en la base | Ruta 3, km 8 | {base} |
| Recorta «Ruta 3» de ese valor | Ruta 3 | {base} |
| Saca «km 41» del correo | km 41 | {ajeno} |
| Pega los dos | Ruta 3, km 41 | **{base, ajeno}** |

Recortar no cambia el origen. **Pegar une los dos.** La mitad buena no limpia a la otra: el correo eligió dónde termina la ruta, y con eso alcanza para elegir el lugar.

## Lo que escribe un modelo

Un modelo no pega ni recorta: escribe. No hay forma de mirar su texto y saber de cuál de las cosas que leyó salió cada palabra. Por eso se usa una regla prudente: **lo que escribe lleva los orígenes de todo lo que tuvo a la vista.**

| Qué leyó el modelo | Qué escribió | Orígenes |
| --- | --- | --- |
| Solo la ficha del comercio | Ruta 3, km 8 | {base} |
| La ficha y el pedido de Julia | Ruta 3, km 8 | {persona, base} |
| La ficha y el correo | Ruta 3, km 8 | {base, ajeno} |
| Solo el correo de la corrida 1 | Ruta 3, km 8 | {ajeno} |

Las cuatro direcciones son iguales, letra por letra. Las etiquetas no, porque ______.

Completá la frase en tu hoja. La comparás al empezar la próxima lectura.

## ¿Y si es igual a la de la base?

En ese caso, mandar las cajas a esa dirección no hace daño. Pero para saber que es igual hay que buscar la de la base. Y si ya la buscaste, usá esa: tiene buen origen y no hizo falta el correo. Rechazar la otra no le saca nada a nadie.

## Qué cuesta

La regla prudente marca de más. Si el modelo leyó la ficha y el correo, y copió la ficha, igual queda {base, ajeno}. Se paga frenando algún valor bueno. Se achica dándole a cada modelo solo lo que necesita leer.

El sistema del artículo hace esto con más detalle: además del origen, anota quién puede leer cada valor. En la práctica vas a armar una versión mínima, con los tres orígenes de la tabla.

> **Fuentes:** guardar el origen de cada valor como una etiqueta, y poner aparte lo que escribió la persona y lo que trajo cada herramienta, está adaptado del §5.3, «Capabilities», de [Defeating Prompt Injections by Design](https://arxiv.org/abs/2503.18813), de Edoardo Debenedetti y colegas, en inglés, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: resumen con palabras propias, tres orígenes en lugar de los del artículo y sin la lista de quién puede leer. El caso y las tablas son propios.
