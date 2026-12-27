# La clave que queda, y cómo cambiarla (8 min)

A veces no hay reemplazo: un equipo viejo o un programa cerrado que solo acepta una clave de acceso. Entonces se decide por escrito cómo se cuida.

- **Dónde se guarda.** En un solo lugar: el que lee el programa. No en un correo, una planilla ni un repositorio. Un **gestor de secretos** de la nube, que guarda claves y se las da a quien tiene permiso, parece mejor. Pero para pedirle la clave, el programa tiene que mostrar otra credencial. Si ya tiene una que la nube acepta, no necesitaba la clave.
- **Quién la lee.** La cuenta con la que corre el programa. Quien administra la puede reemplazar sin conocer la anterior: si se pierde, se hace otra.
- **Qué permite.** Solo la tarea de ese programa. Y una clave por programa, así se retira una sin cortar a los demás.
- **Cada cuánto se cambia.** Los proveedores no dicen lo mismo. Google recomienda al menos cada 90 días. AWS dice «cuando haga falta», por ejemplo si alguien se va. Elegí un plazo que puedas cumplir y anotá la próxima fecha, con quién lo hace.

¿Y ponerle vencimiento a la clave? Google lo desaconseja en un servicio en producción: si nadie la cambió a tiempo, vence y el trabajo se corta. La credencial temporal de un rol no tiene ese problema: se renueva sola. Una clave larga, no. Conviene un aviso antes de la fecha.

## El orden, cuando no hay apuro

Cambiar una clave se llama **rotarla** (*rotation*). Para no cortar el trabajo, durante un rato valen las dos:

1. **Crear** la nueva. La vieja sigue andando.
2. **Poner** la nueva en el programa.
3. **Comprobar** que la tarea completa anda con la nueva.
4. **Mirar** cuándo se usó la vieja por última vez. Si alguien más la usa, aparece acá.
5. **Desactivar** la vieja. Se puede volver a activar si algo falla.
6. **Esperar** lo que tarda la tarea en repetirse, también lo que pasa poco.
7. **Borrar** la vieja. Esto no tiene vuelta.

## Cuando la clave ya se copió

El orden de arriba supone que nadie más la tiene. Si se copió, cada hora con la clave vieja activa es una hora en que otra persona puede entrar. **La espera del medio se saca: la vieja se desactiva ya.**

¿Antes o después de crear la nueva? Depende de qué cuesta más. Si crear y poner la nueva lleva minutos, se hace seguido. Si va a tardar, o si la clave permite leer o cambiar algo sensible, se desactiva primero y el trabajo se corta un rato. Lo que no va es esperar días con las dos.

Tres cosas más:

- **Desactivar la clave no alcanza a lo que ya se sacó con ella.** En AWS, con una clave se pueden pedir credenciales temporales, y esas siguen valiendo hasta que vencen. Para cortarlas antes hay que cambiar los permisos.
- **Mirar el registro** desde que se copió: qué se hizo con esa clave y qué no reconocés.
- **Borrar el mensaje o el archivo no alcanza.** No sabés quién ya lo guardó.

## Un caso para completar

**Caso ficticio.** En un vivero, la clave de «riego», que solo guarda mediciones, apareció en una foto del tablero que se publicó ayer. Poner una clave nueva lleva diez minutos. Completá en tu hoja:

> Hoy hago, en este orden: … No espero a … porque … Después miro … Las credenciales temporales que alguien haya pedido con la clave …

Para comparar: creo la nueva, la pongo, compruebo y desactivo la vieja, todo ahora. No espero al uso de varios días, porque otra persona la puede estar usando. Después miro el registro desde ayer. Las temporales siguen valiendo hasta que venzan, o hasta que cambie los permisos. Desactivar primero también está bien: se pierden diez minutos de mediciones.

> **Fuentes:** cada cuánto rotar, el vencimiento y el gestor de secretos, adaptado de [Best practices for managing service account keys](https://docs.cloud.google.com/iam/docs/best-practices-for-managing-service-account-keys) y [Service account key rotation](https://docs.cloud.google.com/iam/docs/key-rotation), de Google Cloud, en inglés, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: traducción, recorte y ejemplos propios. En inglés y solo enlazadas, de Amazon Web Services: el orden, de [Update access keys](https://docs.aws.amazon.com/IAM/latest/UserGuide/id-credentials-access-keys-update.html); qué hacer si se copió, de [What to do if you inadvertently expose an AWS access key](https://aws.amazon.com/blogs/security/what-to-do-if-you-inadvertently-expose-an-aws-access-key/). El vivero es propio.
