# Una segunda barrera

## El comentario que cambió la página

Caso ficticio, el mismo de toda la clase. En el taller de reparaciones, cada cliente puede dejar comentarios en su reparación. Alguien escribió este:

```html
Hola <script>document.title += " A"</script>
```

Quien abrió esa página vio «Hola». Y el título de la pestaña decía «Reparación 1 A».

El servidor pegó el comentario en la página tal como llegó. El navegador no recibe «página» por un lado y «comentario» por otro: recibe un solo texto. Leyó `<script>` como una etiqueta de la página y ejecutó lo que había adentro. Eso es **cross-site scripting**, o **XSS**: un texto ajeno que termina ejecutándose como si fuera parte de la aplicación. Acá agrega una letra al título. Podría haber hecho lo mismo que los scripts del taller, con la cuenta de quien mira.

La **causa** está en el servidor, que pegó un texto sin convertirlo. El arreglo también: escribir `&lt;` en lugar de `<`, para que el navegador lo muestre y no lo lea como una etiqueta. Se llama **escape**, y es lo primero que hay que hacer.

Pero una aplicación tiene muchas páginas, y basta con olvidarse en un lugar. Por eso conviene una segunda barrera.

## Decirle al navegador qué puede ejecutar

Una respuesta HTTP trae **cabeceras** antes de la página: renglones con un nombre y un valor. Algunas le ponen límites al navegador. La más importante para XSS es `Content-Security-Policy`, o **CSP**: una política que dice qué puede cargar y ejecutar esa página.

```text
Content-Security-Policy: script-src 'nonce-kX3vT9qLw2ZbN8rYc5HfGg'; object-src 'none'; base-uri 'none'
```

Son tres **directivas**, separadas por punto y coma:

- **`script-src`** dice qué scripts se pueden ejecutar. Acá, solo los que lleven ese nonce.
- **`object-src 'none'`** no deja incrustar contenido con `<object>` ni `<embed>`.
- **`base-uri 'none'`** no deja que una etiqueta `<base>` cambie el lugar desde donde se cargan los archivos de la página.

Una política así, que elige los scripts uno por uno, se llama **strict CSP**. La alternativa es una lista de sitios permitidos. Es más difícil de hacer bien, porque alcanza con que uno de esos sitios sirva algo que no esperabas.

## El nonce, paso a paso

Un **nonce** es un valor que se usa una sola vez. En una CSP es un texto al azar que el servidor inventa **para cada respuesta** y escribe en dos lugares:

```html
<script nonce="kX3vT9qLw2ZbN8rYc5HfGg" src="/static/reparacion.js"></script>
```

1. El servidor inventa el valor y lo pone en la cabecera.
2. Al armar la página, lo pone también en **sus** etiquetas `<script>`.
3. El navegador compara. Si los dos valores coinciden, ejecuta el script. Si no, lo bloquea y lo anota en la consola.

El `<script>` del comentario no tiene nonce, así que no se ejecuta. Quien lo escribió, ayer o hace una hora, no podía saber qué valor iba a salir en esta respuesta.

De ahí salen dos condiciones. El nonce **no se puede adivinar**: se hace con un generador para usos de seguridad, como `secrets.token_urlsafe(16)` en Python, que usa 16 bytes al azar. Y **no se repite**: si el servidor usa siempre el mismo, cualquiera lo lee en el código de la página y lo copia en su comentario.

Por el mismo motivo, el nonce se escribe en la plantilla, etiqueta por etiqueta. Un programa que se lo agregue a todos los `<script>` de la página ya armada también se lo da al del comentario.

## Qué bloquea y qué no

Con esa política, el navegador bloquea también lo que no es una etiqueta `<script>`: el código escrito en un atributo como `onclick` u `onerror`, y las direcciones que empiezan con `javascript:`. Esos no pueden llevar nonce.

Ahora mirá este comentario:

```html
<strong>El taller se mudó</strong>
```

No tiene código. La política no lo mira, y la página lo muestra en negrita, como si lo dijera el taller. **La falla sigue ahí**: el servidor sigue pegando texto ajeno. Lo que cambió es hasta dónde llega.

| | Escape | CSP con nonce |
| --- | --- | --- |
| Qué hace | Convierte el texto ajeno en texto | Limita qué código se ejecuta |
| Dónde actúa | En el servidor, al armar la página | En el navegador, al leerla |
| Un `<script>` en un comentario | Se ve escrito | No se ejecuta |
| Un `<strong>` en un comentario | Se ve escrito | Aparece en negrita |
| Si alguien se olvida en una página | Esa página queda abierta | Sigue limitando, si la cabecera está |

Ninguna reemplaza a la otra. La primera arregla la causa. La segunda limita el daño cuando la primera falla.

> **Fuente:** la CSP como segunda capa, la política estricta con nonce y la advertencia de no agregarlo a todos los scripts, adaptadas de «Defense in Depth» y «Strict CSP» en [Content Security Policy Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Content_Security_Policy_Cheat_Sheet.html), de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cómo compara el navegador, qué código en línea bloquea y las condiciones del nonce, de [Content Security Policy (CSP)](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CSP), de colaboradores de MDN, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/deed.es). Cambios: resumen, traducción, tabla y ejemplos propios.
