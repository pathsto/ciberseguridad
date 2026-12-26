# Un dato que la otra página no tiene

## El token

La otra defensa rompe la tercera condición: que todo lo que lleva el pedido se pueda adivinar.

Cuando empieza una sesión, el servidor inventa un texto al azar, el **token**, y lo guarda junto a ella. Lo escribe en un campo oculto de cada formulario que muestra:

```html
<input type="hidden" name="token" value="...">
```

Al llegar el pedido, compara el token del formulario con el de **esa** sesión. Si falta o es otro, lo rechaza. OWASP llama a esto **synchronizer token pattern**.

La página ajena puede escribir el mismo campo, pero no sabe qué poner. La diferencia con la cookie es quién lo agrega: la cookie la suma el navegador, y el token tiene que ponerlo la página que armó el formulario.

## Las tres maneras de comprobarlo mal

- **Que exista.** Si solo mirás que el campo no esté vacío, sirve cualquier texto.
- **Que esté en la tabla.** Parece mejor y no alcanza. Quien arma la página ajena puede tener su propia cuenta, y por lo tanto un token correcto: el suyo.
- **Que sea de la misma cuenta.** Deja pasar el de una sesión que ya terminó o el de otro aparato.

La comparación buena es una sola: el token que llegó contra el de la sesión que trae la cookie de ese pedido.

## Dos defensas, y cómo probarlas

El taller va a usar las dos: de dónde salió el pedido y si trae el token. Si una se rompe, queda la otra. Eso ayuda a la aplicación y **confunde a las pruebas**.

Supongamos que alguien prueba así: manda el formulario desde otra página, con la cookie y sin token, y recibe un 403. ¿Qué defensa contestó? No se sabe. La del origen podría estar rota, y el token la estaría tapando.

Para probar una, la otra tiene que **dejar pasar**:

| Qué se prueba | De dónde sale el pedido | Qué token lleva |
| --- | --- | --- |
| El origen | De una página ajena | El correcto |
| El token | De la página propia | Ninguno, uno viejo o el de otra sesión |

La primera fila parece rara, porque la página ajena no tiene el token correcto. No es una historia de lo que haría alguien: es la manera de dejar una sola regla en pie.

## Por qué CORS no arregla esto

**CORS** es la manera en que un servidor le dice al navegador qué otros orígenes pueden **leer** sus respuestas desde un script. Si tu aplicación no dice nada, el script de otra página no puede leer lo que contestás.

Leer es la palabra que importa. Para cambiar el correo de Ana no hace falta leer nada. Un formulario común se manda sin pedir permiso, y un `fetch` que manda lo mismo que un formulario, también. El pedido llega, el servidor lo cumple y recién entonces el navegador se niega a mostrarle la respuesta al script. El daño ya está hecho.

Hay pedidos que sí preguntan antes, por ejemplo los que llevan JSON o una cabecera propia. MDN los describe como otra defensa, para aplicaciones que mandan todo con scripts. El taller usa formularios comunes, así que no le sirve.

Que el navegador no deje leer la respuesta también hace falta acá: gracias a eso, la página ajena no puede pedir «Mi cuenta» y copiar el token. CORS puede aflojar ese límite, no crearlo.

## Por qué una falla de XSS lo saltea todo

**Cross-site scripting**, o XSS, es una falla que deja correr un script ajeno **en tu propia página**. Las dos defensas de hoy distinguen de qué página salió el pedido. Si el script está adentro de la tuya, sale de la tuya: el navegador dice `same-origin`, y el token está ahí para leerlo. OWASP lo advierte al principio de su guía. No es un motivo para sacar estas defensas. Es un motivo para arreglar las dos fallas, cada una en su lugar.

## Decidí vos

El taller quiere un botón nuevo, «Marcar como retirada», para el personal. Alguien propone un `GET`, «porque la ruta ya comprueba el rol, y además la cookie es `Lax`». Antes del chequeo, pensá qué frena cada una de esas dos cosas, y qué dos pedidos mandarías para probar el botón.

**Para comparar:** el rol frena a quien no es del personal, y `Lax`, los formularios con `POST` de otro sitio. Ninguna de las dos frena un enlace que siga alguien del personal. Va un `POST`, probado con un pedido ajeno que lleva el token correcto y con uno propio sin token.

## Para llevarte

- La cookie dice de qué sesión es un pedido. No dice de qué página salió ni si la persona quiso.
- Mismo sitio no es mismo origen. `SameSite` separa sitios; `Sec-Fetch-Site: same-origin` separa orígenes.
- El token se compara con el de esa sesión. Que exista no alcanza.
- Una defensa se prueba con la otra dejando pasar. Si no, un 403 no dice quién contestó.
- CORS decide quién lee la respuesta. El pedido puede haber cambiado algo igual.

> **Fuente:** el token por sesión, compararlo con el de la sesión y que XSS saltea las defensas, adaptados de «Synchronizer Token Pattern» y de la introducción de [Cross-Site Request Forgery Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html), de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Los pedidos que preguntan antes, de «Avoiding simple requests» en [Cross-site request forgery (CSRF)](https://developer.mozilla.org/en-US/docs/Web/Security/Attacks/CSRF), y qué decide CORS, de [Cross-Origin Resource Sharing (CORS)](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS), de colaboradores de MDN, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/deed.es). Cambios: resumen, traducción y ejemplos propios.
