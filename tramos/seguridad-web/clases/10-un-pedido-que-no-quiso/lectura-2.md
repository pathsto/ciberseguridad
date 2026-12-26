# De dónde salió el pedido

## Dos palabras que se confunden: origen y sitio

Los navegadores comparan direcciones de dos maneras, y casi toda esta clase depende de no mezclarlas.

- El **origen** (*origin*) es el esquema, el nombre y el puerto, los tres juntos: `https://foro.example.org` y `https://tienda.example.org` son dos orígenes.
- El **sitio** (*site*) es más amplio. Toma el esquema y el **dominio registrable**, que es la parte que alguien registró a su nombre: `example.org`. No mira el puerto ni lo que va adelante. Las dos direcciones de arriba son **el mismo sitio**.

Cuando no hay un dominio sino un nombre suelto o una dirección IP, se compara entero:

| Página | Destino | ¿Mismo origen? | ¿Mismo sitio? |
| --- | --- | --- | --- |
| `http://127.0.0.1:8018` | `http://127.0.0.1:8018` | Sí | Sí |
| `http://127.0.0.1:8019` | `http://127.0.0.1:8018` | No: cambia el puerto | Sí: el puerto no cuenta |
| `http://localhost:8019` | `http://127.0.0.1:8018` | No | No: es otro nombre, aunque sea la misma máquina |

Ser del mismo sitio no quiere decir ser de la misma persona. En muchas organizaciones, los subdominios los llevan equipos o empresas distintas: hay páginas del mismo sitio que no controlás.

## Qué le pide `SameSite` al navegador

`SameSite` es un atributo de la cookie. Le dice al navegador cuándo mandarla en un pedido que sale de **otro sitio**:

- `Strict`: nunca. Tampoco al seguir un enlace, así que la persona llega como si no hubiera entrado.
- `Lax`: solo si el pedido cambia la página que se ve en la pestaña **y** usa un método que no debería cambiar nada, como `GET`. Seguir un enlace, sí. Mandar un formulario con `POST`, no.
- `None`: siempre. Exige también `Secure`.

¿Y si la cookie no lleva el atributo? Depende. Algunos navegadores la tratan como `Lax`, y otros la mandan. Entre los que la tratan como `Lax` hay una excepción: durante los **dos minutos** siguientes a que se creó, también viaja en un `POST` de otro sitio. La misma aplicación, con la misma cookie, puede dar dos resultados con cinco minutos de diferencia. Por eso conviene escribir el atributo y no dejar que cada navegador elija.

MDN dice que `SameSite` suma protección y **no es una defensa completa**. Hay dos razones a la vista: con `Lax`, un enlace viaja con la cookie; y con los tres valores, **una página del mismo sitio no es de otro sitio**. La cookie va.

## Preguntarle al navegador

Hay una defensa que mira justo lo que falta. Cuando el destino usa HTTPS o está en tu propia máquina, los navegadores actuales mandan con cada pedido una cabecera que dice qué relación hay entre la página y el destino:

| `Sec-Fetch-Site` | Qué quiere decir |
| --- | --- |
| `same-origin` | Salió de una página de este mismo origen |
| `same-site` | Del mismo sitio y otro origen |
| `cross-site` | De otro sitio |
| `none` | Lo pidió la persona, por ejemplo al escribir la dirección |

Una página no puede escribirla ni cambiarla: la pone el navegador. Un programa que no es un navegador puede mandar lo que quiera, pero no tiene la cookie de Ana. Acá el navegador de Ana no es el problema: es quien dice la verdad.

Un navegador viejo puede no mandarla, y sin HTTPS no llega. Para esos queda `Origin`, otra cabecera que lleva el origen entero y que va en los `POST`. Si falta `Sec-Fetch-Site`, se compara `Origin` con el propio. ¿Y si faltan las dos? Hay que decidir. El taller rechaza.

Fijate qué valores aceptás. El ejemplo de MDN deja pasar `same-origin` y `same-site`, y sirve donde se confía en todo el sitio.

## Una aclaración sobre los puertos

Las cookies tampoco distinguen puertos. Cuando abrís `http://127.0.0.1:8019`, ese servidor **recibe** la cookie del taller. En la práctica no importa, porque el programa es tuyo y no la mira. Es una razón más para no correr dos servicios que no confían entre sí en la misma máquina. Con subdominios es distinto: una cookie sin `Domain` vuelve solo al nombre que la puso, y la página del subdominio vecino no la ve. Lo que sí puede es mandar pedidos que la lleven.

## Para completar: la sala de ensayo

Una sala de ensayo tiene su aplicación en `https://turnos.example.org`. En `https://bandas.example.org`, cada banda sube su propia página. Falta una parte:

```python
PROPIO = "https://turnos.example.org"


def salio_de_aca(cabeceras):
    sitio = cabeceras.get("Sec-Fetch-Site")
    if sitio is not None:
        return ____
    return cabeceras.get("Origin") == PROPIO
```

Pensá qué va en el hueco. Después, qué pasaría con la página de una banda si copiaras ahí el ejemplo de MDN.

**Para comparar:** va `sitio == "same-origin"`. Con el ejemplo de MDN, la página de una banda diría `same-site` y pasaría.

> **Fuente:** los tres valores de `SameSite`, sus límites y la comprobación con `Sec-Fetch-Site`, adaptados de [Cross-site request forgery (CSRF)](https://developer.mozilla.org/en-US/docs/Web/Security/Attacks/CSRF); los dos minutos y lo que pasa sin el atributo, de [Set-Cookie](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Set-Cookie); los valores de la cabecera, de [Sec-Fetch-Site](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-Fetch-Site); cuándo va `Origin`, de [Origin](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Origin), y la definición de sitio, de [Site](https://developer.mozilla.org/en-US/docs/Glossary/Site). Todas de colaboradores de MDN, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/deed.es). Cómo se comparan una IP y un nombre suelto, de «Sites» en el [HTML Standard](https://html.spec.whatwg.org/multipage/browsers.html#sites), de WHATWG, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Usar `Origin` cuando falta la otra, de [Cross-Site Request Forgery Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html), de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Que las cookies no se separan por puerto, de la sección 8.5 de [RFC 6265](https://www.rfc-editor.org/rfc/rfc6265.html#section-8.5), de Adam Barth, IETF; solo se enlaza. Cambios: resumen, traducción y ejemplos propios.
