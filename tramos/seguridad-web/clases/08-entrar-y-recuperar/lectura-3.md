# Un enlace que vale una sola vez

## La otra puerta

Quien olvidó la contraseña escribe su nombre, recibe un enlace por correo y elige otra. Ese enlace **reemplaza a la contraseña**: quien lo tiene, entra. Todo lo que cuidaste en el ingreso se pierde si esta puerta queda floja.

El enlace lleva un **token**, un valor que alcanza con presentar:

```text
http://127.0.0.1:8018/restablecer?token=…
```

En el laboratorio va por `http` porque no sale de tu máquina. En un sitio real va por HTTPS.

## Qué tiene que cumplir

| Condición | Si falta |
| --- | --- |
| **Al azar y largo**, de un generador hecho para secretos | Quien sabe cómo se arma lo calcula |
| **Guardado como hash** | Quien lee la base, o una copia vieja, usa los enlaces pendientes |
| **Con vencimiento** | Un correo de hace un año todavía abre la cuenta |
| **De un solo uso** | Quien lo encuentra después cambia la contraseña otra vez |
| **Atado a una cuenta** | Con un enlace propio se cambia la contraseña de otra persona |

En Python, `secrets.token_urlsafe(32)` devuelve un texto con 32 bytes al azar.

**¿Qué hash?** Para una contraseña hace falta uno lento, porque la gente elige valores que están en listas. Un token de 32 bytes al azar no está en ninguna lista ni se puede recorrer entero. Alcanza con uno rápido, como SHA-256. Cuando llega un enlace, se calcula el SHA-256 del token y se busca ese resultado.

**¿De qué cuenta?** De la que dice la fila guardada, no de la que dice el pedido. Un campo oculto del formulario viaja desde el navegador y se puede cambiar como cualquier otro.

**¿Cuándo se gasta?** Al guardar la contraseña nueva, no al abrir la página: hay programas de correo que abren los enlaces solos para revisarlos. Si la contraseña nueva se rechaza por corta, el enlace tiene que seguir sirviendo.

## La dirección no la elige quien pide

Para armar el enlace hace falta la dirección del sitio. Parece natural tomarla del pedido:

```python
f"http://{request.host}/restablecer?token={token}"
```

`request.host` sale de la cabecera `Host`, y las cabeceras las escribe quien manda el pedido. Un navegador pone la correcta. Otro programa puede pedir el enlace **de Ana** con otro valor. El taller le manda a Ana un mensaje auténtico, con un token auténtico y una dirección ajena. Si ella lo abre, el token llega a ese otro sitio.

Por eso la dirección se escribe en la configuración de la aplicación.

## La misma respuesta, y un solo mensaje

Al pedir el enlace, la página dice lo mismo en los dos casos: «Si esa cuenta existe, le mandamos un enlace». Es un poco menos clara, y no revela nada.

La página no te dice si se mandó algo de más. Eso está en otro lado: en el laboratorio, los mensajes no salen por correo, se escriben en un archivo. Hay que mirarlo.

Queda una diferencia que esta comparación no ve: escribir un mensaje es trabajo, y solo pasa cuando la cuenta existe. En un sitio real, donde mandar un correo puede tardar, se deja anotado para que otro proceso lo mande después de contestar.

## Al terminar

Guardada la contraseña nueva:

- se cierran las sesiones que esa cuenta tenía abiertas, por si alguien más estaba adentro;
- dejan de servir los demás enlaces pendientes de esa cuenta;
- se borra su espera. Es la salida de Ana si otra persona la hizo esperar;
- entra por la página de siempre, con la contraseña nueva.

## Decidí vos

El taller quiere mandar el enlace por mensaje de texto y propone acortarlo a un código de 6 números. Antes del chequeo, pensá qué condición de la tabla cambia y qué habría que agregar.

## Para llevarte

- Dos respuestas son iguales si coinciden el código, la página y el trabajo. También después de varios fallos.
- El límite cuenta por el nombre escrito, espera cada vez más y tiene un tope. Bloquear para siempre le da a cualquiera el poder de dejar afuera a otra persona.
- El enlace es una llave: al azar, guardado como hash, con vencimiento, de un solo uso y atado a su cuenta.
- La cuenta y la dirección las pone el servidor. No salen del pedido.

> **Fuente:** las condiciones del token, la dirección escrita en la configuración, la respuesta igual y lo que se hace al terminar, adaptados de [Forgot Password Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Forgot_Password_Cheat_Sheet.html), de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: resumen, traducción, tabla y ejemplos propios. OWASP remite a su guía de contraseñas para guardar el token; que alcance un hash rápido cuando son 32 bytes al azar es una explicación propia. Cuántos bytes usar, de la documentación de [secrets](https://docs.python.org/es/3/library/secrets.html), de Python Software Foundation; solo se enlaza. Qué dice la cabecera `Host`, de [Host](https://developer.mozilla.org/es/docs/Web/HTTP/Reference/Headers/Host), de colaboradores de MDN, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/deed.es). Cambios: resumen.
