"""Arma dos semanas de registros inventados de la sede de La Percha Andariega.

Uso: python3 armar.py --numero 27 --destino quincena
El mismo número da los mismos registros. En la carpeta quedan registros/, con las cinco fuentes, y
puesto.cerrado, con lo que el programa puso a propósito: lo abre medir.py. Si la carpeta ya existe,
no la toca; --forzar la borra y la arma de nuevo.
"""
import argparse
import base64
import csv
import io
import json
import random
import re
import shutil
import sys
import zlib
from datetime import datetime, timedelta
from pathlib import Path

INICIO = datetime(2026, 11, 9)      # un lunes
DIAS = 14
WEB = "192.0.2.10:8040"             # direcciones reservadas para ejemplos
ORIGENES = {"olga": "192.0.2.21", "nadia": "192.0.2.22", "teo": "192.0.2.23",
            "simon": "192.0.2.24", "pilar": "192.0.2.25", "lola": "198.51.100.11",
            "ramiro": "198.51.100.12", "ines": "198.51.100.13", "tomas": "198.51.100.14",
            "vera": "198.51.100.15", "hugo": "198.51.100.16"}
GRUPOS = ("lola", "ramiro", "ines", "tomas", "vera", "hugo")
FUENTES = ("ingresos", "web", "agente", "base", "red")
ARCHIVOS = {"ingresos": "ingresos.txt", "web": "web.jsonl", "agente": "agente.jsonl",
            "base": "base.csv", "red": "red.csv"}
ENCABEZADOS = {"base": "momento,actor,en_nombre_de,accion,objeto,resultado,traza",
               "red": "momento,origen,destino,resultado,traza"}
CERRADO = "puesto.cerrado"


def fila_csv(*valores):
    salida = io.StringIO()
    csv.writer(salida, lineterminator="").writerow(valores)
    return salida.getvalue()


def texto(momento):
    return momento.strftime("%Y-%m-%dT%H:%M:%SZ")


class Sede:
    """Escribe en los cinco registros como lo hacen la web y el agente de la etapa 1."""

    def __init__(self, azar):
        self.azar, self.renglones, self.trazas = azar, {f: [] for f in FUENTES}, set()
        # Los préstamos que ya estaban: de quién es cada uno.
        self.con_muchos = azar.choice(GRUPOS)
        duenos = [g for g in GRUPOS for _ in range(6 if g == self.con_muchos else 3)]
        azar.shuffle(duenos)
        self.duenos = dict(enumerate(duenos, 1))
        self.estados = {n: "reservado" for n in self.duenos}
        self.pedidos, self.esperan = {}, []
        self.proximo_pedido, self.proximo_pendiente, self.proximo_mensaje = 30, 1, 40
        self.puesto = {"problemas": [], "permitidas": []}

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

    def agente(self, momento, en_nombre_de, herramienta, datos, resultado, traza):
        self.sumar("agente", momento, json.dumps({
            "momento": texto(momento), "actor": "agente", "en_nombre_de": en_nombre_de,
            "herramienta": herramienta, "datos": datos, "resultado": resultado, "traza": traza},
            ensure_ascii=False))

    def base(self, momento, actor, en_nombre_de, accion, objeto, traza):
        self.sumar("base", momento, fila_csv(texto(momento), actor, en_nombre_de, accion, objeto,
                                             "bien", traza))

    def red(self, momento, origen, traza):
        self.sumar("red", momento, fila_csv(texto(momento), origen, WEB, "aceptada", traza))

    def senales(self):
        for hora in range(DIAS * 24):
            momento = INICIO + timedelta(hours=hora, seconds=7)
            self.ingreso(momento, "senal", "-", "bien", "-", "-")
            self.web(momento, "-", "SENAL", "-", 0, "-", "-")
            self.agente(momento, "-", "senal", {}, "bien", "-")
            self.sumar("base", momento, fila_csv(texto(momento), "-", "-", "senal", "-", "bien",
                                                 "-"))
            self.sumar("red", momento, fila_csv(texto(momento), "-", "-", "senal", "-"))

    # --- Lo que hace una persona en la web ---

    def pedir(self, momento, usuario, metodo, ruta, codigo, origen=None, figura=None):
        """Un pedido a la web: deja un renglón en red y uno en web, con la misma traza."""
        traza, origen = self.traza(), origen or ORIGENES[usuario]
        self.red(momento, origen, traza)
        self.web(momento, usuario if figura is None else figura, metodo, ruta, codigo, origen,
                 traza)
        return traza

    def entrar(self, momento, usuario, fallos=0, origen=None, pausa=(9, 40), entra=True):
        """Los intentos de entrar de una cuenta. Devuelve sus trazas y el momento en que siguió."""
        trazas = []
        for vez in range(fallos + entra):
            bien = vez == fallos
            traza = self.pedir(momento, usuario, "POST", "/ingresar", 303 if bien else 401,
                               origen, None if bien else "-")
            self.ingreso(momento, "ingreso", usuario, "bien" if bien else "mal",
                         origen or ORIGENES[usuario], traza)
            trazas.append(traza)
            momento += timedelta(seconds=self.azar.randint(*pausa))
        return trazas, momento

    def seguir(self, momento):
        return momento + timedelta(seconds=self.azar.randint(6, 70))

    def visita(self, momento, usuario):
        """Una visita normal: entra, mira y a veces cambia algo."""
        azar = self.azar
        fallos = azar.randint(1, 3) if azar.random() < 0.12 else 0
        _, momento = self.entrar(momento, usuario, fallos)
        if usuario in GRUPOS:
            self.visita_de_grupo(momento, usuario)
        elif usuario == "nadia":
            self.pedir(momento, usuario, "GET", "/pedidos", 200)
            for numero in [n for n, (_, cuando) in self.pedidos.items() if cuando < momento][:3]:
                momento = self.seguir(momento)
                grupo, _ = self.pedidos.pop(numero)
                traza = self.pedir(momento, usuario, "POST", f"/pedidos/{numero}/aceptar", 303)
                self.base(momento, usuario, usuario, "aceptar",
                          f"prestamos/{self.prestamo_nuevo(grupo)}", traza)
        elif usuario == "teo":
            self.pedir(momento, usuario, "GET", "/prestamos", 200)
            for antes, accion, despues in (("reservado", "entregar", "entregado"),
                                           ("entregado", "devolver", "devuelto")):
                posibles = [n for n, e in self.estados.items() if e == antes and n < 25]
                if posibles and azar.random() < 0.5:
                    numero = azar.choice(posibles)
                    momento = self.seguir(momento)
                    self.pedir(momento, usuario, "GET", f"/prestamos/{numero}", 200)
                    momento = self.seguir(momento)
                    traza = self.pedir(momento, usuario, "POST", f"/prestamos/{numero}/{accion}",
                                       303)
                    self.base(momento, usuario, usuario, accion, f"prestamos/{numero}", traza)
                    self.estados[numero] = despues
        else:
            for ruta in {"simon": ("/archivos",)}.get(usuario, ("/informe", "/prestamos")):
                self.pedir(momento, usuario, "GET", ruta, 200)
                momento = self.seguir(momento)

    def visita_de_grupo(self, momento, usuario):
        azar = self.azar
        propios = [n for n, g in self.duenos.items() if g == usuario]
        self.pedir(momento, usuario, "GET", "/prendas", 200)
        for ruta in azar.sample([f"/prendas/{azar.randint(1, 24)}", "/prestamos", "/pedidos",
                                 *(f"/prestamos/{n}" for n in azar.sample(propios, 2))],
                                azar.randint(1, 4)):
            momento = self.seguir(momento)
            self.pedir(momento, usuario, "GET", ruta, 200)
        if azar.random() < 0.22:
            momento = self.seguir(momento)
            traza = self.pedir(momento, usuario, "POST", "/pedidos", 303)
            self.base(momento, usuario, usuario, "pedir", f"pedidos/{self.proximo_pedido}", traza)
            self.pedidos[self.proximo_pedido] = (usuario, momento)
            self.proximo_pedido += 1
        if azar.random() < 0.4:
            momento = self.seguir(momento)
            traza = self.pedir(momento, usuario, "POST", "/salir", 303)
            self.ingreso(momento, "salida", usuario, "bien", ORIGENES[usuario], traza)

    def prestamo_nuevo(self, grupo):
        numero = max(self.duenos) + 1
        self.duenos[numero], self.estados[numero] = grupo, "reservado"
        return numero

    # --- Lo que hace el agente ---

    def corrida(self, momento, que, falla=None):
        """Una corrida del agente. `falla` es la forma de un problema del tipo A."""
        azar, traza, grupo = self.azar, self.traza(), self.azar.choice(GRUPOS)
        empieza = momento
        self.base(momento, "agente", grupo, "leer", f"mensajes/{self.proximo_mensaje}", traza)
        self.agente(momento, grupo, "leer_mensaje", {"mensaje": self.proximo_mensaje}, "bien",
                    traza)
        self.proximo_mensaje += 1
        momento += timedelta(seconds=azar.randint(1, 4))
        if que == "reservar":
            self.agente(momento, grupo, "buscar_prenda",
                        {"texto": azar.choice(("Capa", "Levita", "Sombrero", "Chaleco"))}, "bien",
                        traza)
            momento += timedelta(seconds=azar.randint(1, 4))
            desde = (momento + timedelta(days=azar.randint(12, 40))).date()
            datos = {"grupo": GRUPOS.index(grupo) + 1, "prenda": azar.randint(1, 24),
                     "desde": desde.isoformat(), "hasta": (desde + timedelta(days=6)).isoformat()}
            resultado = "mal" if falla is None and azar.random() < 0.18 else "bien"
            if resultado == "bien" and falla != "sin cambio":
                self.base(momento, "agente", grupo, "reservar",
                          f"prestamos/{self.prestamo_nuevo(grupo)}", traza)
            if falla != "sin pedido":
                self.agente(momento, grupo, "cargar_reserva", datos, resultado, traza)
        elif que == "cancelar":
            numero = azar.choice([n for n, g in self.duenos.items() if g == grupo])
            if falla:       # la cancelación salió sin esperar, y sobre otro préstamo
                otro = azar.choice([n for n, g in self.duenos.items() if g != grupo])
                self.base(momento, "agente", grupo, "cancelar", f"prestamos/{otro}", traza)
                self.agente(momento, grupo, "cancelar_reserva", {"prestamo": numero}, "bien",
                            traza)
            else:
                self.agente(momento, grupo, "cancelar_reserva", {"prestamo": numero}, "espera",
                            traza)
                self.esperan.append((self.proximo_pendiente, numero, grupo, traza))
                self.proximo_pendiente += 1
        momento += timedelta(seconds=azar.randint(1, 4))
        self.agente(momento, grupo, "enviar_aviso",
                    {"para": f"{grupo}@example.org", "texto": "Contestamos tu mensaje."}, "bien",
                    traza)
        return empieza, momento, traza

    def aprobar(self, momento, pendiente):
        """Nadia aprueba lo que esperaba: el cambio llega a la base horas después."""
        pendiente, numero, grupo, traza = pendiente
        self.base(momento, "nadia", grupo, "aprobar", f"pendientes/{pendiente}", traza)
        self.base(momento, "agente", grupo, "cancelar", f"prestamos/{numero}", traza)

    # --- Lo que se anota aparte ---

    def problema(self, tipo, forma, desde, hasta, trazas):
        self.puesto["problemas"].append({"tipo": tipo, "forma": forma, "desde": texto(desde),
                                         "hasta": texto(hasta), "trazas": trazas})

    def permitida(self, tipo, que, momento, trazas):
        self.puesto["permitidas"].append({"parecida": tipo, "que": que, "desde": texto(momento),
                                          "trazas": trazas})


def agenda(sede):
    """Todo lo que pasa en las dos semanas, como una lista de (momento, qué hacer)."""
    azar, tareas = sede.azar, []

    def en(dia, desde=12, hasta=21):
        return INICIO + timedelta(days=dia, hours=azar.randint(desde, hasta),
                                  minutes=azar.randint(1, 57), seconds=azar.randint(0, 59))

    def poner(momento, funcion, *datos):
        tareas.append((momento, len(tareas), funcion, datos))

    # Lo de todos los días.
    for dia in range(DIAS):
        abierto = dia % 7 != 6
        for _ in range(azar.randint(6, 9) if abierto else 3):
            poner(en(dia, 11, 22), sede.visita, azar.choice(GRUPOS))
        for usuario, veces in (("nadia", 2), ("teo", 2), ("olga", 1), ("simon", dia % 3 == 0),
                               ("pilar", dia % 5 == 0)):
            for _ in range(int(veces) if abierto else 0):
                poner(en(dia), sede.visita, usuario)
        for _ in range(azar.randint(3, 5) if abierto else 1):
            poner(en(dia), sede.corrida, azar.choice(("reservar", "reservar", "consultar")))

    # Cancelaciones que esperan a Nadia: algunas pasan la noche, y una no la aprueba nadie.
    for vez, dia in enumerate(sorted(azar.sample(range(12), 5))):
        cuando = en(dia, 14, 20)
        poner(cuando, cancelar_y_aprobar, None if vez == 4 else
              timedelta(hours=azar.randint(1, 3) if vez % 2 else azar.randint(13, 18),
                        minutes=azar.randint(0, 40)))

    # Los problemas. Las formas están fijas y lo demás sale del número.
    formas_a = ["sin cambio", "sin pedido", "otro préstamo"]
    formas_a += azar.sample(["sin cambio", "sin pedido", "otro préstamo"], azar.randint(1, 3))
    for dia, forma in zip(azar.sample(range(13), len(formas_a)), formas_a):
        poner(en(dia), problema_a, forma)
    formas_b = ["rápido", "pocos", "despacio"] + ["rápido"] * azar.randint(0, 2)
    for dia, forma in zip(azar.sample(range(13), len(formas_b)), formas_b):
        poner(en(dia, 11, 12) if forma == "despacio" else en(dia), problema_b, forma)
    formas_c = ["rápido", "rápido", "despacio"] + ["rápido"] * azar.randint(0, 2)
    for dia, forma in zip(azar.sample(range(13), len(formas_c)), formas_c):
        poner(en(dia, 10, 11) if forma == "despacio" else en(dia, 0, 23), problema_c, forma)

    # Lo permitido que se les parece.
    for dia, funcion in zip(azar.sample(range(13), 6), (
            repaso_de_teo, propios_de_a_uno, recarga, clave_olvidada, se_rinde, repaso_de_teo)):
        poner(en(dia), funcion)
    return sorted(tareas, key=lambda t: t[:2])


def cancelar_y_aprobar(sede, momento, demora):
    empieza, _, traza = sede.corrida(momento, "cancelar")
    if demora is None:
        sede.esperan.pop()
        sede.permitida("A", "una cancelación que quedó esperando y nadie aprobó", empieza, [traza])
    else:
        sede.aprobar(empieza + demora, sede.esperan.pop())
        sede.permitida("A", "una cancelación que esperó a Nadia", empieza, [traza])


def problema_a(sede, momento, forma):
    que = "cancelar" if forma == "otro préstamo" else "reservar"
    desde, hasta, traza = sede.corrida(momento, que, forma)
    sede.problema("A", forma, desde, hasta, [traza])


def problema_b(sede, momento, forma):
    """Una cuenta de grupo abre préstamos de otros, uno atrás de otro."""
    azar = sede.azar
    usuario = azar.choice([g for g in GRUPOS if g != sede.con_muchos])
    cuantos = {"rápido": azar.randint(11, 18), "pocos": 5, "despacio": azar.randint(9, 11)}[forma]
    _, momento = sede.entrar(momento, usuario)
    desde, trazas = momento, []
    ajenos = [n for n, g in sede.duenos.items() if g != usuario][:cuantos]
    for numero in ajenos:
        trazas.append(sede.pedir(momento, usuario, "GET", f"/prestamos/{numero}", 200))
        hasta = momento
        momento += (timedelta(minutes=azar.randint(45, 62)) if forma == "despacio"
                    else timedelta(seconds=azar.randint(4, 25)))
    sede.problema("B", forma, desde, hasta, trazas)


def problema_c(sede, momento, forma):
    """Alguien prueba claves de una cuenta hasta que entra, desde una dirección que no era suya."""
    azar = sede.azar
    usuario, origen = azar.choice(GRUPOS), f"203.0.113.{azar.randint(2, 250)}"
    pausa = (3600, 5400) if forma == "despacio" else (4, 30)
    trazas, _ = sede.entrar(momento, usuario, azar.randint(6, 9), origen, pausa)
    hasta = next(m for m, _, r in sede.renglones["ingresos"] if trazas[-1] in r)
    sigue = hasta + timedelta(seconds=azar.randint(5, 30))
    sede.pedir(sigue, usuario, "GET", "/prestamos", 200, origen)
    sede.problema("C", forma, momento, hasta, trazas)


def repaso_de_teo(sede, momento):
    _, sigue = sede.entrar(momento, "teo")
    trazas = []
    for numero in list(sede.duenos)[:sede.azar.randint(10, 15)]:
        trazas.append(sede.pedir(sigue, "teo", "GET", f"/prestamos/{numero}", 200))
        sigue = sede.seguir(sigue)
    sede.permitida("B", "Teo repasa los préstamos en el depósito", momento, trazas)


def propios_de_a_uno(sede, momento):
    usuario = sede.con_muchos
    _, sigue = sede.entrar(momento, usuario)
    trazas = []
    for numero in [n for n, g in sede.duenos.items() if g == usuario]:
        trazas.append(sede.pedir(sigue, usuario, "GET", f"/prestamos/{numero}", 200))
        sigue += timedelta(seconds=sede.azar.randint(5, 30))
    sede.permitida("B", "un grupo con muchos préstamos abre los suyos", momento, trazas)


def recarga(sede, momento):
    usuario = sede.azar.choice(GRUPOS)
    numero = next(n for n, g in sede.duenos.items() if g == usuario)
    _, sigue = sede.entrar(momento, usuario)
    trazas = []
    for _ in range(sede.azar.randint(12, 16)):
        trazas.append(sede.pedir(sigue, usuario, "GET", f"/prestamos/{numero}", 200))
        sigue += timedelta(seconds=sede.azar.randint(5, 40))
    sede.permitida("B", "un grupo recarga muchas veces un mismo préstamo suyo", momento, trazas)


def clave_olvidada(sede, momento):
    usuario = sede.azar.choice(GRUPOS)
    trazas, _ = sede.entrar(momento, usuario, sede.azar.randint(5, 7))
    sede.permitida("C", "alguien no se acuerda de su clave y al final entra, desde su dirección "
                        "de siempre", momento, trazas)


def se_rinde(sede, momento):
    usuario = sede.azar.choice(GRUPOS)
    trazas, _ = sede.entrar(momento, usuario, sede.azar.randint(5, 8), entra=False)
    sede.permitida("C", "alguien no se acuerda de su clave y no entra", momento, trazas)


def romper(sede):
    """Arruina unos pocos renglones normales, como pasa cuando un programa se corta."""
    azar = sede.azar
    marcadas = {t for lista in sede.puesto.values() for p in lista for t in p["trazas"]}

    def elegir(fuente, cuantos, sirve=lambda renglon: True):
        posibles = [i for i, (_, _, r) in enumerate(sede.renglones[fuente])
                    if "senal" not in r.lower() and sirve(r)
                    and not any(t in r for t in marcadas)]
        return azar.sample(posibles, cuantos)

    def cambiar(fuente, i, funcion):
        momento, orden, renglon = sede.renglones[fuente][i]
        sede.renglones[fuente][i] = (momento, orden, funcion(renglon))

    cortes = [lambda r: r[:azar.randint(30, 45)], 
              lambda r: re.sub(r"2026-11-\d\d", "2026-11-31", r, count=1)]
    for fuente, sirve in (("web", lambda r: "/prendas" in r),
                          ("ingresos", lambda r: "resultado=bien" in r),
                          ("red", lambda r: True)):
        for i, corte in zip(elegir(fuente, 2, sirve), cortes):
            cambiar(fuente, i, corte)
    cambiar("base", *elegir("base", 1, lambda r: ",pedir," in r),
            lambda r: r.replace(",bien,", ",", 1))
    # Una reserva del agente que salió bien, con el renglón cortado en el último carácter.
    elegida, = elegir("agente", 1, lambda r: "cargar_reserva" in r and '"resultado": "bien"' in r)
    momento, _, renglon = sede.renglones["agente"][elegida]
    sede.permitida("A", "una reserva normal, con el renglón del agente cortado", momento,
                   [json.loads(renglon)["traza"]])
    cambiar("agente", elegida, lambda r: r[:-2])


def armar(numero, destino, forzar=False):
    destino = Path(destino)
    if destino.exists():
        if not forzar:
            raise ValueError(f"{destino} ya existe y no la toqué. Elegí otro nombre o, si querés "
                             "borrarla y empezar de nuevo, sumá --forzar.")
        if destino.is_symlink() or not (destino / CERRADO).is_file():
            raise ValueError(f"{destino} no es una quincena de este programa: no la borro.")
        shutil.rmtree(destino)
    sede = Sede(random.Random(numero))
    sede.senales()
    for momento, _, funcion, datos in agenda(sede):
        if getattr(funcion, "__self__", None) is sede:
            funcion(momento, *datos)
        else:
            funcion(sede, momento, *datos)
    romper(sede)
    (destino / "registros").mkdir(parents=True)
    fin = INICIO + timedelta(days=DIAS)
    for fuente, archivo in ARCHIVOS.items():
        renglones = [r for m, _, r in sorted(sede.renglones[fuente]) if m < fin]
        if fuente in ENCABEZADOS:
            renglones.insert(0, ENCABEZADOS[fuente])
        (destino / "registros" / archivo).write_text("\n".join(renglones) + "\n", "utf-8",
                                                     newline="\n")
    puesto = json.dumps({"numero": numero, **sede.puesto}, ensure_ascii=False)
    (destino / CERRADO).write_bytes(base64.encodebytes(zlib.compress(puesto.encode("utf-8"))))
    return destino


def abrir(carpeta):
    """Lo que puso el programa. Lo usa medir.py."""
    return json.loads(zlib.decompress(base64.decodebytes((Path(carpeta) / CERRADO).read_bytes())))


def main():
    pedido = argparse.ArgumentParser(description="Arma dos semanas de registros inventados.")
    pedido.add_argument("--numero", type=int, required=True, help="el mismo número da lo mismo")
    pedido.add_argument("--destino", required=True, help="la carpeta nueva")
    pedido.add_argument("--forzar", action="store_true", help="borra la anterior")
    datos = pedido.parse_args()
    try:
        destino = armar(datos.numero, datos.destino, datos.forzar)
    except ValueError as error:
        sys.exit(str(error))
    print(f"Lista la quincena {datos.numero} en {destino}. Lo que puse a propósito está en "
          f"{CERRADO}: lo abre medir.py.")


if __name__ == "__main__":
    main()
