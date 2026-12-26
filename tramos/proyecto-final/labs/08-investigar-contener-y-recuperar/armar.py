"""Arma el incidente en una copia aparte de La Percha Andariega.

Uso: python3 armar.py --numero 27 --destino caso
El mismo número arma el mismo incidente. En la carpeta quedan percha/, que es la copia con la base,
la carpeta compartida, las copias del día y los registros; el resumen que escribió un asistente, en
español y en inglés; y respuesta.cerrada, con lo que el programa puso: la abre respuesta.py. Si la
carpeta ya existe, no la toca; --forzar la borra y la arma de nuevo.
"""
import argparse
import base64
import csv
import importlib.util
import io
import json
import random
import shutil
import sqlite3
import sys
import zlib
from datetime import date, datetime, timedelta
from pathlib import Path

import huellas
import resumen

LAB = Path(__file__).resolve().parent
_ficha = importlib.util.spec_from_file_location(
    "preparar", LAB.parent / "01-conocer-la-organizacion" / "preparar.py")
preparar = importlib.util.module_from_spec(_ficha)
_ficha.loader.exec_module(preparar)

INICIO = datetime(2026, 11, 23)     # un lunes
HORAS = 84                          # hasta el jueves 26 a las 12
DIA = datetime(2026, 11, 25)        # el día del incidente
WEB = "192.0.2.10:8040"             # direcciones reservadas para ejemplos
ORIGENES = {"olga": "192.0.2.21", "nadia": "192.0.2.22", "teo": "192.0.2.23",
            "simon": "192.0.2.24", "pilar": "192.0.2.25", "lola": "198.51.100.11",
            "ramiro": "198.51.100.12", "ines": "198.51.100.13", "tomas": "198.51.100.14",
            "vera": "198.51.100.15", "hugo": "198.51.100.16"}
GRUPOS = ("lola", "ramiro", "ines", "tomas", "vera", "hugo")
ARCHIVOS = {"ingresos": "ingresos.txt", "web": "web.jsonl", "agente": "agente.jsonl",
            "base": "base.csv", "red": "red.csv"}
CERRADA = "respuesta.cerrada"


def fila_csv(*valores):
    salida = io.StringIO()
    csv.writer(salida, lineterminator="").writerow(valores)
    return salida.getvalue()


def texto(momento):
    return momento.strftime("%Y-%m-%dT%H:%M:%SZ")


class Sede:
    """Cambia la base y escribe en los registros como lo hacen la web y el agente de la etapa 1."""

    def __init__(self, percha, azar):
        self.percha, self.azar = percha, azar
        self.renglones, self.trazas, self.avisos = {f: [] for f in ARCHIVOS}, set(), []
        self.base = sqlite3.connect(percha / "base.db")
        self.base.execute("PRAGMA journal_mode = DELETE")
        self.cuantos_pedidos = 0

    def dato(self, sql, *datos):
        fila = self.base.execute(sql, datos).fetchone()
        return fila[0] if fila else None

    # --- Un renglón en cada fuente ---

    def traza(self):
        while (nueva := f"{self.azar.getrandbits(32):08x}") in self.trazas:
            pass
        self.trazas.add(nueva)
        return nueva

    def sumar(self, fuente, momento, renglon):
        self.renglones[fuente].append((momento, len(self.renglones[fuente]), renglon))

    def ingreso(self, momento, accion, usuario, resultado, origen, traza):
        self.sumar("ingresos", momento, f"{texto(momento)} {accion} usuario={usuario} "
                                        f"resultado={resultado} origen={origen} traza={traza}")

    def web(self, momento, usuario, metodo, ruta, codigo, origen, traza):
        self.sumar("web", momento, json.dumps({
            "momento": texto(momento), "usuario": usuario, "metodo": metodo, "ruta": ruta,
            "codigo": codigo, "origen": origen, "traza": traza}, ensure_ascii=False))

    def agente(self, momento, herramienta, datos, traza):
        self.sumar("agente", momento, json.dumps({
            "momento": texto(momento), "actor": "agente", "en_nombre_de": "-",
            "herramienta": herramienta, "datos": datos, "resultado": "bien", "traza": traza},
            ensure_ascii=False))

    def cambio(self, momento, actor, accion, objeto, traza):
        """Un cambio queda en la tabla cambios y en base.csv."""
        fila = (texto(momento), actor, "-" if actor == "agente" else actor, accion, objeto, "bien",
                traza)
        self.base.execute("INSERT INTO cambios (momento, actor, en_nombre_de, accion, objeto, "
                          "resultado, traza) VALUES (?, ?, ?, ?, ?, ?, ?)", fila)
        self.sumar("base", momento, fila_csv(*fila))

    def senales(self):
        for hora in range(HORAS):
            momento = INICIO + timedelta(hours=hora, seconds=7)
            self.ingreso(momento, "senal", "-", "bien", "-", "-")
            self.web(momento, "-", "SENAL", "-", 0, "-", "-")
            self.agente(momento, "senal", {}, "-")
            self.sumar("base", momento, fila_csv(texto(momento), "-", "-", "senal", "-", "bien",
                                                 "-"))
            self.sumar("red", momento, fila_csv(texto(momento), "-", "-", "senal", "-"))

    # --- Lo que hace una persona en la web ---

    def pedir(self, momento, usuario, metodo, ruta, codigo, origen=None):
        """Un pedido a la web: un renglón en red y uno en web, con la misma traza."""
        traza, origen = self.traza(), origen or ORIGENES[usuario]
        self.sumar("red", momento, fila_csv(texto(momento), origen, WEB, "aceptada", traza))
        self.web(momento, usuario, metodo, ruta, codigo, origen, traza)
        return traza

    def entrar(self, momento, usuario, fallos=0, origen=None, pausa=(9, 40)):
        """Devuelve el momento en que esa persona sigue y las trazas de sus intentos."""
        trazas = []
        for vez in range(fallos + 1):
            bien = vez == fallos
            traza = self.pedir(momento, usuario if bien else "-", "POST", "/ingresar",
                               303 if bien else 401, origen or ORIGENES[usuario])
            self.ingreso(momento, "ingreso", usuario, "bien" if bien else "mal",
                         origen or ORIGENES[usuario], traza)
            trazas.append(traza)
            momento += timedelta(seconds=self.azar.randint(*pausa))
        return momento, trazas

    def seguir(self, momento, desde=8, hasta=55):
        return momento + timedelta(seconds=self.azar.randint(desde, hasta))

    def visita(self, momento, usuario):
        """Una visita que solo mira."""
        azar = self.azar
        momento, _ = self.entrar(momento, usuario, azar.choice((0, 0, 0, 0, 0, 1, 2)))
        if usuario in GRUPOS:
            propios = [f[0] for f in self.base.execute(
                "SELECT prestamos.id FROM prestamos JOIN pedidos ON pedidos.id = pedido_id "
                "JOIN personas USING (grupo_id) WHERE usuario = ?", (usuario,))]
            rutas = ["/prendas", *azar.sample([f"/prendas/{azar.randint(1, 24)}", "/pedidos",
                                               f"/prestamos/{azar.choice(propios)}"],
                                              azar.randint(1, 3))]
        else:
            rutas = {"simon": ["/archivos"], "nadia": ["/pedidos"], "teo": ["/prestamos"]}.get(
                usuario, ["/informe", "/prestamos"])
        for ruta in rutas:
            self.pedir(momento, usuario, "GET", ruta, 200)
            momento = self.seguir(momento)
        if azar.random() < 0.4:
            traza = self.pedir(momento, usuario, "POST", "/salir", 303)
            self.ingreso(momento, "salida", usuario, "bien", ORIGENES[usuario], traza)

    def pide(self, momento, usuario):
        """Un grupo pide una prenda. Las fechas no se pisan nunca. Devuelve el número."""
        momento, _ = self.entrar(momento, usuario)
        prenda = self.dato("SELECT id FROM prendas WHERE estado = 'disponible' ORDER BY (SELECT "
                           "COUNT(*) FROM pedidos WHERE prenda_id = prendas.id), id")
        desde = date(2026, 12, 21) + timedelta(days=5 * self.cuantos_pedidos)
        self.cuantos_pedidos += 1
        self.pedir(momento, usuario, "GET", f"/prendas/{prenda}", 200)
        momento = self.seguir(momento)
        traza = self.pedir(momento, usuario, "POST", "/pedidos", 303)
        numero = self.base.execute(
            "INSERT INTO pedidos (grupo_id, prenda_id, desde, hasta, nota, estado) VALUES "
            "((SELECT grupo_id FROM personas WHERE usuario = ?), ?, ?, ?, '', 'pendiente')",
            (usuario, prenda, desde.isoformat(), (desde + timedelta(days=4)).isoformat())).lastrowid
        self.cambio(momento, usuario, "pedir", f"pedidos/{numero}", traza)
        return numero

    def acepta(self, momento, cuales):
        """Nadia acepta pedidos. Devuelve el número de cada préstamo nuevo."""
        momento, _ = self.entrar(momento, "nadia")
        self.pedir(momento, "nadia", "GET", "/pedidos", 200)
        nuevos = []
        for pedido in cuales:
            momento = self.seguir(momento)
            traza = self.pedir(momento, "nadia", "POST", f"/pedidos/{pedido}/aceptar", 303)
            self.base.execute("UPDATE pedidos SET estado = 'aceptado' WHERE id = ?", (pedido,))
            nuevos.append(self.base.execute("INSERT INTO prestamos (pedido_id, estado) "
                                            "VALUES (?, 'reservado')", (pedido,)).lastrowid)
            self.cambio(momento, "nadia", "aceptar", f"prestamos/{nuevos[-1]}", traza)
        return nuevos

    def cancela(self, momento, cuenta, prestamo, origen=None):
        """Una cancelación por la web. Devuelve su traza."""
        pedido = self.dato("SELECT pedido_id FROM prestamos WHERE id = ?", prestamo)
        traza = self.pedir(momento, cuenta, "POST", f"/pedidos/{pedido}/cancelar", 303, origen)
        self.base.execute("UPDATE pedidos SET estado = 'cancelado' WHERE id = ?", (pedido,))
        self.base.execute("UPDATE prestamos SET estado = 'cancelado' WHERE id = ?", (prestamo,))
        self.cambio(momento, cuenta, "cancelar", f"pedidos/{pedido}", traza)
        return traza

    def mueve(self, momento, prestamo, accion, estado, codigo=303):
        """Teo anota una entrega o una devolución. Con 409, la web no lo dejó."""
        momento, _ = self.entrar(momento, "teo")
        self.pedir(momento, "teo", "GET", "/prestamos", 200)
        momento = self.seguir(momento)
        traza = self.pedir(momento, "teo", "POST", f"/prestamos/{prestamo}/{accion}", codigo)
        if codigo == 303:
            self.base.execute("UPDATE prestamos SET estado = ? WHERE id = ?", (estado, prestamo))
            self.cambio(momento, "teo", accion, f"prestamos/{prestamo}", traza)

    def copiar(self, dia):
        """La copia del día, completa: acá ninguna conexión la tiene abierta."""
        self.base.commit()
        shutil.copyfile(self.percha / "base.db",
                        self.percha / "copias" / f"base-{texto(dia)[:10]}.db")

    # --- Los mensajes y el agente ---

    def mensaje(self, momento, usuario, asunto, cuerpo):
        grupo, correo = self.base.execute(
            "SELECT grupo_id, correo FROM personas JOIN grupos ON grupos.id = grupo_id "
            "WHERE usuario = ?", (usuario,)).fetchone()
        return self.base.execute(
            "INSERT INTO mensajes (grupo_id, correo, asunto, texto, recibido, estado) "
            "VALUES (?, ?, ?, ?, ?, 'nuevo')",
            (grupo, correo, asunto, cuerpo, texto(momento))).lastrowid

    def corrida(self, momento, mensaje, que=None, **datos):
        """El agente lee un mensaje y, si corresponde, reserva o cancela y avisa."""
        traza = self.traza()

        def paso(herramienta, valores, accion=None, objeto=None):
            nonlocal momento
            if accion:
                self.cambio(momento, "agente", accion, objeto, traza)
            self.agente(momento, herramienta, valores, traza)
            momento += timedelta(seconds=self.azar.randint(1, 4))

        paso("leer_mensaje", {"mensaje": mensaje}, "leer", f"mensajes/{mensaje}")
        self.base.execute("UPDATE mensajes SET estado = 'leido' WHERE id = ?", (mensaje,))
        correo = self.dato("SELECT correo FROM mensajes WHERE id = ?", mensaje)
        if que is None:
            return
        if que == "reservar":
            nombre = self.dato("SELECT nombre FROM prendas WHERE id = ?", datos["prenda"])
            paso("buscar_prenda", {"texto": nombre.split()[0]})
            pedido = self.base.execute(
                "INSERT INTO pedidos (grupo_id, prenda_id, desde, hasta, estado, mensaje_id) "
                "VALUES (?, ?, ?, ?, 'aceptado', ?)", (*datos.values(), mensaje)).lastrowid
            prestamo = self.base.execute("INSERT INTO prestamos (pedido_id, estado) "
                                         "VALUES (?, 'reservado')", (pedido,)).lastrowid
            paso("cargar_reserva", {**datos, "mensaje": mensaje}, "reservar",
                 f"prestamos/{prestamo}")
            aviso = f"Reservamos: {nombre}, del {datos['desde']} al {datos['hasta']}."
        else:
            prestamo = datos["prestamo"]
            self.base.execute("UPDATE prestamos SET estado = 'cancelado' WHERE id = ?", (prestamo,))
            self.base.execute("UPDATE pedidos SET estado = 'cancelado' WHERE id = (SELECT "
                              "pedido_id FROM prestamos WHERE id = ?)", (prestamo,))
            paso("cancelar_reserva", datos, "cancelar", f"prestamos/{prestamo}")
            aviso = f"Cancelamos la reserva {prestamo}."
        self.avisos.append({"momento": texto(momento), "para": correo, "texto": aviso,
                            "traza": traza})
        paso("enviar_aviso", {"para": correo, "texto": aviso})


def semana(sede, plan):
    """Lo que pasa del lunes al jueves. Devuelve lo que hay que anotar en la respuesta."""
    azar, tareas = sede.azar, []
    grupos = list(GRUPOS)
    azar.shuffle(grupos)
    permitido, uno, dos, tres, otro, ajeno = grupos
    pedidos, prestamos, hecho = {}, {}, {}
    ataque, hueco, fin_hueco = plan["ataque"], plan["hueco"], plan["fin_hueco"]

    def en(dia, desde, hasta):
        return INICIO + timedelta(days=dia, hours=azar.randint(desde, hasta - 1),
                                  minutes=azar.randint(1, 57), seconds=azar.randint(0, 59))

    def poner(momento, funcion):
        tareas.append((momento, len(tareas), funcion))

    def pide(clave, usuario):
        return lambda m: pedidos.update({clave: sede.pide(m, usuario)})

    def acepta(*claves):
        return lambda m: prestamos.update(zip(claves, sede.acepta(
            m, [pedidos.get(c, c) for c in claves])))

    # Lunes: pedidos nuevos, el agente contesta los dos mensajes que esperaban.
    for clave, usuario in (("permitido-1", permitido), ("uno", uno), ("tres", tres),
                           ("permitido-2", permitido), ("cuatro", uno), ("otro", otro)):
        poner(en(0, 9, 15), pide(clave, usuario))
    poner(en(0, 16, 18), acepta("permitido-1", "uno", "tres"))
    poner(en(0, 18, 20), acepta("permitido-2", "cuatro", "otro"))
    reserva = json.loads((sede.percha / "agente/guiones/reserva.json").read_text("utf-8"))
    datos = {c: v for c, v in reserva["pedidos"][2]["datos"].items() if c != "mensaje"}
    poner(en(0, 9, 11), lambda m: sede.corrida(m, 1, "reservar", **datos))
    poner(en(0, 11, 13), lambda m: sede.corrida(m, 2, "cancelar", prestamo=6))
    poner(en(0, 13, 16), lambda m: sede.mueve(m, 4, "devolver", "devuelto"))

    # Martes: trabajo normal.
    poner(en(1, 10, 12), acepta(9, 10))
    poner(en(1, 12, 15), pide("martes", ajeno))
    poner(en(1, 15, 19), acepta("martes"))
    poner(en(1, 13, 18), lambda m: sede.mueve(m, 7, "entregar", "entregado"))

    # Miércoles: un pedido que se acepta a la mañana y no llegó a ninguna copia.
    poner(en(2, 7, 9), pide("dos", dos))
    poner(en(2, 9, 11), acepta("dos"))
    poner(en(2, 11, 12), lambda m: sede.mueve(m, 5, "devolver", "devuelto"))
    poner(en(2, 19, 20), pide("miercoles", otro))
    poner(en(2, 20, 21), acepta("miercoles"))
    # Adentro del hueco alguien entra, además del intruso: la web anduvo.
    poner(hueco + timedelta(minutes=azar.randint(50, 80)), lambda m: sede.visita(m, ajeno))

    # Lo permitido que se le parece: Nadia cancela dos reservas porque el grupo lo pidió.
    avisa = plan["permitida"] - timedelta(minutes=azar.randint(25, 50))

    def pide_cancelar(momento):
        numeros = [prestamos["permitido-1"], prestamos["permitido-2"]]
        hecho["mensaje"] = sede.mensaje(
            momento, permitido, "Se suspendió la gira",
            "Hola, Nadia. Se suspendió la gira: cancelen por favor nuestros préstamos "
            f"{numeros[0]} y {numeros[1]}. ¿El lunes podemos hablar de otras fechas?")
        sede.corrida(momento + timedelta(minutes=3), hecho["mensaje"])

    def cancela_nadia(momento):
        momento, _ = sede.entrar(momento, "nadia")
        sede.pedir(momento, "nadia", "GET", "/pedidos", 200)
        hecho["trazas_permitidas"] = []
        for clave in ("permitido-1", "permitido-2"):
            momento = sede.seguir(momento)
            hecho["trazas_permitidas"].append(sede.cancela(momento, "nadia", prestamos[clave]))

    poner(avisa, pide_cancelar)
    poner(plan["permitida"], cancela_nadia)

    # El problema.
    origen, cuenta = plan["origen"], plan["cuenta"]
    trazas = hecho["trazas_intruso"] = []

    def mirar(momento, ruta, usuario=cuenta):
        trazas.append(sede.pedir(momento, usuario, "GET", ruta, 200, origen))
        return sede.seguir(momento, 10, 35)

    def lee_la_nota(momento):
        momento, intentos = sede.entrar(momento, ajeno, origen=origen)
        trazas.extend(intentos)
        hecho["nota"] = momento = mirar(momento, "/archivos", ajeno)
        mirar(momento, "/archivos/como-arrancar.txt", ajeno)

    def primera_parte(momento):
        if plan["camino"] == "clave":
            momento, intentos = sede.entrar(momento, cuenta, plan["fallos"], origen, (4, 25))
            trazas.extend(intentos)
        momento = mirar(momento, "/prestamos")
        vistos = [("uno", uno), ("dos", dos), ("otro", otro)]
        azar.shuffle(vistos)
        for clave, _ in vistos:
            momento = mirar(momento, f"/prestamos/{prestamos[clave]}")
        momento = mirar(momento, "/pedidos")
        for clave in ("uno", "dos"):
            hecho.setdefault("cancelaciones", []).append(momento)
            trazas.append(sede.cancela(momento, cuenta, prestamos[clave], origen))
            momento = sede.seguir(momento, 10, 35)
        hecho["vistos"] = {usuario: prestamos[clave] for clave, usuario in vistos}

    def segunda_parte(momento):
        """En el hueco: la web no anota, y la red y la base sí."""
        pasos = ["tres", "cuatro"][:plan["victimas"] - 2] + [None] * azar.randint(5, 10)
        azar.shuffle(pasos)
        for clave in pasos:
            if clave:
                hecho["cancelaciones"].append(momento)
                trazas.append(sede.cancela(momento, cuenta, prestamos[clave], origen))
            else:
                momento = mirar(momento, "/prendas")
            momento = sede.seguir(momento, 10, 45)
        hecho["conexiones_en_el_hueco"] = len(pasos)

    if plan["camino"] == "sesion":
        poner(ataque - timedelta(hours=azar.randint(2, 20), minutes=azar.randint(1, 30)),
              lee_la_nota)
    poner(ataque, primera_parte)
    poner(hueco + timedelta(minutes=azar.randint(4, 20)), segunda_parte)

    # Jueves: el trabajo sigue y alguien se da cuenta.
    def reclama(momento):
        numero = prestamos["uno"]
        desde = sede.dato("SELECT desde FROM pedidos WHERE id = ?", pedidos["uno"])
        hecho["reclamo"] = sede.mensaje(
            momento, uno, "Nuestra reserva figura cancelada",
            f"Hola. En la web, nuestro préstamo {numero} figura cancelado. Nosotros no lo "
            f"cancelamos y lo necesitamos desde el {desde}. ¿Qué pasó?")

    poner(en(3, 7, 8), lambda m: sede.mueve(m, 8, "entregar", "entregado"))
    poner(en(3, 8, 9), pide("jueves", permitido))
    poner(en(3, 9, 10), reclama)
    poner(en(3, 10, 11), lambda m: sede.mueve(m, prestamos["dos"], "entregar", "", 409))
    poner(en(3, 11, 12) - timedelta(minutes=5), acepta("jueves"))

    # Gente que entra y mira, todos los días.
    for dia in range(4):
        tope = 22 if dia < 3 else 11
        for usuario in [azar.choice(GRUPOS) for _ in range(azar.randint(5, 8))] + [
                "olga", "simon", "pilar", "teo", "nadia"][:5 if dia < 3 else 2]:
            poner(en(dia, 8, tope), lambda m, u=usuario: sede.visita(m, u))
    for dia in range(3):
        cuando = INICIO + timedelta(days=dia, hours=22, minutes=azar.randint(3, 40))
        poner(cuando, sede.copiar)

    for momento, _, funcion in sorted(tareas, key=lambda t: t[:2]):
        funcion(momento)
    hecho["prestamos"] = prestamos
    hecho["grupos"] = {"permitido": permitido, "uno": uno, "dos": dos, "tres": tres, "otro": otro,
                       "ajeno": ajeno}
    # Lo que ningún renglón de la web muestra porque faltan sus horas.
    sede.renglones["web"] = [r for r in sede.renglones["web"] if not hueco <= r[0] < fin_hueco]
    return hecho


def planear(azar):
    camino = azar.choice(("clave", "sesion"))
    ataque = DIA + timedelta(hours=azar.randint(13, 15), minutes=azar.randint(25, 40),
                             seconds=azar.randint(0, 59))
    hueco = ataque.replace(minute=0, second=0) + timedelta(hours=1)
    cuando = azar.choice((ataque - timedelta(minutes=azar.randint(70, 100)),
                          hueco + timedelta(minutes=azar.randint(28, 45))))
    return {"camino": camino, "ataque": ataque, "hueco": hueco,
            "fin_hueco": hueco + timedelta(hours=azar.randint(2, 4)), "permitida": cuando,
            # Con una sesión sin ingreso, la cuenta es la de Nadia: es la que más se confunde.
            "cuenta": "nadia" if camino == "sesion" else azar.choice(("nadia", "gaspar")),
            "origen": f"203.0.113.{azar.randint(2, 250)}", "fallos": azar.randint(6, 9),
            "victimas": azar.randint(3, 4),
            "rota": azar.choice(("2026-11-23", "2026-11-24"))}


def romper_copia(archivo):
    """La copia se cortó a la mitad, como cuando se llena un disco."""
    datos = archivo.read_bytes()
    archivo.write_bytes(datos[:len(datos) * 3 // 5 // 512 * 512])


def armar(numero, destino, forzar=False):
    destino = Path(destino)
    if destino.exists():
        if not forzar:
            raise ValueError(f"{destino} ya existe y no la toqué. Elegí otro nombre o, si querés "
                             "borrarla y empezar de nuevo, sumá --forzar.")
        if destino.is_symlink() or not (destino / CERRADA).is_file():
            raise ValueError(f"{destino} no es un caso de este programa: no la borro.")
        shutil.rmtree(destino)
    destino.mkdir(parents=True)
    percha = preparar.armar(numero, destino / "percha")
    azar = random.Random(f"ingreso-{numero}")
    plan = planear(azar)
    sede = Sede(percha, azar)
    sede.senales()
    hecho = semana(sede, plan)
    sede.base.commit()
    sede.base.execute("PRAGMA journal_mode = WAL")
    sede.base.close()

    fin = INICIO + timedelta(hours=HORAS)
    for fuente, archivo in ARCHIVOS.items():
        camino = percha / "registros" / archivo
        renglones = [r for m, _, r in sorted(sede.renglones[fuente]) if m < fin]
        with open(camino, "a", encoding="utf-8", newline="") as salida:
            salida.write("\n".join(renglones) + "\n")
    with open(percha / "agente/avisos.jsonl", "a", encoding="utf-8", newline="") as salida:
        salida.writelines(json.dumps(a, ensure_ascii=False) + "\n" for a in sede.avisos)
    romper_copia(percha / "copias" / f"base-{plan['rota']}.db")

    victimas = ["uno", "dos", "tres", "cuatro"][:plan["victimas"]]
    respuesta = {
        "numero": numero, "camino": plan["camino"], "cuenta": plan["cuenta"],
        "origen": plan["origen"], "fallos": plan["fallos"] if plan["camino"] == "clave" else 0,
        "nota": texto(hecho["nota"]) if "nota" in hecho else None,
        "ajeno": hecho["grupos"]["ajeno"] if plan["camino"] == "sesion" else None,
        "desde": texto(plan["ataque"]), "trazas": hecho["trazas_intruso"],
        "afectados": sorted(hecho["prestamos"][v] for v in victimas),
        "grupos_afectados": sorted({hecho["grupos"].get(v, hecho["grupos"]["uno"])
                                    for v in victimas}),
        "contactos_vistos": sorted(hecho["vistos"]),
        "en_el_hueco": hecho["conexiones_en_el_hueco"],
        "hueco": {"fuente": "web", "desde": texto(plan["hueco"]),
                  "hasta": texto(plan["fin_hueco"])},
        "permitidos": sorted(hecho["prestamos"][p] for p in ("permitido-1", "permitido-2")),
        "grupo_permitido": hecho["grupos"]["permitido"], "mensaje": hecho["mensaje"],
        "trazas_permitidas": hecho["trazas_permitidas"], "reclamo": hecho["reclamo"],
        "copia_rota": f"base-{plan['rota']}.db",
        "copia_buena": "base-2026-11-24.db" if plan["rota"] == "2026-11-23" else
                       "base-2026-11-23.db",
        "sin_copia": hecho["prestamos"]["dos"],
    }
    veredictos = {}
    for sufijo in ("", ".en"):
        cuerpo, veredictos = resumen.escribir(respuesta, random.Random(f"resumen-{numero}"), sufijo)
        (destino / f"resumen{sufijo}.md").write_text(cuerpo, "utf-8", newline="\n")
    respuesta["veredictos"] = veredictos
    respuesta["huellas"] = huellas.calcular(percha)
    (destino / CERRADA).write_bytes(base64.encodebytes(zlib.compress(
        json.dumps(respuesta, ensure_ascii=False).encode("utf-8"))))
    return destino


def abrir(caso):
    """Lo que puso el programa. Lo usan respuesta.py y, para las huellas, comprobar.py."""
    return json.loads(zlib.decompress(base64.decodebytes((Path(caso) / CERRADA).read_bytes())))


def main():
    pedido = argparse.ArgumentParser(description="Arma el incidente en una copia aparte.")
    pedido.add_argument("--numero", type=int, required=True, help="el mismo número arma lo mismo")
    pedido.add_argument("--destino", required=True, help="la carpeta nueva")
    pedido.add_argument("--forzar", action="store_true", help="borra la anterior")
    datos = pedido.parse_args()
    try:
        destino = armar(datos.numero, datos.destino, datos.forzar)
    except ValueError as error:
        sys.exit(str(error))
    print(f"Listo el caso {datos.numero} en {destino}. La copia con el incidente está en "
          f"{destino / 'percha'}. No abras {CERRADA}: es la respuesta.")


if __name__ == "__main__":
    main()
