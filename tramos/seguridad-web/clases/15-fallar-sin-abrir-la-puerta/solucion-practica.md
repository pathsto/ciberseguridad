# Solución: tres fallas y un registro

@@INTRO@@

## 3

```python
    def test_sin_repuesto_no_queda_nada_a_medias(self):
        antes = self.taller.como_quedo(3)
        self.tomas.post("/reparaciones/3/terminar")
        self.assertEqual(self.taller.como_quedo(3), antes)

    def test_la_pagina_de_error_no_muestra_nada_interno(self):
        respuesta = self.tomas.post("/reparaciones/3/terminar")
        self.assertEqual(respuesta.status_code, 500)
        for interno in ("UPDATE", "SELECT", ".py", "Traceback"):
            self.assertNotIn(interno, respuesta.text)
```

```python
def puede_ver(cuenta, reparacion):
    """Coordinación ve todas. Las demás cuentas, las propias, las que reparan y las autorizadas."""
    if cuenta["rol"] == "coordinacion":
        return True
    if cuenta["id"] in (reparacion["cliente_id"], reparacion["tecnico_id"]):
        return True
    try:
        return cuenta["id"] in json.loads(reparacion["autorizadas"])
    except Exception:
        return False
```

```python
def terminar(con, reparacion, cuenta):
    """La marca como terminada, deja un comentario y descuenta el repuesto que se usó."""
    numero, tipo = reparacion["id"], reparacion["tipo"]
    with con:
        con.execute("UPDATE reparaciones SET estado = 'terminada' WHERE id = ?", (numero,))
        con.execute("INSERT INTO comentarios (reparacion_id, cuenta_id, texto) VALUES (?, ?, ?)",
                    (numero, cuenta["id"], "Lista para retirar."))
        con.execute("UPDATE repuestos SET cantidad = cantidad - 1 WHERE tipo = ?", (tipo,))
```

```python
from flask import render_template
from werkzeug.exceptions import HTTPException

from .registro import referencia


def preparar(app):
    @app.errorhandler(Exception)
    def algo_fallo(error):
        if isinstance(error, HTTPException):
            return error  # un 403 o un 404: ya es una respuesta, no una falla
        return render_template("error.html", referencia=referencia()), 500
```

```html
<p role="alert">Algo falló y no pudimos completar lo que pediste.
Si nos escribís, mandanos esta referencia: {{ referencia }}</p>
```

## 4

```python
    def test_la_comprobacion_que_falla_queda_anotada(self):
        self.ana.get("/reparaciones/4")
        errores = [e["objeto"] for e in self.taller.eventos() if e["resultado"] == "error"]
        self.assertEqual(errores, ["reparacion:4"])

    def test_la_pagina_trae_la_referencia_de_su_evento(self):
        respuesta = self.tomas.post("/reparaciones/3/terminar")
        evento = self.taller.eventos()[-1]
        self.assertEqual(evento["resultado"], "error")
        self.assertIn(evento["referencia"], respuesta.text)

    def test_un_evento_tiene_todos_los_campos(self):
        self.ana.get("/reparaciones/1")
        evento = self.taller.eventos()[-1]
        self.assertEqual(evento["actor"], "ana")
        self.assertIsNone(evento["a_nombre_de"])
        self.assertEqual(evento["accion"], "ver")
        self.assertEqual(evento["objeto"], "reparacion:1")
        self.assertEqual(evento["resultado"], "hecho")
        self.assertIn("referencia", evento)
        self.assertTrue(evento["hora"].endswith("+00:00"))

    def test_un_salto_de_linea_no_inventa_un_evento(self):
        nombre = "ana\n10/03 09:00 carla salir cuenta:carla"
        self.taller.visita().post("/ingresar", data={"nombre": nombre, "clave": "x"})
        eventos = self.taller.eventos()
        self.assertEqual(len(eventos), 1)
        self.assertIsNone(eventos[0]["actor"])
        self.assertEqual(eventos[0]["objeto"], "cuenta:" + nombre)

    def test_ni_las_claves_ni_la_cookie_se_anotan(self):
        visita = self.taller.visita()
        visita.post("/ingresar", data={"nombre": "ana", "clave": "bulon-gris-20"})
        visita.post("/ingresar", data={"nombre": "ana", "clave": CLAVE})
        visita.get("/reparaciones/1")
        for secreto in ("bulon-gris-20", CLAVE, visita.get_cookie("sesion").value):
            self.assertNotIn(secreto, self.taller.registro())

    def test_el_agente_actua_a_nombre_de_ana(self):
        self.ana.get("/resumen")
        evento = self.taller.eventos()[-1]
        self.assertEqual(evento["actor"], "agente")
        self.assertEqual(evento["a_nombre_de"], "ana")
```

```python
def anotar(accion, objeto, resultado, error=None):
    """Agrega un evento. El resultado es hecho, negado o error."""
    cuenta = g.get("cuenta")
    persona = cuenta["nombre"] if cuenta else None
    por_agente = g.get("por_agente", False)
    evento = {
        "hora": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "actor": "agente" if por_agente else persona,
        "a_nombre_de": persona if por_agente else None,
        "accion": accion,
        "objeto": objeto,
        "resultado": resultado,
        "referencia": referencia(),
    }
    if error is not None:
        evento["error"] = lugar(error)
    with open(current_app.config["REGISTRO"], "a", encoding="utf-8") as hoja:
        hoja.write(json.dumps(evento) + "\n")
```

```python
    except Exception as error:
        anotar("comprobar permiso", f"reparacion:{reparacion['id']}", "error", error)
        return False
```

```python
        anotar(request.method, request.path, "error", error)
        return render_template("error.html", referencia=referencia()), 500
```
