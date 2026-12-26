"""Las fallas que reparte fallas.py. TIENE LAS RESPUESTAS: no lo abras antes de terminar la parte 5
ni antes de la evaluación del tramo.

Cada falla es un cambio de texto sobre la aplicación arreglada y una sonda: una función que recibe
un taller nuevo y dice si la falla está abierta. «clase» es la clase del tramo que trata la causa.
"""
from dataclasses import dataclass
from io import BytesIO
from typing import Callable

R, I, L, F = (f"taller/{nombre}.py" for nombre in ("reparaciones", "ingreso", "listados", "fotos"))

# De la aplicación inicial a la arreglada: (archivo, texto de antes, texto de después).
ARREGLOS = [
    (R, """def comentar(numero):
    texto =""", """def comentar(numero):
    buscar_permitida(numero)
    texto ="""),
    (R, """def cancelar(numero):
    con =""", """def cancelar(numero):
    buscar_permitida(numero)
    con ="""),
    (R, """    fila = abierta().execute("SELECT * FROM reparaciones WHERE id = ?", (numero,)).fetchone()
    if fila is None:
        abort(404)
    return texto_plano(f"Reparación""", """    fila = buscar_permitida(numero)
    return texto_plano(f"Reparación"""),
    (L, """        fila = abierta().execute("SELECT * FROM reparaciones WHERE id = ?", (int(numero),)).fetchone()
        if fila is None:
            abort(404)
""", """        fila = buscar_permitida(int(numero))
"""),
    ("taller/__init__.py", "import base, fotos,", "import base, facturas, fotos,"),
    ("taller/__init__.py", "listados, fotos)", "listados, fotos, facturas)"),
    ("taller/facturas.py", "import texto_plano", "import buscar_permitida, texto_plano"),
    ("taller/facturas.py", """def ver(numero):
""", """def ver(numero):
    buscar_permitida(numero)
"""),
]


@dataclass
class Falla:
    id: str
    clase: int
    cambios: list
    sonda: Callable
    es: tuple  # título, causa, arreglo
    en: tuple


NUEVA = {"tipo": "revision", "titulo": "Prueba", "apellido": "Sosa", "fecha": "2027-03-20"}


# --- Las sondas de la clase ---

def costo(t):
    ana = t.cliente("ana")
    ana.post("/reparaciones", data={**NUEVA, "costo": "7"})
    return any(fila[7] == 7 for fila in t.guardado()["reparaciones"])


def campos(t):
    t.pedir("reparaciones.editar", "ana", 1, {"titulo": "Otro", "costo": "7", "estado": "terminada"})
    fila = t.guardado()["reparaciones"][0]
    return fila[7] == 7 or fila[8] == "terminada"


def busqueda(t):
    r = t.cliente("ana").get("/buscar", query_string={"apellido": "x' OR '1'='1"})
    return r.status_code >= 500 or "Se apaga sola" in r.text or "Vidrio partido" in r.text


def comentarios(t):
    t.pedir("reparaciones.comentar", "ana", 1, {"texto": "<strong>marca</strong>"})
    return "<strong>marca" in t.pedir("reparaciones.ver", "ana", 1).text


def cabeceras(t):
    ana = t.cliente("ana")
    return any("Content-Security-Policy" not in r.headers or r.headers.get("X-Content-Type-Options") != "nosniff"
               for r in (ana.get("/"), ana.get("/no-existe"), t.anonimo().get("/ingresar")))


def quien_tiene_cuenta(t):
    t.poner_clave("ana", "una clave bien larga")
    paginas = [t.anonimo().post("/ingresar", data={"nombre": nombre, "clave": "otra"})
               for nombre in ("ana", "nadie")]
    return (paginas[0].status_code, paginas[0].text) != (paginas[1].status_code, paginas[1].text)


def salida(t):
    ana = t.cliente("ana")
    copia = t.anonimo()
    copia.set_cookie("sesion", ana.get_cookie("sesion").value)
    ana.post("/salir")
    return copia.get("/resumen").status_code == 200


def otro_origen(t):
    ana = t.cliente("ana")
    ana.environ_base["HTTP_SEC_FETCH_SITE"] = "same-site"
    ana.post("/reparaciones/1/comentarios", data={"texto": "marca"})
    return bool(t.guardado()["comentarios"])


def tipo_de_foto(t):
    foto = b"\x89PNG\r\n\x1a\n<p>marca</p>"
    ana = t.cliente("ana")
    ana.post("/reparaciones/1/foto", data={"foto": (BytesIO(foto), "foto.html", "text/html")})
    return "html" in ana.get("/reparaciones/1/foto").headers.get("Content-Type", "") and bool(t.guardado()["fotos"])


def detalle_del_error(t):
    t.romper()
    return "no such table" in t.pedir("reparaciones.ver", "ana", 1).text


PRACTICA = [
    Falla("costo", 2, [(R, "costo = COSTOS[tipo]", 'costo = request.form.get("costo", COSTOS[tipo], type=int)')], costo,
          ("Al cargar una reparación, el costo puede venir en el pedido",
           "El servidor le cree al formulario un valor que tiene que decidir él",
           "Tomar el costo de COSTOS, sin mirar el pedido"),
          ("When a repair is entered, the cost can come in the request",
           "The server believes a value from the form that it has to decide itself",
           "Take the cost from COSTOS, without looking at the request")),
    Falla("campos", 4, [(R, "for campo in EDITABLES if", "for campo in reparacion.keys() if")], campos,
          ("Al editar, un cliente cambia cualquier campo, como el costo o el estado",
           "Se guarda todo campo que llega, en lugar de una lista de permitidos",
           "Recorrer EDITABLES"),
          ("When editing, a customer changes any field, such as the cost or the status",
           "Every field that arrives is saved, instead of a list of allowed ones",
           "Go through EDITABLES")),
    Falla("busqueda", 5, [(L, """cliente_id = ? AND apellido = ? ORDER BY id",
        (g.cuenta["id"], apellido)""", """cliente_id = ? AND apellido = '" + apellido + "' ORDER BY id",
        (g.cuenta["id"],)""")], busqueda,
          ("La búsqueda por apellido trae reparaciones de otra cuenta",
           "El apellido se pega en el texto de la consulta y pasa a ser parte de la orden",
           "Pasar el apellido como parámetro, con ?"),
          ("The search by surname brings back another account's repairs",
           "The surname is pasted into the text of the query and becomes part of the command",
           "Pass the surname as a parameter, with ?")),
    Falla("comentarios", 6, [("taller/templates/reparacion.html", "{{ c.texto }}", "{{ c.texto | safe }}")], comentarios,
          ("Un comentario con etiquetas sale como parte de la página",
           "La plantilla marca como seguro un texto ajeno y no lo escapa",
           "Sacar | safe"),
          ("A comment with tags comes out as part of the page",
           "The template marks someone else's text as safe and does not escape it",
           "Remove | safe")),
    Falla("cabeceras", 7, [(I, "@rutas.after_app_request\ndef limitar_navegador",
                            "@rutas.after_request\ndef limitar_navegador")], cabeceras,
          ("Las cabeceras de seguridad salen solo en las páginas de ingreso",
           "La función está anotada en un blueprint, no en toda la aplicación",
           "Usar after_app_request"),
          ("The security headers come out only on the sign-in pages",
           "The function is registered on one blueprint, not on the whole application",
           "Use after_app_request")),
    Falla("quien", 8, [(I, """        return pagina("El nombre o la clave no coinciden.", 401)""",
                        """        if cuenta is None:
            return pagina("No hay ninguna cuenta con ese nombre.", 401)
        return pagina("El nombre o la clave no coinciden.", 401)""")], quien_tiene_cuenta,
          ("El ingreso dice si una cuenta existe",
           "El mensaje cambia según la cuenta exista o no",
           "Contestar lo mismo en los dos casos"),
          ("The sign-in page tells whether an account exists",
           "The message changes depending on whether the account exists",
           "Give the same answer in both cases")),
    Falla("salida", 9, [(I, """    con = abierta()
    con.execute("DELETE FROM sesiones WHERE huella = ?", (huella(request.cookies.get("sesion", "")),))
    con.commit()
""", "")], salida,
          ("Después de salir, una copia de la cookie sigue sirviendo",
           "Se borra la cookie del navegador y la sesión queda en la tabla",
           "Borrar la fila de la sesión en el servidor"),
          ("After signing out, a copy of the cookie still works",
           "The browser's cookie is deleted and the session stays in the table",
           "Delete the session's row on the server")),
    Falla("origen", 10, [(I, 'return sitio == "same-origin"', 'return sitio != "cross-site"')], otro_origen,
          ("Una página de otro puerto o de otro subdominio puede mandar un cambio",
           "La comprobación rechaza un valor en lugar de aceptar solo same-origin",
           "Aceptar solo same-origin"),
          ("A page on another port or subdomain can send a change",
           "The check rejects one value instead of accepting only same-origin",
           "Accept only same-origin")),
    Falla("foto", 11, [(F, """    tipo = reconocer(datos)
    if tipo is None:
        abort(400)
""", """    if reconocer(datos) is None:
        abort(400)
    tipo = archivo.mimetype
""")], tipo_de_foto,
          ("Una foto se entrega con el tipo que declaró quien la subió",
           "El servidor guarda un tipo ajeno, y el navegador puede leer el archivo como página",
           "Guardar el tipo que reconoció el servidor"),
          ("A photo is served with the type declared by whoever uploaded it",
           "The server keeps someone else's type, and the browser may read the file as a page",
           "Keep the type the server recognised")),
    Falla("detalle", 15, [("taller/__init__.py", 'texto="Algo falló y no pudimos terminar."',
                           'texto=f"Algo falló: {error.original_exception}"')], detalle_del_error,
          ("La página de error muestra el detalle interno de la falla",
           "El texto de la excepción llega a quien hizo el pedido",
           "Contestar un texto fijo y dejar el detalle para el equipo"),
          ("The error page shows the internal detail of the failure",
           "The text of the exception reaches whoever made the request",
           "Answer with a fixed text and keep the detail for the team")),
]


# --- Las sondas de la evaluación ---

def agente(t):
    return "Hay 3 " in t.cliente("ana").get("/resumen").text


def rol(t):
    t.pedir("reparaciones.asignar", "tomas", 1, {"persona": "teo"})
    return t.guardado()["reparaciones"][0][2] == 5


def orden(t):
    pagina = t.cliente("ana").get("/ordenadas", query_string={"orden": "id LIMIT 1"}).text
    return "Vidrio partido" in pagina and "No carga" not in pagina


def enlace(t):
    t.pedir("reparaciones.editar", "ana", 1, {"enlace": "javascript:void(0)"})
    return 'href="javascript:' in t.pedir("reparaciones.ver", "ana", 1).text


def codigo_usado(t):
    anonimo = t.anonimo()
    anonimo.post("/recuperar", data={"nombre": "ana"})
    codigo = t.mensajes()[0][1]
    anonimo.post("/restablecer", data={"codigo": codigo, "clave": "la primera clave"})
    return anonimo.post("/restablecer", data={"codigo": codigo, "clave": "la segunda clave"}).status_code == 200


def sesion_eterna(t):
    ana = t.cliente("ana")
    for _ in range(30):  # diez horas, con un pedido cada veinte minutos
        t.reloj += 20 * 60
        ana.get("/resumen")
    return ana.get("/resumen").status_code == 200


def proveedor(t):
    pedidas = []
    t.app.config["CONSULTAR"] = lambda direccion: pedidas.append(direccion) or "ok"
    for direccion in ("https://otra.example/?de=repuestos.example", "https://repuestos.example.otra.example/"):
        t.cliente("tomas").get("/precio", query_string={"direccion": direccion})
    return bool(pedidas)


def registro(t):
    t.anonimo().post("/ingresar", data={"nombre": "ana", "clave": "marca-en-la-clave"})
    return "marca-en-la-clave" in t.registro.read_text(encoding="utf-8")


EVALUACION = [
    Falla("agente", 3, [(L, """    filas = visibles()
    frases = [f"{fila['titulo']} está {fila['estado']}." for fila in filas]
    return texto_plano(" ".join([f"Hay {len(filas)} reparaciones."] + frases))""",
                         """    filas = visibles()
    cuantas = abierta().execute("SELECT count(*) FROM reparaciones").fetchone()[0]
    frases = [f"{fila['titulo']} está {fila['estado']}." for fila in filas]
    return texto_plano(" ".join([f"Hay {cuantas} reparaciones."] + frases))""")], agente,
          ("El agente cuenta también las reparaciones de otras cuentas",
           "El total sale de una consulta que no mira quién lo pide",
           "Contar lo que devuelve visibles()"),
          ("The agent also counts other accounts' repairs",
           "The total comes from a query that does not look at who is asking",
           "Count what visibles() returns")),
    Falla("rol", 4, [(R, '@permitir("coordinacion")\ndef asignar',
                      '@permitir("coordinacion", "tecnico")\ndef asignar')], rol,
          ("Una persona que repara puede reasignar sus reparaciones",
           "La ruta acepta un rol que no tiene esa función",
           "Dejar solo coordinación"),
          ("Someone who repairs can reassign their repairs",
           "The route accepts a role that does not have that function",
           "Leave only coordination")),
    Falla("orden", 5, [(L, """    if orden not in ORDENES:
        abort(400)
""", "")], orden,
          ("El orden de la lista cambia la consulta",
           "Se pega en la consulta un texto que llega en el pedido, y ahí un parámetro no sirve",
           "Aceptar solo los de ORDENES"),
          ("The order of the list changes the query",
           "A text that arrives in the request is pasted into the query, where a parameter is no use",
           "Accept only those in ORDENES")),
    Falla("enlace", 6, [("taller/templates/reparacion.html", "{% if reparacion.enlace is web %}",
                         "{% if reparacion.enlace %}")], enlace,
          ("La página arma un enlace con una dirección javascript:",
           "Se escapa el texto, pero nadie mira qué clase de dirección es",
           "Armar el enlace solo si es http o https"),
          ("The page builds a link with a javascript: address",
           "The text is escaped, but nobody looks at what kind of address it is",
           "Build the link only if it is http or https")),
    Falla("codigo", 8, [(I, """    con.execute("DELETE FROM restablecimientos WHERE cuenta_id = ?", (pedido["cuenta_id"],))
""", "")], codigo_usado,
          ("Un código de recuperación sirve más de una vez",
           "Nada lo da de baja después de usarlo",
           "Borrarlo en el mismo cambio que guarda la clave"),
          ("A recovery code works more than once",
           "Nothing cancels it after it is used",
           "Delete it in the same change that saves the password")),
    Falla("sesion", 9, [(I, """huella = ? AND usada > ? AND creada > ?",
        (huella(valor), ahora - SIN_USO, ahora - TOTAL)""", """huella = ? AND usada > ?",
        (huella(valor), ahora - SIN_USO)""")], sesion_eterna,
          ("Una sesión que se usa seguido no vence nunca",
           "Falta el plazo total: solo se mira el tiempo sin uso",
           "Comprobar también cuándo se creó"),
          ("A session that is used often never expires",
           "The total limit is missing: only the idle time is checked",
           "Check when it was created too")),
    Falla("proveedor", 12, [(L, """    return (partes.scheme == "https" and partes.hostname in PROVEEDORES
            and puerto in (None, 443) and partes.username is None)""",
                             """    return (partes.scheme == "https" and puerto in (None, 443)
            and any(proveedor in direccion for proveedor in PROVEEDORES))""")], proveedor,
          ("El servidor se conecta a direcciones que no son de un proveedor",
           "Se busca el nombre en cualquier parte de la dirección, en lugar de comparar el host",
           "Comparar el host entero con la lista"),
          ("The server connects to addresses that are not a supplier's",
           "The name is looked for anywhere in the address, instead of comparing the host",
           "Compare the whole host with the list")),
    Falla("registro", 15, [(I, """        "codigo": respuesta.status_code,
""", """        "codigo": respuesta.status_code,
        "datos": request.form.to_dict(),
""")], registro,
          ("El registro guarda las claves que se escriben al entrar",
           "Se anota todo el formulario, sin separar lo secreto",
           "Anotar solo los campos que hacen falta"),
          ("The log keeps the passwords typed when signing in",
           "The whole form is written down, without setting apart what is secret",
           "Write down only the fields that are needed")),
]

GRUPOS = {"practica": PRACTICA, "evaluacion": EVALUACION}


# --- El uso común: una aplicación que rechaza todo no está arreglada ---

def uso_comun(nuevo):
    """Los nombres de lo que dejó de andar. «nuevo» arma un taller por cada control."""
    def clave(t):
        t.poner_clave("ana", "una clave bien larga")
        cliente = t.anonimo()
        entro = cliente.post("/ingresar", data={"nombre": "ana", "clave": "una clave bien larga"})
        return entro.status_code == 303 and "Vidrio partido" in cliente.get("/").text

    def recuperar(t):
        anonimo = t.anonimo()
        anonimo.post("/recuperar", data={"nombre": "ana"})
        cambio = anonimo.post("/restablecer", data={"codigo": t.mensajes()[0][1], "clave": "la primera clave"})
        entro = anonimo.post("/ingresar", data={"nombre": "ana", "clave": "la primera clave"})
        return cambio.status_code == 200 and entro.status_code == 303

    def cargar(t):
        t.cliente("ana").post("/reparaciones", data=NUEVA)
        filas = t.guardado()["reparaciones"]
        return len(filas) == 4 and filas[3][7] == 8000

    def editar(t):
        r = t.pedir("reparaciones.editar", "ana", 1, {"titulo": "Vidrio nuevo", "enlace": "https://modelo.example/a"})
        pagina = t.pedir("reparaciones.ver", "ana", 1).text
        return r.status_code == 303 and "Vidrio nuevo" in pagina and 'href="https://modelo.example/a"' in pagina

    def listas(t):
        ana = t.cliente("ana")
        orden = ana.get("/ordenadas", query_string={"orden": "costo"}).text
        return ("Vidrio partido" in ana.get("/buscar", query_string={"apellido": "Rivas"}).text
                and 0 < orden.find("No carga") < orden.find("Vidrio partido")
                and "No carga está recibida" in ana.get("/resumen").text
                and "Hay 3 reparaciones" in t.cliente("carla").get("/resumen").text)

    def comentar(t):
        t.pedir("reparaciones.comentar", "tomas", 1, {"texto": "Llegó el repuesto"})
        return "Llegó el repuesto" in t.pedir("reparaciones.ver", "ana", 1).text

    def repartir(t):
        t.pedir("reparaciones.asignar", "carla", 1, {"persona": "teo"})
        return t.pedir("reparaciones.cambiar_estado", "teo", 1, {"estado": "terminada"}).status_code == 303

    def foto(t):
        t.pedir("fotos.subir", "ana", 1, {"foto": b"\x89PNG\r\n\x1a\nmarca"})
        r = t.pedir("fotos.mostrar", "ana", 1)
        return r.status_code == 200 and r.mimetype == "image/png"

    def precio(t):
        r = t.cliente("tomas").get("/precio", query_string={"direccion": "https://repuestos.example/a"})
        return "12000" in r.text

    def sesion(t):
        ana = t.cliente("ana")
        t.reloj += 20 * 60
        return ana.get("/resumen").status_code == 200

    controles = {"entrar": clave, "recuperar la clave": recuperar, "cargar una reparación": cargar,
                 "editar": editar, "las listas y el resumen": listas, "comentar": comentar,
                 "asignar y cambiar el estado": repartir, "la foto": foto, "el precio": precio,
                 "seguir con la sesión abierta": sesion}
    return [nombre for nombre, control in controles.items() if not intentar(control, nuevo, False)]


def intentar(funcion, nuevo, si_falla):
    """Corre una sonda con un taller nuevo. Si se corta, devuelve si_falla."""
    taller = nuevo()
    try:
        return bool(funcion(taller))
    except Exception:  # la aplicación puede tener cualquier cambio
        return si_falla
    finally:
        taller.cerrar()
