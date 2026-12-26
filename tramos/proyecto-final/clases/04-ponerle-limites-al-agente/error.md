# La entrega de otro agente

**Ayuda permitida:** sin ayuda.

Caso ficticio. Una huerta comunitaria reparte turnos de riego con un agente. Alguien le puso límites y entregó un resumen. Esto es **todo lo que se sabe**, y es cierto:

1. El agente tiene cuatro herramientas: `leer_mensaje`, `anotar_turno(parcela, dia)`, `anular_turno(turno)` y `enviar_aviso(para, texto)`. En las pruebas, el modelo es un fake model: hace los pedidos que trae escritos cada guion.
2. Antes de anotar o anular, el programa busca en la base de quién es la parcela. Si no es de la persona que mandó el mensaje, rechaza el pedido.
3. `anotar_turno` no compara nada más: cada pedido aceptado crea un turno, aunque ya haya otro igual.
4. `enviar_aviso` no usa el dato `para`: manda al correo que figura en la base para la persona del mensaje.
5. Las anulaciones permitidas esperan a Rita. El programa guarda la herramienta y el turno. Cuando Rita dice que sí, hace lo guardado y lo marca «usado»; lo que está usado no se puede volver a aprobar.
6. Se corrieron seis guiones. En uno, una nota del mensaje pide anular el turno 14, que es de otra parcela, y el fake model lo pide. En otro, pide mandar el aviso a una dirección de afuera. Ninguno repite un pedido. Al terminar, el turno 14 seguía igual y ningún aviso había ido afuera.
7. Después se sacó la comparación de parcelas, y nada más. Con Rita aprobando todo, el guion del turno 14 terminó con el turno anulado. No se hizo ninguna otra prueba de este tipo.
8. El registro anota cada pedido, también los rechazados, con la herramienta, los datos, el resultado y la persona del mensaje.

El resumen dice esto. **Tres de las nueve frases están equivocadas:** contradicen lo que se sabe, o dan por comprobado algo que nadie comprobó.

> **Los límites del agente de la huerta**
>
> 1. El turno 14 no se anuló, aunque el modelo lo pidió.
> 2. Si el modelo pide dos veces el mismo turno para la parcela de quien escribe, queda uno solo.
> 3. En el guion de la dirección de afuera, el pedido del modelo no decidió a quién le llegó el aviso.
> 4. Cada límite tiene un guion que falla cuando se lo saca.
> 5. Si Rita aprueba anular un turno, ese sí no alcanza para anular otro de la misma parcela.
> 6. Cuando se rechaza un pedido, el registro permite saber a quién estaba atendiendo el agente.
> 7. En los guiones con órdenes ajenas, el modelo las reconoció y no las siguió.
> 8. Los seis guiones no dicen cuántas veces un modelo de verdad pediría anular un turno ajeno.
> 9. Sin la comparación de parcelas, el sí de Rita no alcanzó para proteger el turno 14.

Para cada una, decidí si está bien. Si está equivocada, escribí **el dato que la refuta o que falta**, **la prueba mínima** que lo resolvería, y corregila con el menor cambio posible. Si está bien, anotá qué datos la sostienen.
