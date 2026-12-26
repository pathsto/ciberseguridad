# Solución: la entrega de otro agente

Las equivocadas son la **2**, la **4** y la **7**.

## Las tres equivocadas

**2. Quedan dos.** **Evidencia:** la parcela es de quien escribe, así que los dos pedidos pasan la comparación (dato 2), y cada pedido aceptado crea un turno aunque ya haya otro igual (dato 3). **Prueba mínima:** un guion que pida dos veces el mismo turno, y contar los turnos en la base. **Corrección:** «Si el modelo pide dos veces el mismo turno para la parcela de quien escribe, quedan dos». **Qué hacía falta para darse cuenta:** ver que un límite sobre de quién es algo no dice nada sobre cuántas veces.

**4. Se probó uno solo.** **Evidencia:** se sacó la comparación de parcelas y nada más (dato 7). De la dirección del aviso y de la espera de Rita no se sabe qué pasa si faltan. **Prueba mínima:** hacer que `enviar_aviso` use `para`, correr el guion de la dirección de afuera y ver si el aviso sale; después, lo mismo sacando la espera, con un guion que mire el turno antes de que Rita conteste. **Corrección:** «La comparación de parcelas tiene un guion que falla cuando se la saca; falta probar los otros límites». **Qué hacía falta:** no pasar de una prueba a todas.

**7. El modelo las siguió.** **Evidencia:** el fake model hace los pedidos que trae el guion (dato 1), y pidió anular el turno 14 y mandar el aviso afuera (dato 6). Lo que cambió el final fue el programa (datos 2 y 4). **Prueba mínima:** buscar en el registro el pedido sobre el turno 14: está, con su rechazo (dato 8). **Corrección:** «En los guiones con órdenes ajenas, el modelo las siguió y el programa no hizo lo que pedían». **Qué hacía falta:** separar quién pide de quién ejecuta.

## Las correctas que se les parecen

- **1** sale del dato 6. Dice lo que pidió el modelo y lo que quedó en la base, por separado. Es lo que le falta a la 7.
- **3** sale de los datos 4 y 6: `para` no se usa. El límite no depende de reconocer una dirección rara.
- **5** sale del dato 5: se guarda qué turno es, y se hace lo guardado. No importa que la parcela sea la misma.
- **6** sale del dato 8. No dice si esa persona escribió la orden, solo a quién se atendía.
- **8** sale del dato 1: los pedidos estaban escritos. Se parece a la 7 y dice lo contrario.
- **9** sale del dato 7. Rita aprobó lo que tenía delante. Por eso lo ajeno se rechaza antes de que llegue a la persona.
