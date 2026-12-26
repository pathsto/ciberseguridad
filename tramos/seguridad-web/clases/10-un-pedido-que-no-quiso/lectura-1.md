# La cookie llega sola

## Qué manda el navegador con cada pedido

Cuando entrás a una aplicación, el servidor te da una **cookie**: un texto chico que el navegador guarda y devuelve en cada pedido siguiente a ese servidor. Adentro va el identificador de tu **sesión**, y con eso el servidor sabe que sos vos sin pedirte la contraseña cada vez.

Lo importante es quién la agrega. No la pone la página ni la persona: la pone **el navegador**, mirando **adónde va** el pedido. Si va al servidor que dio la cookie, la suma. De qué página salió ese pedido es otra pregunta, y durante años casi no importó.

## Una página puede mandar un formulario a otro lado

Un formulario tiene una dirección de destino en `action`, y puede ser de cualquier servidor. Así funciona la web desde el principio, y muchas páginas lo usan bien: un buscador en tu blog, un pago que sigue en otra empresa.

Juntá las dos cosas. Una página ajena puede traer un formulario que va a tu aplicación, con los datos ya escritos. Quien lo manda es el navegador de alguien que tiene la sesión abierta. Si la cookie viaja, tu servidor recibe un pedido con una sesión correcta.

Eso es **cross-site request forgery**, o **CSRF**: un pedido que cambia algo en nombre de una persona, y que esa persona no quiso hacer. Nadie robó su contraseña ni leyó su cookie.

## Un caso resuelto: el correo de Ana

Caso ficticio, el mismo de toda la clase. Ana tiene abierto el taller donde dejó su teléfono a reparar. Para cambiar el correo, el taller recibe esto:

```http
POST /correo HTTP/1.1
Host: 127.0.0.1:8018
Cookie: sesion=<identificador de Ana>

correo=ana.nuevo@example.com
```

En otra pestaña, Ana abre una página que no conoce y aprieta un botón que dice cualquier otra cosa. Mirá qué pasa:

1. **En la página ajena.** El botón manda un formulario a `/correo` del taller, con `correo=ajeno@example.org`. La página no sabe quién es Ana.
2. **En el navegador.** El pedido va al taller, y el navegador tiene una cookie del taller. Si las reglas de esa cookie lo permiten, la agrega.
3. **En el taller.** Llega un pedido igual al de arriba. La sesión existe, es de Ana, y el correo tiene la forma esperada. Lo cambia.
4. **Después.** Los avisos de su reparación llegan a otra persona. Y si el taller manda ahí el enlace para recuperar la cuenta, también.

¿Qué comprobó mal el servidor? Nada de lo que comprobó estaba mal. La cookie dice **de qué sesión** es el pedido. No dice **quién lo armó**. Falta una pregunta: ¿esto salió de una página mía?

## Cuándo se puede

MDN da tres condiciones, y tienen que darse las tres:

- la aplicación cambia algo cuando recibe un pedido;
- para saber si vale, mira solo la cookie;
- todos los demás datos se pueden adivinar desde afuera.

En el caso de Ana, el único dato es un correo, y lo elige quien arma el formulario. Cada defensa de esta clase rompe la segunda condición o la tercera.

## El caso más barato: un `GET` que cambia algo

El método de un pedido dice qué se espera de él. `GET` es para **pedir** una página: tiene que poder repetirse sin que cambie nada. `POST` es para mandar algo que puede cambiar datos.

Si `/avisos?recibir=no` apaga los avisos con un `GET`, ya no hace falta ni un formulario. Alcanza con un enlace. Y como seguir enlaces entre sitios es lo más normal del mundo, los navegadores son más permisivos con las cookies en ese caso, como vas a ver en el bloque que sigue.

Por eso la primera regla no necesita ningún secreto: **ningún `GET` cambia datos**. No arregla los `POST`. Hace que las demás defensas tengan un solo lugar para mirar.

> **Fuente:** qué es CSRF, sus tres condiciones y el pedido con `GET`, adaptados de «Overview» en [Cross-site request forgery (CSRF)](https://developer.mozilla.org/en-US/docs/Web/Security/Attacks/CSRF), de colaboradores de MDN, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/deed.es). Cambios: resumen, traducción y ejemplo propio.
