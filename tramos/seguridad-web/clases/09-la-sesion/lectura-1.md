# La cookie que se lee y no se corta

## Para qué sirve una cookie

En HTTP cada pedido llega solo. El servidor no sabe si quien pide la lista de reparaciones es la misma persona que hace un minuto escribió bien su contraseña.

La **cookie** resuelve eso. Es un texto chico que el servidor manda en una cabecera, `Set-Cookie`, y que el navegador guarda y devuelve en cada pedido siguiente, en otra cabecera, `Cookie`. Así se arma una **sesión**: lo que la aplicación recuerda de una persona desde que entra hasta que sale.

De ahí sale lo más importante de la clase. Después del ingreso, el servidor ya no pide la contraseña. **Quien presenta la cookie es, para el servidor, esa persona.** Una copia vale lo mismo que la original.

## Dos lugares donde recordar

Lo que se recuerda puede estar en dos lugares:

- **En la cookie.** Adentro viaja «esta es la cuenta 1». El servidor no guarda nada.
- **En el servidor.** La cookie lleva solo un identificador, un texto al azar. Qué cuenta es está en una tabla.

Flask, la herramienta con la que está escrito el taller de esta clase, hace lo primero si no se le pide otra cosa. Esta es la forma de su cookie, con las tres partes separadas por puntos:

```text
eyJjdWVudGFfaWQiOjF9.<momento>.<firma>
```

La primera parte parece cifrada y no lo está. Es **base64**, una forma de escribir datos con letras y números. Cualquiera la deshace sin ninguna clave: dice `{"cuenta_id":1}`. Por eso ahí no va nada que la persona no pueda ver.

El momento dice cuándo se firmó. La **firma** es un código que el servidor calcula con los datos, el momento y una clave que solo tiene él. Si alguien cambia el `1` por un `2`, el código ya no corresponde y el servidor rechaza la cookie.

## Qué dice la firma y qué no

La firma contesta una sola pregunta: ¿esto lo escribí yo, tal como está? No dice **quién la está presentando** ni si la sesión **ya terminó**.

## Un caso resuelto: Ana sale

Caso ficticio, el mismo de toda la clase. Ana entra al taller desde una computadora compartida. Alguien copia la cookie de ese navegador. Después Ana aprieta «Salir». Mirá qué pasa en cada lugar:

1. **En el servidor.** La aplicación vacía la sesión de ese pedido y contesta con un `Set-Cookie` que le pide al navegador que borre la cookie.
2. **En el navegador de Ana.** La borra. El próximo pedido va sin cookie y la aplicación la manda a ingresar.
3. **En la copia.** No pasa nada. Esa respuesta le llegó a un solo navegador.
4. **Cuando alguien usa la copia.** Llegan los datos con su firma correcta. El servidor los comprueba y deja entrar. No tiene dónde ver que Ana salió, porque no anotó nada.

La salida fue un pedido amable a **un** navegador. Lo mismo pasa si Ana cambia su contraseña: la cookie no la lleva, y la firma sigue bien.

¿Hasta cuándo sirve la copia? Con la configuración que trae, Flask rechaza las firmas de más de 31 días. Es un final, pero nadie lo puede adelantar para una sola sesión.

## Qué hace falta para cortar

Hace falta que el servidor **recuerde algo** y lo mire en cada pedido. Hay más de una manera:

- **Cambiar la clave de la firma,** si es una sola para todas las cuentas. Corta la copia, y también a todas las demás personas.
- **Guardar una fecha por cuenta** y rechazar lo firmado antes. Corta todas las sesiones de esa cuenta a la vez.
- **Una tabla con una fila por sesión.** Permite cortar una sola: se borra su fila.

En esta clase usamos la tercera. Cómo se arma esa tabla se estudia en Desarrollo de software y web; acá viene armada y lo que falta son las reglas.

La tabla tampoco distingue a Ana de una copia. Mientras la fila exista, las dos entran. Lo que cambia es que ahora hay algo que borrar. La pregunta que sigue es **cuándo**.

> **Fuente:** que la persona puede leer la cookie de sesión y no cambiarla, de «Sessions» en [Quickstart](https://flask.palletsprojects.com/en/stable/quickstart/#sessions), y el plazo de 31 días, de `PERMANENT_SESSION_LIFETIME` en [Configuration Handling](https://flask.palletsprojects.com/en/stable/config/), de Pallets; solo se enlaza. Que borrar la cookie no invalida una copia y que la sesión se termina en el servidor, adaptado de [Session Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html), de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Las otras maneras de cortar, del requisito 7.4.1 de [ASVS 5.0](https://github.com/OWASP/ASVS/blob/master/5.0/en/0x16-V7-Session-Management.md), de OWASP, CC BY-SA 4.0. Cambios: resumen, traducción y ejemplo propio.
