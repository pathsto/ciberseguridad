# Dónde poner la referencia (6 min)

La huella con la que comparás es tu **referencia**. Un control vale lo que valga ella. Para decidir si una referencia sirve, hacete tres preguntas, en este orden:

1. **¿Contra quién?** Nombrá quién podría cambiar el archivo: una persona con la contraseña de la carpeta, un programa que la ordena, una conexión que se corta.
2. **¿Puede escribir también la referencia?** Si puede, el control va a dar `OK` cuando quiera. No alcanza con que esté en otro lugar: importa quién tiene permiso ahí. Dos páginas que se editan con la misma cuenta cuentan como una.
3. **¿Se anotó antes del cambio?** Una referencia calculada sobre el archivo ya cambiado confirma el cambio, aunque la hayas anotado vos y no la toque nadie.

Si la segunda respuesta es «no» y la tercera es «sí», un `FAILED` te va a avisar. Si no, tenés un control que tranquiliza y no protege.

## Lo que cuesta tenerla afuera

**Caso ficticio.** El taller de vitrales decide sacar la lista de la carpeta. Aparece un problema nuevo: las plantillas cambian de verdad. Cuando la encargada corrige una medida, la lista guardada afuera da `FAILED` hasta que alguien la actualice.

Es tentador poner un programa que la actualice solo, cada noche, con lo que haya en la carpeta. Antes de aceptarlo, pasalo por la tercera pregunta.

Por eso una lista necesita un dueño: alguien que la actualiza **porque aprobó el cambio**, no porque el archivo cambió. Y un `FAILED` no dice qué pasó. Dice que el archivo y la referencia no se corresponden. Puede ser un cambio no autorizado, una corrección que nadie anotó, una bajada incompleta o una lista vieja.

## Decidí vos

El taller tiene cuatro opciones para la lista. Quienes cortan el vidrio la usan cada vez que bajan plantillas:

- **A.** En la misma carpeta, con otro nombre de archivo.
- **B.** En un archivo comprimido, junto con las plantillas.
- **C.** En otra página, que solo edita la encargada con una cuenta que no usa para nada más.
- **D.** En otra página, que se edita con la cuenta que publica las plantillas.

Suponé que alguien consigue la cuenta que publica las plantillas. ¿Cuál elegís? ¿Qué tendría que pasar para que tu elegida también falle? Escribilo antes del chequeo.

A veces la referencia no puede ir por otro lado: tiene que viajar con el archivo. Para eso hay dos herramientas que suman una clave a la cuenta. Un MAC lo calcula y lo comprueba quien tiene una clave compartida. Una firma la hace quien tiene una clave privada, y la comprueba cualquiera que tenga la clave pública. Las dos trasladan el problema: ahora hay que cuidar una clave.

## Para llevarte

- Un `OK` prueba que el archivo coincide con la lista. No prueba quién lo hizo, ni que esté bien, ni que nadie lo cambió.
- La referencia sirve si quien pudo hacer el cambio no puede escribirla y si se anotó antes.
- Encontrar una pareja cualquiera pide muchos menos intentos que igualar una huella dada. Por eso no se recorta una huella para proteger algo, y MD5 no va en una lista nueva.
- `FAILED` abre una pregunta. La contesta quien aprueba los cambios, no el programa.
