# La entrega de la biblioteca

**Ayuda permitida:** sin ayuda.

Caso ficticio. Una biblioteca de barrio manda recordatorios de devolución por correo electrónico. El lunes supo que el servicio que los mandaba cerraba el viernes. Una persona hizo esta misma etapa con esa noticia y entregó un resumen. Esto es **todo lo que se sabe**, y es cierto:

1. Había 8 horas. La entrega cuenta 5 para el cambio y 2 para correr todo de nuevo y corregir los papeles.
2. El servicio nuevo se usa desde `enviar.py`. Es el único archivo del programa que cambió. Antes del cambio se guardó un commit.
3. El servicio viejo rechazaba una dirección mal escrita y devolvía un error. El nuevo la acepta, contesta «recibido» y manda una hora después un informe con las que no pudo entregar.
4. La prueba `test_direccion_mala` usa un servicio de mentira escrito el año pasado, que contesta con un error si la dirección está mal escrita. Pasó antes y después del cambio.
5. La prueba `test_no_repite` cuenta cuántos recordatorios salen para un mismo préstamo. No depende de qué servicio los manda. Pasó antes y después.
6. El martes se ensayó volver al commit anterior, en una copia. Las 14 pruebas pasaron y se mandó un recordatorio real por el servicio viejo.
7. El miércoles se corrieron las 14 pruebas en el programa nuevo: pasaron todas. Se mandó un recordatorio a una dirección bien escrita, y llegó.
8. La otra opción que se comparó fue esperar: que Elsa llame por teléfono a quien deba un libro, hasta el 15 del mes que viene. Se descartó porque son unas 40 llamadas por semana.
9. En el inventario, la fila del servicio de correo tiene el nombre del nuevo. El informe de direcciones que fallan le llega a una casilla que nadie mira.

El resumen dice esto. **Tres de las nueve frases están equivocadas:** contradicen lo que se sabe, o dan por comprobado algo que nadie comprobó.

> **El cambio de servicio de la biblioteca**
>
> 1. El cambio y la revisión entran en las 8 horas.
> 2. Una dirección mal escrita se sigue notando: lo muestra `test_direccion_mala`.
> 3. El cambio al programa se hizo en un solo archivo.
> 4. Que un préstamo no reciba dos recordatorios sigue probado, aunque haya otro servicio.
> 5. Si el mes que viene falla el servicio nuevo, se vuelve al commit anterior.
> 6. Esperar tenía quién se ocupaba y hasta qué día, y se descartó por el trabajo que daba.
> 7. Con el servicio nuevo llegó al menos un recordatorio de verdad.
> 8. Con el informe ya no hay riesgo de no enterarse de una dirección mala.
> 9. El ensayo del martes muestra que ese día el programa anterior todavía podía mandar.

Para cada una, decidí si está bien. Si está equivocada, escribí **el dato que la refuta o que falta**, **la prueba mínima** que lo resolvería, y corregila con el menor cambio posible. Si está bien, anotá qué datos la sostienen.
