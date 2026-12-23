# Auténtico no quiere decir nuevo

Para comparar con tu tabla: con una sola clave, los tres pueden, y la cuadra también, porque necesita la clave para comprobar. Con una clave por sucursal, pueden el puerto y la cuadra; el centro no, porque no tiene la del puerto.

## Una copia exacta pasa

Son las 9:00 y llega un aviso del puerto: cuatro bandejas de figaza. El MAC pasa y se hornea. A las 9:01 llegan los mismos bytes con el mismo MAC. Pasan otra vez. Y van a pasar mañana, y mientras no cambie la clave.

Para eso no hace falta tener la clave ni querer hacer daño. Puede ser alguien que copió el aviso y lo manda de nuevo, lo que se llama **repetición** (*replay*). También puede ser el programa de la sucursal: no recibió respuesta y, por las dudas, reintentó.

No es una falla del MAC. Contestó lo que sabe contestar. La pregunta «¿ya hice esto?» la tiene que contestar la cuadra, y para eso el aviso tiene que traer algo que lo distinga.

## Dos datos adentro

```json
{"sucursal":"puerto","numero":101,"hora":1796893200,"pan":"figaza","bandejas":4}
```

- **El número** identifica al aviso. La cuadra anota los que aceptó. Si llega uno anotado, no hornea de nuevo.
- **La hora** dice cuándo se mandó. Es una cuenta de segundos desde el 1 de enero de 1970, que se usa mucho entre programas porque se resta fácil. La cuadra la compara con su reloj y rechaza lo que se aleja más de un margen, por ejemplo cinco minutos.

Los dos van **adentro de lo que cubre el MAC**. Si el número viajara al lado, quien copió el aviso le pondría otro número, el MAC seguiría pasando y la cuadra lo tomaría por nuevo.

¿Hacen falta los dos? Cada uno tapa lo que el otro deja abierto:

| | Qué frena | Qué deja pasar solo |
| --- | --- | --- |
| Solo la hora | Copias viejas | Una copia mandada enseguida, dentro del margen |
| Solo el número | Cualquier copia, mientras la cuadra lo recuerde | Copias de avisos cuyo número se borró o se perdió |

La guía de OWASP recomienda guardar los números al menos el doble del margen: diez minutos, si el margen es cinco. El motivo es el reloj. Un aviso con la hora adelantada cinco minutos se acepta ahora, y sigue dentro del margen durante diez más.

## Los detalles que hacen fallar un receptor

- **El margen va para los dos lados.** Una hora muy adelantada también se rechaza. Si no, quien manda por error un aviso con fecha de mañana deja una copia que va a servir todo el día.
- **Un reintento lleva el mismo número y una hora nueva**, así que también tiene otro MAC. Por eso se compara el número y no el MAC. Como los reintentos pueden seguir durante horas, para reconocerlos hay que recordar los números más de diez minutos. La cuadra los guarda todo el día. La guía separa dos registros: uno corto contra las copias y otro largo contra los reintentos. Acá una sola lista hace las dos cosas, porque un día alcanza para las copias y para los reintentos de estas sucursales, que duran horas.
- **Los avisos pueden llegar desordenados.** Que llegue el 103 después del 104 no lo vuelve repetido.
- **Se anota solo lo que se acepta.** Si alguien manda un aviso falso que dice «102» y la cuadra lo anota, después rechaza el 102 verdadero.
- **A un repetido se le contesta «ya lo tengo»**, no «error». Si no, la sucursal sigue reintentando.

Y si la lista de números está solo en la memoria del programa, se pierde cuando el programa se reinicia.

> **Fuente:** adaptado de «Replay Attack Protection» e «Idempotency and Duplicate Events», en [Webhook Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Webhook_Security_Cheat_Sheet.html), de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: traducción, resumen, tabla y caso propios.

## Para llevarte

- Un MAC que pasa dice: alguien con la clave calculó este código para estos bytes. Nada sobre cuál de ellos, cuándo, ni si es cierto.
- Se comprueba lo que llegó, tal como llegó, antes de leerlo. Se compara con `compare_digest`.
- Una clave para cada par achica la lista de quién pudo ser. Si se copió, se deja de aceptar ya.
- Para rechazar un repetido hacen falta un número y una hora dentro de lo autenticado, y un receptor que recuerde.
