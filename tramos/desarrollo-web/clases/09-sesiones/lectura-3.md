# Salir de verdad

## Dos lugares para borrar

Al entrar quedaron dos cosas: la cookie en el navegador y la fila en la base. «Salir» puede tocar una, la otra o las dos.

| Qué se borra | Qué ve la persona | Un pedido con el mismo token |
| --- | --- | --- |
| Solo la cookie | La página de entrada | Entra |
| Solo la fila | La página de entrada | No entra |
| Las dos | La página de entrada | No entra |

Desde el navegador, las tres se ven igual. La diferencia aparece si el token quedó en otro lado: en un registro, en una copia, en otro programa. **La sesión termina cuando el servidor deja de aceptarla.** Borrar la cookie es prolijo; borrar la fila es salir.

## Salir es un POST

Un GET es para mirar. Los enlaces, las imágenes y lo que un navegador pide por adelantado son GET, y ninguno tendría que cambiar algo. Con `SameSite=Lax` hay una razón más: la cookie viaja cuando alguien sigue un enlace desde otro sitio, así que un `GET /salir` se podría disparar desde afuera. Por eso «Salir» es un botón dentro de un formulario con `method="post"`, y tiene que estar en todas las páginas.

`SameSite=Lax` frena los formularios con POST que vienen de otro sitio, pero no es una defensa completa contra **CSRF** (*cross-site request forgery*), que es hacer que tu navegador mande un pedido que no quisiste. OWASP lo pone como una capa más, y dice que en la mayoría de los casos no reemplaza a la defensa propia, por ejemplo un token en cada formulario. Esa parte queda anotada, no resuelta.

## El mismo mensaje

Si la página dice «esa cuenta no existe», cualquiera puede averiguar quién tiene cuenta probando nombres. El mensaje, el código y la página tienen que ser los mismos si falla la cuenta o la contraseña.

Queda una pista más fina: el tiempo. Si la cuenta no existe y el programa contesta sin calcular ningún hash, tarda menos. Lo habitual es calcular igual, contra un hash de nadie.

## Una prueba que mire lo que importa

Alguien del club escribió esto con el cliente de pruebas de Flask, que hace pedidos a la aplicación sin levantar un servidor:

```python
cliente = app.test_client()
cliente.post("/entrar", data={"cuenta": "julia", "clave": CLAVE})
cliente.post("/salir")
assert cliente.get("/turnos").status_code == 303
```

Pasa. ¿Prueba que salir vale en el servidor? Ese cliente se porta como un navegador: guarda las cookies y las borra cuando se lo piden. En el último pedido ya no manda ningún token, así que el 303 llega con la fila o sin ella. La prueba pasaría igual aunque nadie borrara la sesión.

Para mirar el servidor hay que **mandar el mismo token después de salir**. Y para saber si la prueba avisa, cambiar un momento por `pass` la línea que borra y ver que falla. Si no falla, no estaba mirando eso.

## Para decidir sin ayuda

Caso ficticio: una sala de ensayo tiene una aplicación con sesiones en una tabla. Decidí en cada situación qué pasa y qué mirarías. La lectura no lo resuelve.

- Alguien entra en la computadora de la sala y en su teléfono. Sale en la computadora. ¿Y el teléfono?
- La duración está puesta en la cookie, y la función que busca la sesión no mira `vence_en`.
- Después de salir, alguien toca «Atrás» en el navegador y ve la lista de ensayos.

## Para llevarte

- El navegador devuelve un token al azar; quién es y hasta cuándo vale lo sabe el servidor.
- De la contraseña y del token, en la base queda un hash: lento y con salt para la primera, SHA-256 para el segundo.
- Salir es borrar la fila. La prueba que lo muestra manda otra vez el mismo token.
- `HttpOnly` y `SameSite` son pedidos al navegador. Antes de abrir la aplicación a otros faltan HTTPS y una defensa completa contra CSRF.

> **Fuente:** que salir tiene que anular la sesión al menos en el servidor, y que el botón está en todas las páginas, adaptado de «Logout Button», en [Session Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html); el mensaje y el tiempo, de «Authentication and Error Messages», en [Authentication Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html); los límites de `SameSite`, de «Limitations of SameSite», en [Cross-Site Request Forgery Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html). Las tres son de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cuándo viaja una cookie `Lax`, de [Set-Cookie](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Set-Cookie), de colaboradores de MDN, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/deed.es). Cambios: traducción, resumen, tabla y casos propios. El cliente de pruebas, de [Testing Flask Applications](https://flask.palletsprojects.com/en/stable/testing/), de Pallets, [BSD-3-Clause](https://github.com/pallets/flask/blob/main/LICENSE.txt). La prueba del club se corrió en el laboratorio, con la línea que borra la fila y sin ella.
