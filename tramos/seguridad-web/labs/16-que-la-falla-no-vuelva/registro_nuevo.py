"""Arma el registro inventado de la evaluación y las afirmaciones para decidir. Tiene las respuestas."""
import json
from datetime import datetime, timedelta, timezone

REGLAS = {
    "es": """Caso ficticio. `registro.jsonl` es una hora del registro de un taller como el de la clase, con un
renglón por pedido. Está completo: cada pedido que llegó a la aplicación dejó un solo renglón, y nadie
editó el archivo. La hora es UTC. El taller contesta así:

- 200, mandó la página; 303, hizo lo que se le pidió y manda a otra página;
- 401, no aceptó el ingreso; 404, esa reparación no existe o esa cuenta no la puede ver.

Para cada afirmación decidí si el registro la **demuestra** o **no la demuestra**. Si la demuestra, citá
la hora y los campos. Si no, decí qué falta.
""",
    "en": """Fictional case. `registro.jsonl` is one hour of the log of a workshop like the one in the class, with
one line per request. It is complete: every request that reached the application left exactly one line,
and nobody edited the file. The time is UTC. `cuenta` is account, `direccion` is address, `metodo` is
method, `ruta` is route and `codigo` is status code. The workshop answers like this:

- 200, it sent the page; 303, it did what was asked and sends you to another page;
- 401, it did not accept the sign-in; 404, that repair does not exist or that account cannot see it.

For each statement, decide whether the log **proves** it or **does not prove** it. If it does, cite the
time and the fields. If not, say what is missing.
""",
}


def armar(azar):
    """Los renglones y las afirmaciones: (lo demuestra, {idioma: (afirmación, por qué)})."""
    una, otra = azar.sample(["ana", "bruno", "delia", "ema"], 2)
    una_n, otra_n, falta_n = azar.sample(range(20, 90), 3)
    equis = f"203.0.113.{azar.randrange(10, 250)}"
    casa = {nombre: f"192.0.2.{numero}" for nombre, numero in
            zip((una, otra, "tomas", "carla"), azar.sample(range(10, 250), 4))}
    veces = azar.randrange(3, 6)

    def pedido(cuenta, metodo, ruta, codigo, direccion=None, marca=None):
        return {"cuenta": cuenta, "direccion": direccion or casa[cuenta], "metodo": metodo, "ruta": ruta,
                "codigo": codigo, "marca": marca}

    ingreso = [pedido(None, "POST", "/ingresar", 401, equis) for _ in range(veces)]
    ingreso += [pedido(None, "POST", "/ingresar", 303, equis, "entro"), pedido("carla", "GET", "/", 200, equis)]
    bloques = [
        [pedido(una, "GET", "/", 200), pedido(una, "GET", f"/reparaciones/{una_n}", 200, marca="vio")],
        [pedido(otra, "GET", f"/reparaciones/{una_n}", 404, marca="ajena")],
        [pedido(otra, "GET", f"/reparaciones/{falta_n}", 404)],
        [pedido(otra, "GET", f"/reparaciones/{otra_n}", 200),
         pedido(otra, "POST", f"/reparaciones/{otra_n}/comentarios", 303, marca="comento"),
         pedido(otra, "GET", f"/reparaciones/{otra_n}", 200)],
        ingreso,
        [pedido("tomas", "GET", "/resumen", 200)],
        [pedido("tomas", "POST", f"/reparaciones/{una_n}/estado", 303), pedido("tomas", "GET", f"/reparaciones/{una_n}", 200)],
        [pedido(una, "GET", "/resumen", 200)],
    ]
    azar.shuffle(bloques)
    hora = datetime(2027, 4, 6, azar.randrange(9, 18), 0, azar.randrange(5, 50), tzinfo=timezone.utc)
    renglones, horas = [], {}
    for bloque in bloques:
        for dato in bloque:
            hora += timedelta(seconds=azar.randrange(20, 140))
            marca = dato.pop("marca")
            if marca:
                horas[marca] = hora.strftime("%H:%M:%S")
            renglones.append(json.dumps({"hora": hora.isoformat(), **dato}, ensure_ascii=False))

    vio, ajena, entro, comento = (horas[m] for m in ("vio", "ajena", "entro", "comento"))
    afirmaciones = [
        (True, {"es": (f"A las {vio}, el taller le mandó la página de la reparación {una_n} a un pedido con la sesión de {una}.",
                       "cuenta, ruta y codigo 200"),
                "en": (f"At {vio}, the workshop sent the page of repair {una_n} to a request with {una}'s session.",
                       "cuenta, ruta and codigo 200")}),
        (False, {"es": (f"{una.capitalize()} leyó la reparación {una_n} a las {vio}.",
                        "cuenta dice qué sesión se usó, no qué persona estaba ahí ni si leyó"),
                 "en": (f"{una.capitalize()} read repair {una_n} at {vio}.",
                        "cuenta says which session was used, not which person was there or whether they read")}),
        (True, {"es": (f"A las {ajena}, un pedido con la sesión de {otra} no recibió la página de la reparación {una_n}.",
                       "cuenta, ruta y codigo 404"),
                "en": (f"At {ajena}, a request with {otra}'s session did not receive the page of repair {una_n}.",
                       "cuenta, ruta and codigo 404")}),
        (False, {"es": (f"La reparación {falta_n} no existe.",
                        "el 404 también es la respuesta para una reparación que esa cuenta no puede ver"),
                 "en": (f"Repair {falta_n} does not exist.",
                        "404 is also the answer for a repair that account cannot see")}),
        (True, {"es": (f"Desde {equis} hubo {veces} ingresos rechazados antes del que se aceptó a las {entro}.",
                       f"direccion, ruta /ingresar y codigo: {veces} veces 401 y después 303"),
                "en": (f"From {equis} there were {veces} rejected sign-ins before the one accepted at {entro}.",
                       f"direccion, ruta /ingresar and codigo: 401 {veces} times and then 303")}),
        (False, {"es": (f"Quien entró a las {entro} no era la persona dueña de esa cuenta: probó claves hasta acertar.",
                        "alguien que se olvidó de su clave deja los mismos renglones; el registro no dice quién escribía"),
                 "en": (f"Whoever signed in at {entro} was not the account's owner: they tried passwords until one worked.",
                        "someone who forgot their own password leaves the same lines; the log does not say who was typing")}),
        (True, {"es": (f"A las {comento} el taller aceptó un comentario en la reparación {otra_n}, con la sesión de {otra}.",
                       "cuenta, metodo POST, ruta y codigo 303"),
                "en": (f"At {comento} the workshop accepted a comment on repair {otra_n}, with {otra}'s session.",
                       "cuenta, metodo POST, ruta and codigo 303")}),
        (False, {"es": (f"El comentario de las {comento} no tenía etiquetas de HTML.",
                        "el registro no guarda el texto; hay que mirar la base"),
                 "en": (f"The comment at {comento} had no HTML tags.",
                        "the log does not keep the text; you have to look at the database")}),
    ]
    return renglones, azar.sample(afirmaciones, 6)
