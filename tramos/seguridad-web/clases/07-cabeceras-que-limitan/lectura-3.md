# Otras cabeceras, y todas las respuestas

## Tres límites más

**`X-Content-Type-Options: nosniff`.** Cada respuesta declara su tipo en `Content-Type`: una página, un texto, una imagen. A veces el navegador mira el contenido y decide que es otra cosa. Con `nosniff` usa el tipo declarado: un texto que contiene HTML se muestra como texto, y un script se carga solo si vino con un tipo de JavaScript. **No corrige** un tipo mal declarado: si el servidor dice que un archivo ajeno es una página, el navegador le cree.

**`Referrer-Policy`.** Al seguir un enlace, el navegador puede contarle al otro sitio desde qué dirección venís, en la cabecera `Referer` (escrita así, con un error viejo que quedó). Esa dirección puede decir algo, como `/reparaciones/1`.

- `strict-origin-when-cross-origin` le manda a otro sitio, a lo sumo, el comienzo: `https://taller.example`, sin la ruta. Es lo que hacen los navegadores actuales si no les decís nada. Escribirlo lo deja fijo.
- `same-origin` a otro sitio no le manda nada.
- `no-referrer` no lo manda nunca. Tiene un costo: con ese valor, los formularios de la propia aplicación llegan con `Origin: null`. El taller mira `Origin` para saber si un pedido salió de una página suya, cuando no tiene un dato mejor.

**No borra** lo que ya está en una dirección: queda en el historial y en los registros del servidor.

**`frame-ancestors`.** Es otra directiva de la CSP. Dice qué páginas pueden mostrar a esta adentro de un **marco** (`<iframe>`). Otra página podría poner el taller en un marco, taparlo con un dibujo y lograr que alguien apriete un botón que no ve. Se llama **clickjacking**. Con `frame-ancestors 'none'`, nadie lo puede mostrar en un marco. `default-src`, la directiva que vale para las que faltan, a esta no la reemplaza: si no la escribís, no hay límite. **No impide** que otra página enlace al taller o lo copie.

## Dónde se ponen

Una cabecera vale para la respuesta que la trae. Si una página de error muestra un texto ajeno y salió sin la política, ahí no hay segunda barrera. La guía de OWASP pide mandar la CSP en todas las respuestas, no solo en la página principal.

Flask puede llamar a una función después de cada pedido:

```python
def agregar(respuesta):
    respuesta.headers["X-Content-Type-Options"] = "nosniff"
    return respuesta

app.after_request(agregar)
```

Lo que importa es **a quién** se le anota:

- `app.after_request` vale para toda la aplicación. También para una dirección que no existe (404) y para una falla del programa (500).
- Un **blueprint** es un grupo de rutas. Su `after_request` vale solo para las de ese grupo. Una dirección que no existe no es de ningún grupo.
- Una línea escrita adentro de una ruta vale para esa ruta, y solo si el programa llega hasta ahí.

Tampoco `app.after_request` llega a todo. Si delante de la aplicación hay otro servidor que contesta por su cuenta, por ejemplo porque la aplicación está caída, esa respuesta no pasó por Flask.

La prueba, entonces, no puede mirar una sola página. Tiene que recorrer respuestas de varias clases, y fallar si a una le falta algo.

## HSTS, que acá no se puede probar

`Strict-Transport-Security`, o **HSTS**, le dice al navegador: durante este tiempo, a este nombre entrá solo por HTTPS.

```text
Strict-Transport-Security: max-age=86400
```

- **`max-age`** va en segundos. 86400 es un día.
- **`includeSubDomains`** lo extiende a todos los nombres que terminan en ese, como `stock.taller.example`.
- El navegador **la ignora si llegó por HTTP**, y no la guarda para una dirección IP. El taller de la práctica está en `http://127.0.0.1`: por los dos motivos no haría nada.
- Con HSTS, si el certificado no es válido, la persona **no puede** seguir de todos modos.
- Dejar de mandarla no la borra. El navegador la recuerda hasta que se cumpla el plazo, o hasta recibir `max-age=0` por HTTPS.

Es la única de esta clase que el navegador recuerda después de cerrar la página. Un error dura lo que dure `max-age`. Por eso se empieza con un plazo corto.

## Decidí vos

El taller quiere mostrar una página de «estado de tu reparación» adentro de la página de una empresa de seguros. Antes del chequeo, pensá qué cabecera lo impide hoy, qué valor pondrías y en qué respuestas.

## Para llevarte

- El escape arregla la causa. Las cabeceras limitan qué pasa cuando falta.
- Un nonce es nuevo en cada respuesta, no se puede adivinar y va solo en los scripts propios.
- Primero solo aviso, después adaptar lo propio y recién ahí bloquear. En solo aviso no hay protección.
- Una cabecera limita la respuesta que la trae. La prueba recorre también el 404 y el 500.

> **Fuente:** qué hace cada cabecera y qué valor conviene, adaptado de «X-Content-Type-Options», «Referrer-Policy» y «Strict-Transport-Security» en [HTTP Security Response Headers Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/HTTP_Headers_Cheat_Sheet.html), de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es); el plazo corto al empezar, de su [guía de HSTS](https://cheatsheetseries.owasp.org/cheatsheets/HTTP_Strict_Transport_Security_Cheat_Sheet.html), con la misma licencia. Que la CSP va en todas las respuestas, de «Policy Delivery» en su [guía de CSP](https://cheatsheetseries.owasp.org/cheatsheets/Content_Security_Policy_Cheat_Sheet.html), también con esa licencia. Los detalles de cada una, de las páginas de MDN sobre [X-Content-Type-Options](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/X-Content-Type-Options), [Referrer-Policy](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Referrer-Policy), [frame-ancestors](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/frame-ancestors) y [Strict-Transport-Security](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Strict-Transport-Security), de sus colaboradores, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/deed.es). Cambios: resumen, traducción y ejemplos propios. A qué respuestas llega `after_request`, de la [API de Flask](https://flask.palletsprojects.com/en/stable/api/), de Pallets; solo se enlaza.
