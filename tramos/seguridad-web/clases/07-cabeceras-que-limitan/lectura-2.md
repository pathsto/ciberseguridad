# Primero avisar, después bloquear

## Una política que rompe lo propio

La política de la lectura anterior no distingue «ajeno» de «propio». Distingue «con nonce» de «sin nonce». Los scripts que el taller tiene desde siempre no lo llevan, así que el día que la actives dejan de andar también.

Por eso hay otra cabecera con las mismas directivas:

```text
Content-Security-Policy-Report-Only: script-src 'nonce-kX3vT9qLw2ZbN8rYc5HfGg'; object-src 'none'; base-uri 'none'
```

**Report-Only** quiere decir solo aviso. El navegador compara todo igual, **no bloquea nada** y anota en la consola qué habría bloqueado. La consola es una pestaña de las herramientas de desarrollo, que en muchos navegadores se abren con F12.

El orden de trabajo es este:

1. Mandar la política en modo de solo aviso.
2. Recorrer **todas** las páginas y leer los avisos.
3. Separar cada aviso: ¿el script es nuestro o no?
4. Adaptar los nuestros. Los ajenos no se tocan: son lo que se quiere frenar.
5. Repetir hasta que no quede ningún aviso por un script propio.
6. Recién entonces, cambiar el nombre de la cabecera por `Content-Security-Policy`.

Hasta el paso 6 no hay ninguna protección. Una política olvidada en solo aviso se parece mucho a una que funciona: está en la respuesta y llena la consola de mensajes.

En la consola ves tus propios avisos. Para juntar los de otras personas, la política puede indicar una dirección que los reciba, con `report-to`. Acá no la usamos.

## Los tres casos

Un script propio puede estar escrito de tres maneras, y no todas se adaptan igual.

**Un archivo.** Que salga de nuestro servidor no alcanza: la política pide el nonce.

```html
<script nonce="{{ nonce() }}" src="/static/reparacion.js"></script>
```

Lo que está entre `{{ }}` lo completa el servidor al armar la página.

**Un bloque escrito en la página.** Lleva el nonce en la misma etiqueta:

```html
<script nonce="{{ nonce() }}">
  document.getElementById("paso").textContent = "Paso 1 de 3.";
</script>
```

**Un atributo.** Acá no hay etiqueta `<script>` donde ponerlo:

```html
<button id="imprimir" onclick="window.print()">Imprimir</button>
```

Hay que sacar el código del atributo y pasarlo a un script que sí lo lleve:

```js
document.getElementById("imprimir").addEventListener("click", () => window.print());
```

`addEventListener` hace lo mismo que el atributo: cuando pase «click», ejecutá esta función.

Vas a encontrar un cuarto camino en internet: agregar `'unsafe-inline'` a la política. Permite todo el código escrito en la página, el propio y el del comentario. Los avisos se callan porque ya no hay límite. Si además hay un nonce, los navegadores ignoran esa palabra, y entonces no arregla nada.

## El servidor: un nonce por respuesta

La cabecera y la página tienen que llevar **el mismo** valor, y cada respuesta, uno nuevo. En Flask, la herramienta con la que está escrita la aplicación, `g` es un lugar para guardar cosas mientras dura un pedido:

```python
def nonce():
    if "nonce" not in g:
        g.nonce = secrets.token_urlsafe(16)
    return ____
```

1. La primera vez que alguien lo pide, durante un pedido, lo inventa y lo guarda.
2. Las veces siguientes devuelve el guardado. Por eso coinciden la cabecera y la página.
3. Con el pedido siguiente, `g` empieza vacío.

Pensá qué va en el hueco, y qué pasaría si la función inventara un valor cada vez que la llaman.

> **Fuente:** el modo de solo aviso y su uso antes de bloquear, y pasar los atributos a `addEventListener`, adaptados de «Policy Delivery» y «Refactoring inline code» en [Content Security Policy Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Content_Security_Policy_Cheat_Sheet.html), de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Que un nonce vale para archivos y bloques pero no para atributos, y qué hace `'unsafe-inline'`, de [Content Security Policy (CSP)](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CSP), de colaboradores de MDN, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/deed.es). Cambios: resumen, traducción y ejemplos propios. El caso y el programa son propios.
