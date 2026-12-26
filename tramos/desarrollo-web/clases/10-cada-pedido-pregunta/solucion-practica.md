# Una resolución de referencia

Hay muchas soluciones correctas. Compará qué contesta cada pedido, no los renglones. Las salidas son de la prueba del laboratorio, corrida en el CI el 23 de diciembre de 2026 con Python 3.12.3 y Flask 3.1.3.

## 1. La tabla

- **«Deny by Default»:** si ninguna regla coincide, la aplicación igual tiene que decidir, y conviene que la respuesta sea no.
- **«Validate the Permissions on Every Request»:** alcanza con que falte una sola comprobación. Por eso recomienda una configuración para toda la aplicación, y no una por función.
- **§15.5.4:** el servidor entendió el pedido y se niega a cumplirlo. Si quiere ocultar que eso existe, puede contestar 404.

```python
TABLA = [
    ("nadie", "listar", None, False, 303),
    ("nadie", "cargar", None, False, 303),
    ("nadie", "ver", "ajeno", False, 303),
    ("nadie", "cambiar_estado", "ajeno", False, 303),
    ("nadie", "salir", None, False, 303),

    ("vive", "listar", None, True, 200),
    ("vive", "cargar", None, True, 303),
    ("vive", "ver", "propio", True, 200),
    ("vive", "ver", "ajeno", False, 404),
    ("vive", "cambiar_estado", "propio", False, 403),
    ("vive", "cambiar_estado", "ajeno", False, 404),
    ("vive", "salir", None, True, 303),

    ("mantenimiento", "listar", None, True, 200),
    ("mantenimiento", "cargar", None, False, 403),
    ("mantenimiento", "ver", "ajeno", True, 200),
    ("mantenimiento", "cambiar_estado", "ajeno", True, 303),
    ("mantenimiento", "salir", None, True, 303),

    ("agente", "listar", None, False, 403),
    ("agente", "cargar", None, False, 403),
    ("agente", "ver", "propio", False, 404),
    ("agente", "ver", "ajeno", False, 404),
    ("agente", "cambiar_estado", "propio", False, 404),
    ("agente", "cambiar_estado", "ajeno", False, 404),
    ("agente", "salir", None, True, 303),
]
```

Son 9 sí y 15 no. Las que más se discuten:

- **`vive`, `cambiar_estado`, `propio`: 403.** Ya ve ese arreglo, así que un 404 no ocultaría nada y confundiría.
- **`vive`, `cambiar_estado`, `ajeno`: 404.** Un 403 le diría que el arreglo existe.
- **`mantenimiento`, `cargar`: 403.** Ninguna regla se lo da. Si la cooperativa quiere otra cosa, cambia la regla y después la tabla.
- **`agente`, `ver`, `propio`: 404.** Que figure a su nombre no alcanza: la regla del «suyo» es para quien vive ahí.

**Lo que esto no demuestra:** que las reglas sean las que la cooperativa necesita. La tabla dice lo que se decidió, no si está bien decidido.

## 2. Un botón menos

En `detalle.html`, el formulario queda adentro de una condición:

```html
      {% if persona.rol == "mantenimiento" %}
      <form method="post" action="/arreglos/{{ arreglo.id }}/estado">
        …
      </form>
      {% endif %}
```

El formulario desaparece de la página de Renata. El pedido con `pedir.py` contesta 303 y el estado cambia igual: `cambiar_estado` no sabe si había un botón. Ocultarlo sirve, porque no se ofrece algo que va a fallar, pero no decide nada.

## 3. La función

La prueba, primero:

```python
    def test_funcion(self):
        for quien, accion, cual, esperado, _ in TABLA:
            with self.subTest(quien=quien, accion=accion, cual=cual):
                self.assertEqual(puede(la_persona(quien), accion, el_arreglo(quien, cual)), esperado)
```

Con la función que deja pasar todo, fallan **15**: las filas que dicen que no. Después:

```python
def puede(persona, accion, arreglo=None):
    if persona is None:
        return False
    if accion == "salir":
        return True
    if persona["rol"] == "mantenimiento":
        return accion in ("listar", "ver", "cambiar_estado")
    if persona["rol"] == "vive":
        if accion in ("listar", "cargar"):
            return True
        if accion == "ver" and arreglo is not None:
            return arreglo["creado_por"] == persona["id"]
    return False
```

El último renglón es la regla de la clase. El rol `agente` no aparece en ningún lado: no hizo falta prohibirle nada.

**Lo que esto no demuestra:** que la aplicación use la función. A esta altura no la llama nadie.

## 4. En cada pedido

```python
    def test_pedidos(self):
        for quien, accion, cual, esperado, codigo in TABLA:
            with self.subTest(quien=quien, accion=accion, cual=cual):
                resultado = hacer(quien, accion, cual)
                self.assertEqual((resultado.codigo, resultado.hecho), (codigo, esperado))

    def test_lista(self):
        self.assertEqual(lista("vive"), {7, 12})
        self.assertEqual(lista("mantenimiento"), {7, 9, 12, 13, 16})
```

El código no alcanza: `nadie`, `cargar` y `vive`, `cargar` contestan 303, y solo el segundo guardó algo.

Antes de tocar `app.py`, `test_pedidos` falla en **10** filas: tres de quien vive ahí, una de mantenimiento y seis del agente. Las de `nadie` pasan, porque cada ruta ya llama a `con_sesion`. `test_lista` también falla: Renata ve los cinco.

```python
def pedir_arreglo(persona, accion, numero):
    encontrados = base.filas("SELECT * FROM arreglos WHERE id = ?", (numero,))
    if not encontrados or not puede(persona, "ver", encontrados[0]):
        abort(404, description=NO_ESTA)
    if not puede(persona, accion, encontrados[0]):
        abort(403, description="Podés ver este arreglo, pero no cambiarlo.")
    return encontrados[0]
```

El 404 sale de un solo lugar, así que el arreglo que no existe y el ajeno contestan lo mismo, letra por letra. En `ver_lista` cambia un renglón:

```python
def ver_lista():
    persona = sesiones.con_sesion()
    arreglos = [arreglo for arreglo in base.filas("SELECT * FROM arreglos ORDER BY creado_en DESC, id DESC")
                if puede(persona, "ver", arreglo)]
    return render_template("lista.html", persona=persona, arreglos=arreglos)
```

Y la condición de la plantilla puede preguntarle a la misma función. En `ver_arreglo`:

```python
def ver_arreglo(numero):
    persona = sesiones.con_sesion()
    arreglo = pedir_arreglo(persona, "ver", numero)
    return render_template("detalle.html", persona=persona, arreglo=arreglo,
                           puede_cambiar=puede(persona, "cambiar_estado", arreglo))
```

Con eso, la plantilla dice `{% if puede_cambiar %}` y la regla queda escrita una sola vez.

Quedan **3** filas en rojo: `mantenimiento` carga, y `agente` lista y carga. No son sobre un arreglo, así que ninguna ruta preguntó.

Del 13, Renata puede suponer que existe o existió, porque los números van seguidos. No sabe de quién es ni qué dice, y el 404 no se lo confirma.

También vale filtrar la lista en la consulta, con `WHERE creado_por = ?` para quien vive ahí. Con miles de arreglos conviene, y la regla queda en dos lugares: `test_lista` es lo que avisa si uno cambia y el otro no.

## 5. La ruta olvidada

Sin el control, `/contactos` contesta 200 a cualquiera, también a quien no entró. La función `puede` está bien escrita y no sirvió de nada: nadie la llamó. Ninguna prueba nueva avisa: la tabla no tiene una fila para `/contactos`.

Si `before_request` devuelve algo, esa es la respuesta y la ruta no corre; si devuelve `None`, sigue.

```python
RUTAS = {
    "entrar": PUBLICA,
    "estado": PUBLICA,
    "static": PUBLICA,
    "salir": "salir",
    "ver_lista": "listar",
    "ver_formulario": "cargar",
    "cargar_arreglo": "cargar",
    "ver_arreglo": "ver",
    "cambiar_estado": "cambiar_estado",
}
```

```python
def controlar():
    if request.endpoint is None:
        return None
    accion = RUTAS.get(request.endpoint)
    if accion is None:
        abort(403, description="Esta ruta no tiene un permiso asignado.")
    if accion == PUBLICA:
        return None
    persona = sesiones.con_sesion()
    if accion not in SOBRE_UN_ARREGLO and not puede(persona, accion):
        abort(403, description="Tu cuenta no puede hacer esto.")
    return None
```

```python
    def test_ruta_que_no_figura(self):
        with aplicacion() as app:
            app.add_url_rule("/olvidada", "olvidada", lambda: "hola")
            for quien in ("nadie", "vive", "mantenimiento"):
                self.assertEqual(pedir(app, quien, "GET", "/olvidada").status_code, 403)
```

Con el control, `/contactos` da **403** a todos, también a mantenimiento. Está bien: nadie decidió todavía quién puede verla. Para abrirla hay que agregar una acción a la tabla y la ruta a `RUTAS`.

- `/no-existe` sigue en 404: no hay una función que proteger.
- Si te olvidaste de `static`, las páginas salen sin estilos: la hoja da 403.
- Que quien no entró reciba 303 en vez de 403 en una ruta que no figura también vale. Lo que importa es que la función no corra.

**Lo que esto no demuestra:** que una ruta que sí figura pregunte por el arreglo. Si en `RUTAS` hay una ruta nueva con la acción `ver` y su función busca el arreglo sin pasar por `pedir_arreglo`, el control la deja pasar y muestra cualquiera.

## 6. Los informes de la academia

Hay ocho pedidos, tres defectos y una ruta que parece un defecto y no lo es.

| Pedido | Ahora | Con los cambios | Quién lo decide |
| --- | --- | --- | --- |
| Tomás, `GET /informes/31` | 200 | 200 | La ruta, con `puede` |
| Tomás, `GET /informes/32` | 404 | 404 | La ruta, con `puede` |
| Tomás, `GET /informes/32/imprimir` | **200** | 404 | Hoy, nadie: la ruta no pregunta |
| Tomás, `POST /informes/32` | **403** | 404 | La ruta, con `puede` |
| Tomás, `POST /informes/31` | 403 | 403 | La ruta, con `puede` |
| Berta, `POST /informes/31` | **303** | 403 | `puede`, que hoy le dice que sí a todo |
| Berta, `GET /planilla` | 403 | 403 | El control: no está en `RUTAS` |
| Sin entrar, `GET /informes/31` | 303 | 303 | El control |

**Los tres defectos:**

1. **`puede` le da a dirección cualquier acción.** La regla dice que ve todos y no corrige ninguno. `return True` contesta por acciones que nadie pensó.
2. **`imprimir_informe` no pregunta.** Está en `RUTAS` con la acción `ver`, y el control solo mira que la ruta figure y que la persona haya entrado. Tomás imprime el informe de Lara.
3. **`corregir_informe` contesta 403 por un informe que Tomás no puede ver.** Con eso se entera de que el 32 existe. El 403 de su propio informe, en cambio, está bien.

`/planilla` no es un defecto: ninguna regla la nombra y está cerrada. Que dirección la quiera es motivo para decidirlo, no para que ya esté abierta.

**Los cambios:**

```python
def puede(persona, accion, informe):
    if persona["rol"] == "direccion":
        return accion == "ver"
    if persona["rol"] == "docente" and informe["docente_id"] == persona["id"]:
        return accion in ("ver", "corregir")
    if persona["rol"] == "estudiante" and informe["estudiante_id"] == persona["id"]:
        return accion == "ver"
    return False


def pedir_informe(accion, numero):
    informe = buscar(numero)
    if informe is None or not puede(persona_actual(), "ver", informe):
        abort(404)
    if not puede(persona_actual(), accion, informe):
        abort(403)
    return informe


@app.get("/informes/<int:numero>")
def ver_informe(numero):
    return render_template("informe.html", informe=pedir_informe("ver", numero))


@app.get("/informes/<int:numero>/imprimir")
def imprimir_informe(numero):
    return render_template("imprimir.html", informe=pedir_informe("ver", numero))


@app.post("/informes/<int:numero>")
def corregir_informe(numero):
    guardar(pedir_informe("corregir", numero), request.form)
    return redirect(f"/informes/{numero}", 303)
```

También vale escribir las preguntas en cada ruta, si están las dos y en ese orden.

**La frase de Olga** se cae con la impresión: la ruta figura, el control corre y el informe ajeno sale igual. El control sabe qué ruta es; no sabe de quién es el dato.

**Las pruebas:** la tabla de rol, acción y relación encuentra el primer defecto si tiene la fila «dirección, corregir». El segundo aparece solo si se prueba **cada ruta**, porque la acción `ver` ya estaba probada con la otra. El tercero, si la prueba compara el código y no solo que haya sido un rechazo.

> **Fuente:** «Deny by Default» y «Validate the Permissions on Every Request», parafraseados de la [Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). El 403 y el 404, de [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.5.4), que solo se enlaza. `before_request`, de la [API de Flask](https://flask.palletsprojects.com/en/stable/api/#flask.Flask.before_request), de Pallets, [BSD-3-Clause](https://github.com/pallets/flask/blob/main/LICENSE.txt). El código y los casos son propios.
