# El lugar decide

Escapar alcanza entre dos etiquetas. En otros lugares de la página el navegador lee con otras reglas, y el mismo cuidado deja pasar cosas. Estos son tres, todos de la página de una reparación.

## Un atributo sin comillas

Un **atributo** es un dato que va dentro de la etiqueta. Acá, `value` es lo que muestra un campo:

```html
<input name="apellido" readonly value={{ reparacion.apellido }}>
```

Si el apellido es `De la Fuente`, sale `value=De la Fuente`. Sin comillas, el valor termina en el primer espacio: el campo muestra `De`, y el navegador toma `la` y `Fuente` como otros dos atributos. Es un dato correcto, y se ve mal.

Hay atributos que llevan un programa. `onfocus` lo ejecuta cuando alguien entra al campo. Este apellido agrega uno:

```text
Rivas onfocus=document.title='cambiado'
```

No tiene `<` ni `>`. Jinja escapa los apóstrofos, pero al leer un atributo el navegador deshace el cambio. El espacio no se escapa nunca, y es lo que hizo falta.

**El arreglo son dos cosas juntas:** las comillas, `value="{{ reparacion.apellido }}"`, y el escape. Las comillas hacen que el espacio sea parte del valor. El escape impide que una comilla del apellido las cierre antes.

## La dirección de un enlace

```html
<a href="{{ reparacion.foto }}">Ver la foto</a>
```

Tiene comillas y está escapado. Falta mirar otra cosa. Una dirección empieza con un **esquema**, que dice cómo abrirla: `https:` pide una página; `mailto:` escribe un correo. El esquema `javascript:` no pide ninguna página: cuando alguien toca el enlace, el navegador ejecuta lo que sigue.

```text
javascript:void(document.title = 'cambiado')
```

`void` evita que el navegador reemplace la página por el resultado. En ese texto no hay ningún signo que rompa la etiqueta, así que escapar no cambia lo que hace.

**El arreglo es una lista de esquemas permitidos**, una *allowlist*: solo `https` y `http`. Python separa el esquema:

```python
from urllib.parse import urlsplit

permitida = urlsplit(direccion).scheme in {"https", "http"}
```

`scheme` devuelve el esquema en minúsculas, o un texto vacío si no hay. Prohibir `javascript:` parece lo mismo y no lo es: `JavaScript:` también funciona, los navegadores pasan por alto un espacio adelante, y hay otros esquemas. La lista de lo permitido no necesita adivinarlos.

Esta lista no dice que el sitio sea bueno. Una dirección `https` puede llevar a una página falsa.

## Un dato para JavaScript

La página deja unos datos para su propio programa:

```html
<script>
const REPARACION = {{ datos | safe }};
</script>
```

`datos` es un texto que Python armó con `json.dumps`. **JSON** es una forma de escribir datos que JavaScript entiende. El texto está bien armado, con sus comillas. El problema es quién lee primero: antes de ejecutar nada, el navegador busca dónde termina el script, y termina en el primer `</script>`, aunque esté entre comillas. Un equipo que se llame así corta el programa y abre otro:

```text
</script><script>document.title = 'cambiado'</script>
```

Escapar como en HTML tampoco sirve. Dentro de `<script>`, el navegador no convierte `&lt;` en `<`: el programa recibiría un equipo llamado `Radio &amp; reloj`.

**El arreglo es `tojson`.** Se le pasa el diccionario de Python, no un texto ya armado: `{{ datos | tojson }}`. Escribe el `<` como `\u003c`. El navegador no encuentra ningún `</script>`, y JavaScript lee `\u003c` como `<`. `tojson` ya pone las comillas: no agregues otras.

## Para completar

Caso ficticio. Un club muestra perfiles. La gente escribe su apodo, la dirección de su página y un aviso:

```html
<p title="{{ perfil.apodo }}">Perfil</p>
<a href="{{ perfil.sitio }}">Su página</a>
<script>const AVISO = {{ perfil.aviso | tojson }};</script>
```

- La primera está bien: es un atributo que solo se muestra, con comillas y escapado.
- La tercera está bien, porque ____.
- A la segunda le falta ____, y las comillas no lo reemplazan porque ____.

Completá las tres razones antes de seguir.

> **Fuente:** los atributos con comillas, el escape distinto para cada contexto y la lista de esquemas, adaptados de «Output Encoding» y «XSS Prevention Rules Summary» en [Cross Site Scripting Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html), de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). El esquema `javascript:` y `void`, de [javascript: URLs](https://developer.mozilla.org/en-US/docs/Web/URI/Reference/Schemes/javascript), de colaboradores de MDN, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/deed.es). Cambios: resumen, traducción y ejemplos propios. Los atributos sin comillas en Jinja, de [Security Considerations](https://flask.palletsprojects.com/en/stable/web-security/); `tojson`, de [Template Designer Documentation](https://jinja.palletsprojects.com/en/stable/templates/), los dos de Pallets; y `urlsplit`, de [urllib.parse](https://docs.python.org/3/library/urllib.parse.html), de Python Software Foundation: los tres solo se enlazan. Cuidar `</script` dentro de un script, del [HTML Standard](https://html.spec.whatwg.org/multipage/scripting.html#restrictions-for-contents-of-script-elements), de WHATWG, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: resumen. Los casos son propios.
