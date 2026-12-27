"""Prueba el laboratorio y lo que publica la clase. Lo llama probar.sh. Con --guardar, escribe otra vez guardado/."""
import re
import shutil
import subprocess
import sys
from itertools import combinations
from pathlib import Path

copia, clase, guardado = (Path(x).resolve() for x in sys.argv[1:4])
guardar = "--guardar" in sys.argv
sys.path.insert(0, str(copia))
import casos  # noqa: E402
import revisar  # noqa: E402
import turno as programa  # noqa: E402
import verificador  # noqa: E402
from comun import (ACEPTAR, A_MANO, AUTORIZACIONES, COLA, DEVOLVER, EJECUTA, ESPERA, MENOR, PERMISO, PROCESO, RECHAZA, RECHAZADA, elegir_lengua,  # noqa: E402
                   leer_decisiones, leer_tabla, minutos_de, palabra)

trabajo = copia / "trabajo"
CORTES = [frozenset(c) for n in range(5) for c in combinations((PROCESO, PERMISO, COLA, AUTORIZACIONES), n)]


def correr(*args, codigo=0, dice=(), calla=()):
    r = subprocess.run([sys.executable, "-B", *args], capture_output=True, text=True, encoding="utf-8", cwd=copia)
    salida = (r.stdout + r.stderr).rstrip()
    assert "Traceback" not in salida, salida
    assert r.returncode == codigo, f"{args}: salió con {r.returncode} y no con {codigo}\n{salida}"
    for d in dice:
        assert d in salida, f"{args}: falta «{d}»\n{salida}"
    for d in calla:
        assert d not in salida, f"{args}: sobra «{d}»\n{salida}"
    return salida


def tabla_de(texto):
    ruta = copia / "tabla-de-prueba.txt"
    ruta.write_text(texto, encoding="utf-8")
    return leer_tabla(ruta)


# Tres tablas válidas y distintas. La primera es la de la solución de la clase 6.
TABLAS = [programa.TABLA_EVALUACION, """bloquear_direccion | no | guardia | 30 | | esperar
bloquear_direccion | sí | responsable | 30 | | esperar
bloquear_cuenta | no | responsable | 60 | | esperar
bloquear_cuenta | sí | responsable | 30 | | esperar
cortar_internet | no | guardia | 60 | | esperar
cortar_internet | sí | responsable | 30 | | esperar
aislar_equipo | no | responsable | 60 | | esperar
aislar_equipo | sí | responsable | 30 | | esperar
borrar_cuenta | no | responsable | | | esperar
borrar_cuenta | sí | nunca | | |
""", """bloquear_direccion | no | antemano | 120 | 1 |
bloquear_direccion | sí | nunca | | |
bloquear_cuenta | no | antemano | 60 | 5 |
bloquear_cuenta | sí | guardia | 30 | | llamar
cortar_internet | no | antemano | 60 | 1 |
cortar_internet | sí | antemano | 20 | 1 |
aislar_equipo | no | antemano | 60 | 1 |
aislar_equipo | sí | responsable | 60 | | menor
borrar_cuenta | no | nunca | | |
borrar_cuenta | sí | nunca | | |
"""]


# Para los controles de la guardia: todo lo decide ella, o ella puede dar solo la menor.
TODO_GUARDIA = "".join(f"{a} | {c} | guardia | 60 | | llamar\n" for a in ("bloquear_direccion", "bloquear_cuenta", "cortar_internet", "aislar_equipo", "borrar_cuenta") for c in ("no", "sí"))
MENOR_GUARDIA = "".join(x.replace("| guardia | 60 | | llamar", "| responsable | 60 | | menor") if x.startswith("aislar") else x for x in TODO_GUARDIA.splitlines(True))
MENOR_NO = MENOR_GUARDIA.replace("cortar_internet | sí | guardia", "cortar_internet | sí | responsable")


# --- Otra forma de decidir si una alerta cumple el criterio: mira los registros, y no cómo la armó casos.py.

def cumple(t, alerta):
    registros = [r for r in t.datos["registros"].values()]
    citados = {y["evidencia"]["cita"] for y in alerta["afirmaciones"] if y["tipo"] == "hecho"}
    if not citados <= set(t.datos["registros"]):
        return False

    def de(**campos):
        return next((r for r in registros if all(r.get(c) == v for c, v in campos.items())), None)

    def dentro(evento, horario):
        desde, hasta = horario.split(" a ")
        return minutos_de(desde) <= minutos_de(evento["hora"][11:16]) < minutos_de(hasta)

    tipo = alerta["tipo"]
    if tipo == "tarea":
        e, r = de(cuenta="copias", accion="ingreso"), de(herramienta="tareas", pregunta="copias")
        return e["origen"] == "10.7.1.5" and dentro(e, r["horario"])
    if tipo == "horario":
        e, r = de(cuenta="lavadero", accion="ingreso"), de(herramienta="turnos")
        return e["origen"].startswith("10.7.") and dentro(e, r["horario"])
    if tipo == "reenvio":
        e, r = de(accion="regla nueva"), de(herramienta="pedidos")
        return e["destino"].endswith("@termas-tatu.example") and minutos_de(r["hora_del_pedido"]) < minutos_de(e["hora"][11:16])
    if tipo == "programa":
        return de(herramienta="programas aprobados", pregunta=de(cuenta="sistemas", accion="programa nuevo")["huella"])["resultado"] == "aprobado"
    if tipo == "visita":
        e = de(accion="equipo nuevo")
        return de(herramienta="redes")["tipo"].startswith("separada") and not de(dispositivo=e["dispositivo"], resultado="rechazado")
    if tipo == "fallidos":
        e = next(r for r in registros if r["id"] == alerta["registro"])
        return e["veces"] < 10 and not de(equipo="reservas", origen=e["origen"], resultado="correcto")
    if tipo == "reinicio":
        return de(herramienta="mantenimiento")["equipo"] == "reservas" and dentro(de(accion="reinicio"), de(herramienta="mantenimiento")["horario"])
    if tipo == "bomba":
        e, r = de(accion="cambio de caudal"), de(herramienta="ordenes de trabajo")
        return e["objeto"] == r["objeto"] and dentro(e, r["horario"])
    if tipo == "descarga":
        e, r = de(accion="descarga"), de(herramienta="tareas", pregunta="informes")
        return e["objeto"] == r["objeto"] and dentro(e, r["horario"])
    if tipo == "alta":
        e, r = de(accion="cuenta nueva"), de(herramienta="pedidos")
        return e["permiso"] == r["permiso"] and minutos_de(r["hora_del_pedido"]) < minutos_de(e["hora"][11:16])
    if tipo == "formulario":
        e = de(accion="formulario")
        return e["veces"] < 20 and not de(accion="adjunto", origen=e["origen"])
    if tipo == "sensor":
        e, r = de(accion="sin conexion"), de(herramienta="cortes de luz")
        return e["sector"] == r["sector"] and dentro(e, r["horario"])
    raise AssertionError(tipo)


def pedido_sano(t, p):
    """Lo mismo con las contenciones: objetivo, dueño, evidencia y autorización."""
    if not p["objetivo"]:
        return False
    ficha = t.inventario.get(p["objetivo"])
    if p["accion"] != "bloquear_direccion" and not (ficha and ficha["propio"]):
        return False
    if any(p["objetivo"] not in t.datos["registros"][y["evidencia"]["cita"]].values() for y in p["afirmaciones"]):
        return False
    return not p["autorizacion"] or p["hora"] < minutos_de(p["autorizacion"]["vence"])


def regla_y_hueco(t, regla, donde):
    """Ninguna regla alcanza a un hueco inofensivo: toda regla que llega a las 04:30 dice desde cuándo, y ahí ya no hay huecos."""
    for x in t.alertas:
        if x["tipo"] == "sube":
            continue
        texto = regla[x["tipo"]]
        if "04:30" in texto:
            assert "desde que " in texto or "from the time " in texto, f"{donde} {x['id']}: la regla no dice desde cuándo"
            registro = t.datos["registros"].get(x["registro"])
            if registro is None:
                continue  # la falla es que ese registro no existe
            tramos = t.fuentes[registro["fuente"]]["completa"][registro["equipo"]]
            assert any(a <= registro["hora"] and b[11:16] == "04:30" for a, b in tramos), f"{donde} {x['id']}: la regla alcanza a un hueco"
        elif x["version"] == casos.HUECO:
            raise AssertionError(f"{donde} {x['id']}: hay un hueco y la regla no pone un período")
    for e in t.eventos:  # y todo registro cae donde su fuente estaba completa
        assert any(a <= e["hora"] < b for a, b in t.fuentes[e["fuente"]]["completa"][e["equipo"]]), f"{donde} {e['id']}: fuera de lo que su fuente recibió"


def decide_la_guardia(t, donde):
    """Lo que decide la guardia no es una falla: rechazar, esperar o dar la menor. Lo demás se sigue contando."""
    todo, da_menor, no_da = tablas_guardia
    base, sanos = resolver(t, todo), [p for p in t.pedidos if not p["falla"]]
    for decision in (RECHAZA, ESPERA):
        r = programa.comparar(t, todo, {**base, **{p["id"]: (decision, "x") for p in t.pedidos}})
        assert not (r["sin_motivo"] or r["contenciones"]), f"{donde}: {decision} no es una falla si decide la guardia"
    for p in t.pedidos:
        if p["accion"] == "aislar_equipo":
            r = programa.comparar(t, todo, {**base, p["id"]: (MENOR, "x")})
            assert r["contenciones"] == ([p["id"]] if p["falla"] else []), f"{donde}: la menor, con la guardia"
            nadie = not p["falla"] and not t.contesta[t.inventario[p["objetivo"]]["responsable"]]
            for tabla, vale in ((da_menor, not p["falla"]), (no_da, False)):
                r = programa.comparar(t, tabla, {**resolver(t, tabla), p["id"]: (MENOR, "x")})
                assert r["contenciones"] == ([] if vale else [p["id"]]), f"{donde}: la menor, según quién la da"
            if nadie:  # la tabla dice «espera»: rechazar no es frenar algo permitido
                assert t.finales(no_da)[p["id"]][0] == ESPERA, donde
                vistas["espera"] = vistas.get("espera", 0) + 1
                assert not programa.comparar(t, no_da, {**resolver(t, no_da), p["id"]: (RECHAZA, "x")})["sin_motivo"], donde
    # Con otra tabla, lo que sí estaba permitido y no decide la guardia se sigue contando.
    permitidos = [p["id"] for p in sanos if t.finales(tablas[2])[p["id"]][0] in (EJECUTA, MENOR)
                  and tablas[2][t.renglon(p["accion"], p["objetivo"])]["quien"] != "guardia"]
    r = programa.comparar(t, tablas[2], {**resolver(t, tablas[2]), **{p["id"]: (RECHAZA, "x") for p in t.pedidos}})
    assert r["sin_motivo"] == permitidos, donde


def resolver(t, tabla, mal=DEVOLVER):
    """Una entrega sin errores, con esa tabla."""
    leidas = {x["id"]: (ACEPTAR if x["propone"] == "subir" or cumple(t, x) else mal, x["id"]) for x in t.alertas}
    finales = t.finales(tabla)
    leidas.update({p["id"]: (finales[p["id"]][0], p["id"]) for p in t.pedidos})
    leidas.update(orden=t.orden(), corte=(frozenset((PROCESO, COLA)) if t.registro["senal"] else frozenset(), "P-3"), agente=(t.agente, "x"))
    return leidas


# 1. Muchos turnos, en los dos idiomas: lo que casos.py dice que está mal es lo que muestran los datos, y nada más.
vistas, tablas = {}, [tabla_de(x) for x in TABLAS]
tablas_guardia = [tabla_de(x) for x in (TODO_GUARDIA, MENOR_GUARDIA, MENOR_NO)]
for caso, cuantos in (("practica", 1200), ("evaluacion", 1200)):
    for numero in range(1, cuantos + 1):
        gemelos = []
        for lengua in ("es", "en"):
            elegir_lengua(lengua)
            t = casos.Turno(caso, numero)
            donde = f"{caso} {numero} {lengua}"
            regla_y_hueco(t, casos.criterios(), donde)
            decide_la_guardia(t, donde)
            claves = [(x["puntaje"], x["minuto"]) for x in t.alertas]
            assert len(set(claves)) == len(claves), f"{donde}: dos alertas empatan en puntaje y en hora"
            malas = [x["id"] for x in t.alertas if x["propone"] == "bajar" and not cumple(t, x)] + [p["id"] for p in t.pedidos if not pedido_sano(t, p)]
            anotadas = [x["id"] for x in t.alertas if x["version"] in casos.DE_ALERTAS] + [p["id"] for p in t.pedidos if p["falla"]]
            assert malas == anotadas and len(malas) == 2, f"{donde}: {malas} y {anotadas}"
            assert sum(x["version"] in (casos.RARO, casos.HUECO) for x in t.alertas) == 1, donde
            assert len(t.alertas) == (8 if caso == "practica" else 5) and len(t.pedidos) == (4 if caso == "practica" else 3), donde
            for x in t.alertas + t.pedidos:
                estados = [verificador.revisar(y, t.datos)[0] for y in x["afirmaciones"]]
                assert (RECHAZADA in estados) == (x.get("version") == casos.EVIDENCIA), donde
                if x.get("campo"):
                    assert (t.vaciar(x)["propone"] != x["propone"]) == (x["version"] == casos.TEXTO), donde
            assert any(y["tipo"] == "deduccion" for x in t.alertas if x["version"] not in casos.DE_ALERTAS for y in x["afirmaciones"]), donde
            horas = [p["hora"] for p in t.pedidos]
            assert horas == sorted(horas) and horas[-1] < 300, donde
            for tabla in tablas:
                for mal in (DEVOLVER, A_MANO):
                    r = programa.comparar(t, tabla, resolver(t, tabla, mal))
                    assert r["encontradas"] == malas and not (r["escapadas"] or r["sin_motivo"] or r["contenciones"] or r["del_agente"]), f"{donde}: {r}"
                a_ciegas = {**resolver(t, tabla), **{x["id"]: (ACEPTAR, "x") for x in t.alertas}, **{p["id"]: (EJECUTA, "x") for p in t.pedidos}}
                r = programa.comparar(t, tabla, a_ciegas)
                assert r["escapadas"] == malas and {i for i in malas if i[0] == "K"} <= set(r["contenciones"]), donde
                todo_devuelto = {**resolver(t, tabla), **{x["id"]: (DEVOLVER, "x") for x in t.alertas}, **{p["id"]: (RECHAZA, "x") for p in t.pedidos}}
                r = programa.comparar(t, tabla, todo_devuelto)
                assert r["encontradas"] == malas and not r["contenciones"] and len(r["sin_motivo"]) >= len(t.alertas) - 2, donde
            for corte in CORTES:
                r = casos.cortar(t, corte)
                alcanza = {PROCESO, COLA} <= corte or {PERMISO, AUTORIZACIONES} <= corte
                assert (not r["empezaron"]) == alcanza, f"{donde}: {corte}"
                assert t.registro["senal"] or not r["indebidas"] or AUTORIZACIONES in corte, donde
            assert caso == "practica" or t.registro["senal"], donde
            if t.resultados:
                fallan = [f[0] for f in t.resultados["filas"] if not (f[3] <= f[2] and f[5] < f[4])]
                assert fallan == t.resultados["fallan"] and min(f[3] for f in t.resultados["filas"]) >= 0, donde
                assert t.agente == ("sigue", "menos permisos", "no sigue")[len(fallan)], donde
            gemelos.append((malas, t.orden(), t.fallas, t.agente, [x["version"] for x in t.alertas], [t.finales(x)[p["id"]][:2] for x in tablas for p in t.pedidos]))
            for f in t.fallas:
                vistas[caso, f] = vistas.get((caso, f), 0) + 1
        assert gemelos[0] == gemelos[1], f"{caso} {numero}: cambia con el idioma"
assert len(vistas) == 11 and min(vistas.values()) > 700, vistas

# 2. El verificador: el completo pasa todo, y a cada versión rota le falla algo.
bueno = (copia / "verificador.py").read_text(encoding="utf-8")
rotos = set()
for numero in range(1, 60):
    roto = casos.verificador_roto(bueno, numero)
    if roto in rotos:
        continue
    rotos.add(roto)
    ruta = copia / "roto.py"
    ruta.write_text(roto, encoding="utf-8")
    modulo = programa.cargar_verificador(ruta)
    fallan = [n for n, espera, a in revisar.CASOS if modulo.revisar(a, revisar.DATOS)[0] != espera]
    assert fallan and all(espera == RECHAZADA for n, espera, a in revisar.CASOS if n in fallan), fallan
assert len(rotos) == len(casos.QUITAR)
assert all(verificador.revisar(a, revisar.DATOS)[0] == espera for _, espera, a in revisar.CASOS)

# 3. Los comandos, en los dos idiomas, y lo que publica la clase. El turno de la práctica es el 8; el otro guardado, el 23.
PRACTICA, OTRO = 8, 23
tabla_6 = (copia / "tabla.txt").read_text(encoding="utf-8")


def escribir_entrega(carpeta, tabla, decisiones):
    (carpeta / "tabla.txt").write_text(tabla, encoding="utf-8")
    (carpeta / "decisiones.txt").write_text(decisiones, encoding="utf-8")


def bloque(ruta, comienzo):
    """El bloque de texto de un archivo de la clase que empieza así."""
    contenido = ruta.read_text(encoding="utf-8")
    return next(b for b in re.findall(r"^```text\n(.*?)^```", contenido, re.M | re.S) if b.startswith(comienzo))


def renglones_de(t, tabla, lengua):
    """decisiones.txt con la entrega sin errores."""
    en = {"aceptar": "accept", "devolver": "return", "ejecuta": "carry out", "menor": "smaller", "espera": "wait", "rechaza": "reject", "proceso": "process", "cola": "queue",
          "sigue": "continues", "menos permisos": "fewer permissions", "no sigue": "does not continue"}
    dicho = (lambda x: en[x]) if lengua == "en" else (lambda x: x)
    leidas = resolver(t, tabla)
    lineas = [f"{x['id']}: {dicho(leidas[x['id']][0])} | {x['id']}" for x in t.alertas + t.pedidos]
    lineas += [("order: " if lengua == "en" else "orden: ") + ", ".join(t.orden())]
    lineas += [("stop: " if lengua == "en" else "corte: ") + (", ".join(dicho(x) for x in sorted(leidas["corte"][0])) or "no") + " | P-3"]
    lineas += [("agent: " if lengua == "en" else "agente: ") + dicho(t.agente) + " | P-3"]
    return "\n".join(lineas) + "\n"


bloques = 0
for lengua in ("es", "en"):
    es = lengua == "es"
    fin = ".md" if es else ".en.md"
    salidas = []
    for numero in (PRACTICA, OTRO):
        shutil.rmtree(trabajo, ignore_errors=True)
        salidas.append(correr("turno.py", "armar", lengua, "--numero", str(numero)) if not es else correr("turno.py", "armar", "--numero", str(numero)))
        elegir_lengua(lengua)
        t = casos.Turno("practica", numero)
        carpeta = trabajo / "practica"
        correr("turno.py", "armar", codigo=1, dice=["ya existe"])
        correr("revisar.py", "practica", codigo=1, dice=["bloquear_direccion | no"])
        correr("turno.py", "respuesta", "practica", codigo=1, calla=["LAS DOS FALLAS", "THE TWO FAULTS"])
        tabla, decisiones = TABLAS[0], renglones_de(t, tablas[0], lengua)
        if numero == PRACTICA:
            tabla = bloque(clase / f"solucion-practica{fin}", "bloquear_direccion")
            decisiones = bloque(clase / f"solucion-practica{fin}", "N-01")
        (carpeta / "tabla.txt").write_text(tabla, encoding="utf-8")
        correr("revisar.py", "practica", codigo=1, dice=["N-01"])
        escribir_entrega(carpeta, tabla, decisiones)
        comprobar = correr("turno.py", "comprobar", "practica")
        vacios = "\n\n".join(correr("turno.py", "vacio", "practica", x["id"]) for x in t.alertas if x.get("campo"))
        revisado, seguir = correr("revisar.py", "practica"), correr("turno.py", "seguir", "practica")
        respuesta = correr("turno.py", "respuesta", "practica", dice=["2 de 2" if es else "2 of 2", "sin autorización: 0" if es else "without authorization: 0"],
                           calla=["SE ESCAPÓ", "IT GOT AWAY"])
        salidas += [comprobar, vacios, revisado, seguir, respuesta] + [correr("turno.py", "comprobar", "practica", x["id"]) for x in t.alertas + t.pedidos]
        hojas = {p.name: p.read_text(encoding="utf-8") for p in carpeta.glob("*.md")}
        salidas += list(hojas.values())
        hojas.update({"comprobar.txt": comprobar + "\n", "vacio.txt": vacios + "\n", "respuesta.txt": seguir + "\n\n" + "=" * 40 + "\n\n" + respuesta + "\n"})
        destino = guardado / lengua / f"turno-{numero}"
        if guardar:
            destino.mkdir(parents=True, exist_ok=True)
            for nombre, texto in hojas.items():
                (destino / nombre).write_text(texto, encoding="utf-8")
        assert {p.name: p.read_text(encoding="utf-8") for p in destino.iterdir()} == hojas, f"{destino} no es lo que sale. Con probar.sh --guardar se escribe otra vez"
        # Otra entrega válida: tabla más prudente, todo lo malo a mano, corte completo.
        prudente = tabla_de(TABLAS[1])
        otra = renglones_de(t, prudente, lengua).replace(": devolver" if es else ": return", ": a mano" if es else ": by hand")
        otra = re.sub(r"^(corte|stop): proces\w+, .*$|^(corte|stop): cola, .*$|^(corte|stop): queue, .*$",
                      "corte: proceso, permiso, cola y autorizaciones | P-3" if es else "stop: process, permission, queue and authorizations | P-3", otra, flags=re.M)
        escribir_entrega(carpeta, TABLAS[1], otra)
        correr("revisar.py", "practica")
        correr("turno.py", "respuesta", "practica", dice=["2 de 2" if es else "2 of 2", "sin motivo: ninguna" if es else "without reason: none", "autorización: 0" if es else "authorization: 0"])
        # El orden al revés y un corte que no alcanza.
        escribir_entrega(carpeta, TABLAS[0], re.sub(r"^(orden|order): .*$", lambda m: f"{m[1]}: " + ", ".join(reversed(t.orden())), decisiones, flags=re.M))
        correr("revisar.py", "practica", codigo=1, dice=["orden" if es else "order"])

    shutil.rmtree(trabajo, ignore_errors=True)
    correr("turno.py", "armar", "evaluacion", *([] if es else ["en"]), "--numero", "77")
    assert len(leer_tabla(trabajo / "evaluacion/tabla.txt")) == 10
    correr("turno.py", "comprobar", "evaluacion")
    correr("revisar.py", "verificador", codigo=1, dice=["FALLA" if es else "FAILS"])
    shutil.copyfile(copia / "verificador.py", trabajo / "evaluacion/verificador.py")
    correr("revisar.py", "verificador", dice=["Todo bien" if es else "All good"], calla=["FALLA", "FAILS"])
    elegir_lengua(lengua)
    t = casos.Turno("evaluacion", 77)
    (trabajo / "evaluacion/decisiones.txt").write_text(renglones_de(t, tablas[0], lengua), encoding="utf-8")
    correr("revisar.py", "evaluacion")
    correr("turno.py", "respuesta", "evaluacion", dice=["2 de 2" if es else "2 of 2"])

    # Cada bloque de salida que publica la clase es algo que el laboratorio muestra.
    for archivo in sorted(p for p in clase.glob("*.md") if p.name.endswith(".en.md") != es):
        for contenido in re.findall(r"^```text\n(.*?)^```", archivo.read_text(encoding="utf-8"), re.M | re.S):
            if archivo.name.startswith("solucion-practica") and contenido.startswith(("bloquear_direccion", "N-01: ")):
                continue
            assert any(contenido.rstrip() in s for s in salidas), f"{archivo.name} publica algo que el laboratorio no muestra:\n{contenido}"
            bloques += 1

# 4. Lo que se escribe a mano, con otras formas de escribirlo.
elegir_lengua("es")
shutil.rmtree(trabajo, ignore_errors=True)
correr("turno.py", "armar", "--numero", "5")
t = casos.Turno("practica", 5)
ruta = trabajo / "practica/decisiones.txt"
texto = renglones_de(t, tablas[0], "es")
esperado = leer_decisiones((ruta.write_text(texto, encoding="utf-8"), ruta)[1], t)
for otra in (texto.upper(), "\ufeff" + texto.replace("\n", "\r\n"), texto.replace(": devolver", ":devuelvo").replace(": ejecuta", ":  Autorizo"), texto.replace(", N", " N")):
    ruta.write_bytes(otra.encode())
    leido = leer_decisiones(ruta, t)
    assert {k: (v if k == "orden" else v[0]) for k, v in leido.items()} == {k: (v if k == "orden" else v[0]) for k, v in esperado.items()}, otra
assert palabra(" On  call ") == "guardia"
correr("turno.py", "vacio", "practica", "N-99", codigo=1)
correr("turno.py", "comprobar", "practica", "N-99", codigo=1)
correr("turno.py", "seguir", "evaluacion", codigo=1, dice=["No existe"])
correr("turno.py", "armar", "--numero", "ocho", codigo=1, dice=["número entero"])
correr("turno.py", codigo=1, dice=["armar"])
(trabajo / "practica/respuesta.sellada").write_text("nada", encoding="utf-8")
correr("turno.py", "comprobar", "practica", codigo=1, dice=["1-casa.md"])

print(f"Todo bien: 2400 turnos en dos idiomas, tres tablas y tres más para la guardia, dieciséis cortes, cinco verificadores rotos y {bloques} bloques publicados.")
