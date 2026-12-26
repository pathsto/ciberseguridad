# Solución: una política para el taller

Las salidas son del 23 de diciembre de 2026. Las dieron estos mismos programas en el CI del repositorio, que son las pruebas que corren solas con cada cambio, con Ubuntu 24.04, Python 3.12.3 y Flask 3.1.3. Ahí también se abrió cada etapa en Chrome 158 y en Firefox 161, sin ventana: un programa leyó el título, los textos, el botón y el marco. Los mensajes de la consola son de Chrome; los de Firefox no los leímos. No probamos Windows, Mac ni Safari.

Tus programas no tienen que ser iguales a estos. Compará qué hacen y qué prueban.

## 1. Qué limita hoy el taller

1. Porque se lo pondría también a los `<script>` que llegaron en un comentario. El nonce sirve para distinguir los propios: si lo llevan todos, no distingue nada.
2. Que un script aprobado cargue otros sin que cada uno lleve su nonce. Los del taller no cargan ninguno, así que no hace falta. Ponerlo no está mal.
3. Que cada respuesta declare bien su `Content-Type`.

Los dos pedidos que faltaban, en `recorrer.py`:

```python
    yield "una dirección que no existe", ana.get("/no-existe")
    taller.romper()
    yield "una falla del servidor", ana.get("/reparaciones/1")
```

`antes.txt`:

```text
código CSP      aviso    nosniff  referrer pedido
200    -        -        -        -        ingresar, sin cuenta
200    -        -        sí       -        la lista
200    -        -        sí       -        una reparación
400    -        -        sí       -        un comentario vacío
200    -        -        -        -        un archivo
404    -        -        -        -        una dirección que no existe
500    -        -        sí       -        una falla del servidor
```

`nosniff` sale en la lista, en la reparación, en el comentario rechazado y también en la falla: las cuatro son rutas del grupo de `reparaciones.py`, y `rutas.after_request` vale para ese grupo. No sale al ingresar, que es de otro grupo, ni en el archivo, ni en la dirección que no existe.

En el navegador, el título termina en «A B»: se ejecutaron el `<script>` del primer comentario y el `onerror` del segundo. En la lista se ven «Hola» y «El taller se mudó», en negrita. El segundo comentario deja, a lo sumo, el lugar de una imagen rota. En el marco de `http://127.0.0.1:8019` se ve la reparación de Ana, con su cuenta.

**Demuestra** que un comentario ejecuta código en la página de esa reparación. **No demuestra** que haya pasado antes, ni que las otras páginas estén bien.

## 2. La política, en solo aviso

`taller/cabeceras.py`:

```python
"""Las cabeceras que salen con cada respuesta. create_app llama a instalar() una sola vez."""
import secrets

from flask import g

POLITICA = "script-src 'nonce-{}'; object-src 'none'; base-uri 'none'"


def nonce():
    """Un valor al azar por respuesta, el mismo para la cabecera y para la página."""
    if "nonce" not in g:
        g.nonce = secrets.token_urlsafe(16)
    return g.nonce


def agregar(respuesta):
    respuesta.headers["Content-Security-Policy-Report-Only"] = POLITICA.format(nonce())
    return respuesta


def instalar(app):
    app.after_request(agregar)
    app.jinja_env.globals["nonce"] = nonce
```

| Página | Qué script es | ¿Propio? | ¿Va a dar un aviso? |
| --- | --- | --- | --- |
| Reparación | El archivo `reparacion.js` | Sí | Sí: sale del taller, y no lleva nonce |
| Reparación | El bloque que escribe el paso | Sí | Sí |
| Reparación | El `onclick` del botón | Sí | Sí |
| Reparación | El `<script>` del primer comentario | No | Sí |
| Reparación | El `onerror` del segundo | No | Sí |
| Nueva | El archivo `costo.js` | Sí | Sí |

El tercer comentario no da aviso: no tiene código.

En Chrome 158, el aviso del archivo decía esto. Reemplazamos el valor del nonce por `…`:

> Loading the script 'http://127.0.0.1:8018/static/reparacion.js' violates the following Content Security Policy directive: "script-src 'nonce-…'". Note that 'script-src-elem' was not explicitly set, so 'script-src' is used as a fallback. The policy is report-only, so the violation has been logged but no further action has been taken.

Nombra el archivo, dice que no cumple `script-src` y aclara que solo quedó anotado. Los de un `<script>` escrito en la página empiezan con «Executing inline script», y los de un atributo, con «Executing inline event handler». El del `onerror` salió dos veces: en la reparación hubo seis renglones para cinco scripts.

El título sigue terminando en «A B». El modo de solo aviso no bloquea.

`recorrer.py` muestra `sí` en la columna `aviso` en los siete pedidos, porque `app.after_request` vale para toda la aplicación. `nosniff` sigue como estaba.

## 3. Adaptar lo propio y activar

En `reparacion.html`, el botón pierde el `onclick` y las dos etiquetas ganan el nonce:

```html
<button type="button" id="alternar">Mostrar u ocultar</button>
```

```html
<script nonce="{{ nonce() }}" src="{{ url_for('static', filename='reparacion.js') }}"></script>
<script nonce="{{ nonce() }}">
```

Al final de `static/reparacion.js`:

```js
document.getElementById("alternar").addEventListener("click", () => {
  document.getElementById("comentarios").toggleAttribute("hidden");
});
```

En `nueva.html`:

```html
<script nonce="{{ nonce() }}" src="{{ url_for('static', filename='costo.js') }}"></script>
```

Quedan avisos de dos scripts, los dos de los comentarios. En Chrome son tres renglones, porque el del `onerror` se repite. Ahí se cambia el nombre de la cabecera:

```python
    respuesta.headers["Content-Security-Policy"] = POLITICA.format(nonce())
```

| Qué | Sin política | En solo aviso | Activa |
| --- | --- | --- | --- |
| `<script>` del comentario | Se ejecuta | Se ejecuta | No se ejecuta |
| `onerror` del comentario | Se ejecuta | Se ejecuta | No se ejecuta |
| `<strong>` del comentario | En negrita | En negrita | **En negrita** |
| Paso, contador, botón y costo | Andan | Andan | Andan, porque se adaptaron |

Si se activa sin adaptar nada, el título queda bien y el paso, el contador, el botón y el costo dejan de andar.

En el código de la página, los tres comentarios están enteros, con sus etiquetas. La falla es la misma del comienzo. Cambió qué hace el navegador con ella.

**Demuestra** que esos dos textos ya no se ejecutan en ese navegador. **No demuestra** que el taller trate bien el texto ajeno: el tercero muestra que no.

## 4. En todas las respuestas, con pruebas

Van adentro de la clase `Cabeceras`, debajo del control:

```python
    def nonce_de(self, respuesta):
        politica = respuesta.headers.get("Content-Security-Policy", "")
        self.assertIn("'nonce-", politica)
        return politica.split("'nonce-")[1].split("'")[0]

    def test_cada_respuesta_trae_las_tres_cabeceras(self):
        for nombre, respuesta in respuestas(self.taller):
            with self.subTest(nombre):
                politica = respuesta.headers.get("Content-Security-Policy", "")
                for parte in ("script-src 'nonce-", "object-src 'none'", "base-uri 'none'",
                              "frame-ancestors 'none'"):
                    self.assertIn(parte, politica)
                self.assertEqual(respuesta.headers.get("X-Content-Type-Options"), "nosniff")
                self.assertEqual(respuesta.headers.get("Referrer-Policy"), "same-origin")

    def test_el_nonce_cambia_en_cada_respuesta(self):
        nonces = [self.nonce_de(respuesta) for _, respuesta in respuestas(self.taller)]
        self.assertEqual(len(set(nonces)), len(nonces))

    def test_los_scripts_llevan_el_nonce_de_su_cabecera(self):
        ana = self.taller.cliente("ana")
        for ruta in ("/reparaciones/1", "/reparaciones/nueva"):
            with self.subTest(ruta):
                respuesta = ana.get(ruta)
                scripts = respuesta.text.count("<script")
                self.assertGreater(scripts, 0)
                self.assertEqual(respuesta.text.count(f'nonce="{self.nonce_de(respuesta)}"'), scripts)
```

Elegimos `same-origin`: a otro sitio no le llega nada, y los formularios del taller siguen mandando su origen. También cumplen `strict-origin-when-cross-origin`, `strict-origin`, `origin` y `origin-when-cross-origin`, que a otro sitio le mandan a lo sumo el origen. `no-referrer` tampoco manda la ruta. Pero los formularios propios llegan con `Origin: null`, y el taller rechazaría los de un navegador que no mande `Sec-Fetch-Site`, porque ahí decide con `Origin`. `unsafe-url` y `no-referrer-when-downgrade` no cumplen: le mandan la ruta a otros sitios.

Los renglones de `rojo.txt` que importan, sacados con `grep -E "^(FAIL|ERROR|AssertionError|Ran|OK)" rojo.txt`, sin el tiempo y con `…` en lugar del nonce:

```text
FAIL: test_cada_respuesta_trae_las_tres_cabeceras (test_cabeceras.Cabeceras.test_cada_respuesta_trae_las_tres_cabeceras) [ingresar, sin cuenta]
AssertionError: "frame-ancestors 'none'" not found in "script-src 'nonce-…'; object-src 'none'; base-uri 'none'"
FAIL: test_cada_respuesta_trae_las_tres_cabeceras (test_cabeceras.Cabeceras.test_cada_respuesta_trae_las_tres_cabeceras) [la lista]
AssertionError: "frame-ancestors 'none'" not found in "script-src 'nonce-…'; object-src 'none'; base-uri 'none'"
FAIL: test_cada_respuesta_trae_las_tres_cabeceras (test_cabeceras.Cabeceras.test_cada_respuesta_trae_las_tres_cabeceras) [una reparación]
AssertionError: "frame-ancestors 'none'" not found in "script-src 'nonce-…'; object-src 'none'; base-uri 'none'"
FAIL: test_cada_respuesta_trae_las_tres_cabeceras (test_cabeceras.Cabeceras.test_cada_respuesta_trae_las_tres_cabeceras) [un comentario vacío]
AssertionError: "frame-ancestors 'none'" not found in "script-src 'nonce-…'; object-src 'none'; base-uri 'none'"
FAIL: test_cada_respuesta_trae_las_tres_cabeceras (test_cabeceras.Cabeceras.test_cada_respuesta_trae_las_tres_cabeceras) [un archivo]
AssertionError: "frame-ancestors 'none'" not found in "script-src 'nonce-…'; object-src 'none'; base-uri 'none'"
FAIL: test_cada_respuesta_trae_las_tres_cabeceras (test_cabeceras.Cabeceras.test_cada_respuesta_trae_las_tres_cabeceras) [una dirección que no existe]
AssertionError: "frame-ancestors 'none'" not found in "script-src 'nonce-…'; object-src 'none'; base-uri 'none'"
FAIL: test_cada_respuesta_trae_las_tres_cabeceras (test_cabeceras.Cabeceras.test_cada_respuesta_trae_las_tres_cabeceras) [una falla del servidor]
AssertionError: "frame-ancestors 'none'" not found in "script-src 'nonce-…'; object-src 'none'; base-uri 'none'"
Ran 4 tests
FAILED (failures=7)
```

Falla una sola prueba, una vez por respuesta: falta `frame-ancestors`, que es lo primero que no encuentra. Las del nonce pasan, porque la política ya estaba activa. Por eso hace falta el punto 7: para verlas fallar.

El final de `cabeceras.py` queda así:

```python
POLITICA = "script-src 'nonce-{}'; object-src 'none'; base-uri 'none'; frame-ancestors 'none'"
```

```python
def agregar(respuesta):
    respuesta.headers["Content-Security-Policy"] = POLITICA.format(nonce())
    respuesta.headers["X-Content-Type-Options"] = "nosniff"
    respuesta.headers["Referrer-Policy"] = "same-origin"
    return respuesta
```

`recorrer.py`, después:

```text
código CSP      aviso    nosniff  referrer pedido
200    sí       -        sí       sí       ingresar, sin cuenta
200    sí       -        sí       sí       la lista
200    sí       -        sí       sí       una reparación
400    sí       -        sí       sí       un comentario vacío
200    sí       -        sí       sí       un archivo
404    sí       -        sí       sí       una dirección que no existe
500    sí       -        sí       sí       una falla del servidor
```

Con un nonce fijo falla `test_el_nonce_cambia_en_cada_respuesta`:

```text
FAIL: test_el_nonce_cambia_en_cada_respuesta (test_cabeceras.Cabeceras.test_el_nonce_cambia_en_cada_respuesta)
AssertionError: 1 != 7
Ran 5 tests
FAILED (failures=1)
```

La página se ve igual: los scripts propios andan y los comentarios no se ejecutan. Mirándola una vez no se nota. Se nota cuando alguien copia el valor.

En `http://127.0.0.1:8019`, el marco ya no muestra la reparación, y la consola de Chrome dice que `frame-ancestors` no lo permite. El puerto alcanza para que sea otro origen: con `'self'` tampoco se ve.

**Demuestra** que las siete respuestas del recorrido llevan las cabeceras. **No demuestra** nada de una respuesta que no pase por Flask.

## 5. La causa

```python
    def test_un_comentario_sale_como_texto(self):
        ana = self.taller.cliente("ana")
        ana.post("/reparaciones/1/comentarios",
                 data={"texto": 'Hola <script>document.title += " A"</script>'})
        pagina = ana.get("/reparaciones/1").text
        self.assertNotIn("<script>document.title", pagina)
        self.assertIn("Hola &lt;script&gt;document.title", pagina)
```

La segunda comprobación cuida que el comentario siga estando: una página que no lo muestra también pasa la primera.

En `reparacion.html`:

```html
{% for c in comentarios %}<li>{{ c.nombre }}: {{ c.texto }}</li>
```

Los tres comentarios se ven tal como se escribieron, con sus signos. La consola no tiene ningún aviso de la política, porque ya no hay nada que frenar.

Las pruebas y lo que dice el verificador sobre ellas:

```text
.....
----------------------------------------------------------------------
Ran 5 tests

OK
```

```text
== Tus pruebas
bien  con tu aplicación pasan las 5
bien  si la aplicación no manda la política en el 404, falla al menos una
bien  si la aplicación no manda nosniff en el 500, falla al menos una
bien  si la aplicación no manda Referrer-Policy en el 200, falla al menos una
bien  si la aplicación manda la política en solo aviso, falla al menos una
bien  si la aplicación no manda frame-ancestors, falla al menos una
bien  si la aplicación repite el nonce, falla al menos una
bien  si la aplicación pone en la página otro nonce, falla al menos una
bien  si la aplicación muestra los comentarios sin escape, falla al menos una
Todo bien.
```

| Cabecera | Qué limita | Qué no | Cómo se comprobó |
| --- | --- | --- | --- |
| CSP, `script-src` con nonce | Que se ejecute código sin el nonce de esa respuesta: etiquetas, atributos y `javascript:` | El HTML ajeno sin código. Tampoco lo que haga un script propio | El recorrido y el nonce, con pruebas. Que no se ejecute, en el navegador |
| CSP, `frame-ancestors` | Que otra página lo muestre en un marco | Que lo enlace, lo copie o le mande un formulario | Que está, con la prueba. El marco vacío, en el navegador |
| `X-Content-Type-Options` | Que el navegador cambie el tipo declarado | Un tipo mal declarado | Que está, con la prueba. Lo que hace, leído |
| `Referrer-Policy` | Qué se le cuenta a otro sitio al salir | Lo que queda en el historial y en los registros | Que está, con la prueba. Lo que hace, leído |

## 6. HSTS, en papel

1. Nada. El navegador la ignora si llega por HTTP, y tampoco guarda HSTS para una dirección IP.
2. `includeSubDomains` alcanza a `stock.taller.example`. Cualquier teléfono que haya entrado a `https://taller.example` va a pedir el inventario por HTTPS, donde no hay nadie que conteste. Dura hasta `max-age`, 63072000 segundos, dos años, contados desde la última respuesta que trajo la cabecera. Quien entra solo al inventario no se entera, y por eso el problema parece caprichoso.
3. No. El navegador ya la guardó. Hay que mandar `max-age=0` por HTTPS, y vale para quien vuelva a entrar a `https://taller.example`. Pasar el inventario a HTTPS lo arregla para todos. Si además pidieron entrar en la lista de `preload`, salir de ahí es otro trámite, y lento.
4. Una respuesta posible: `Strict-Transport-Security: max-age=86400`, sin nada más. Antes de subir a una semana y después a meses, comprobar que todo `taller.example` anda por HTTPS y que el certificado se renovó solo al menos una vez. `includeSubDomains`, recién cuando el inventario y los demás nombres anden por HTTPS. `preload`, al final, o nunca. Otro plazo corto también vale, si decís qué lo haría subir.
5. Los clientes que ya la guardaron no pueden seguir de todos modos: quedan afuera hasta que se renueve. Sin HSTS, el navegador avisa y deja la opción de seguir. Es lo que se busca, porque esa opción es la que aprovecha quien se mete en el medio. Pero obliga a cuidar la renovación.

HSTS tampoco cubre la primera visita por HTTP, antes de que el navegador la conozca, ni tiene que ver con XSS.

## 7. Sin ayuda: la huerta

El CI también armó la huerta, con un comienzo que lee los avisos y los pedidos de un archivo, y probó los siete casos en los mismos navegadores. El título quedó en «Huerta» en el A, en «B» en el B y en «C» en el C.

| Caso | Qué pasa |
| --- | --- |
| A | No se ejecuta. El inicio manda la política, y ese script no lleva nonce |
| B | **Se ejecuta.** `NONCE` se calcula una vez, al arrancar el programa. El valor copiado sirve hasta el próximo reinicio, para cualquiera que abra el inicio |
| C | **Se ejecuta.** `/pedidos` tiene la misma falla y no manda ninguna política activa. La de solo aviso habla de marcos, y no bloquea |
| D | Se ve como un título de la página. No es código |
| E | No pasa nada. El `onclick` es propio y la política lo bloquea: se rompió una función de la huerta |
| F | Se muestra. `frame-ancestors` está solo en la cabecera de solo aviso |
| G | Contesta 404 con la cabecera de solo aviso. No trae `nosniff`, que sale solo con el 200, ni una CSP activa |

**Dictamen.** Es cierto que el inicio tiene una política con nonce, que el título estaba bien y que la fecha aparecía. No se sigue que los avisos no puedan ejecutar nada (B) ni que nadie los ponga en un marco (F). Que nosniff sale siempre es falso (G). Lo que probó es que un script propio anda. No probó un aviso con código, ni el botón, ni la otra página, ni un error.

**Cambios, en orden:**

1. Sacar `| safe` de las dos plantillas. Es la causa, y resuelve A, B, C y D.
2. Un nonce nuevo por respuesta, en lugar de una constante.
3. Pasar la política a `limitar`, activa y sin el `if`, con `frame-ancestors 'none'` y nosniff. Conviene mandarla primero en solo aviso y recorrer las dos páginas.
4. Pasar el `onclick` a un script con nonce.

**Pruebas mínimas.** Dos pedidos seguidos al inicio, con nonce distinto. `/`, `/pedidos` y una dirección que no existe, con las mismas cabeceras activas. Un aviso y un pedido con `<`, que salgan escritos. Y en el navegador, apretar el botón y mirar el marco.

**Qué no se puede saber.** Si alguien ya dejó un aviso así: hay que mirar los guardados. Quién puede escribir avisos y pedidos. Qué cabeceras agrega o saca otro servidor que esté delante, si lo hay.
