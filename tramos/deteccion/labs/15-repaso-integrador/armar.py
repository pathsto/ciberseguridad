"""Arma una semana de registros inventados y guarda la respuesta aparte. Tiene respuestas: no lo abras antes de terminar."""
import csv
import io
import json
import random
import shutil
import sys
from datetime import datetime, timedelta

import apoyo
import reglas
from apoyo import a_fecha, a_texto, mas

PARES = [("ingresos", e) for e in ("catalogo", "archivos", "agentes", "puesto-1", "puesto-2", "puesto-3")] + [
    ("base", "catalogo"), ("agente", "agentes")] + [
    ("flujos", e) for e in ("archivos", "agentes", "puesto-1", "puesto-2", "puesto-3")]
PUESTO = {"10.4.1.21": "puesto-1", "10.4.1.22": "puesto-2", "10.4.1.23": "puesto-3",
          "10.4.1.30": "archivos", "10.4.1.40": "agentes"}
CASA = {"irene": "10.4.1.21", "mostrador": "10.4.1.21", "rocio": "10.4.1.22", "tomas": "10.4.1.23"}
EN_BASE = {"irene": "ipaz", "rocio": "rvera", "tomas": "tluna", "donaciones": "donaciones"}
NOMBRE = {"irene": "irene-paz", "rocio": "rocio-vera", "tomas": "tomas-luna"}
SIEMPRE = "2026-01-05T12:00:00Z"
DIAS = {"es": ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"],
        "en": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]}


class Azar:
    """Todo sale de random(), que con el mismo número da lo mismo en cualquier versión de Python."""
    def __init__(self, numero):
        self.r = random.Random(numero)

    def entre(self, a, b):
        return a + int(self.r.random() * (b - a + 1))

    def uno(self, lista):
        return lista[self.entre(0, len(lista) - 1)]

    def mezclar(self, lista):
        lista = list(lista)
        for n in range(len(lista) - 1, 0, -1):
            m = self.entre(0, n)
            lista[n], lista[m] = lista[m], lista[n]
        return lista


class Semana:
    def __init__(self, numero):
        self.numero, self.z = numero, Azar(numero)
        self.lunes = datetime(2027, 3, 1) + timedelta(weeks=self.z.entre(0, 25))
        self.eventos = []
        self.armar()

    # --- piezas

    def hora(self, dia, h, m=0, s=0):
        return a_texto(self.lunes + timedelta(days=dia, hours=h, minutes=m, seconds=s))

    def poner(self, hora, fuente, equipo, accion, historia=None, papel=None, **campos):
        evento = dict(hora=hora, hora_llegada=mas(hora, self.z.entre(1, 4)), fuente=fuente, equipo=equipo, accion=accion,
                      actor=None, en_nombre_de=None, objeto=None, resultado=None, origen=None, bytes=None,
                      historia=historia, papel=papel)
        evento.update(campos)
        self.eventos.append(evento)
        return evento

    def ingreso(self, hora, equipo, actor, origen, resultado="éxito", **mas_campos):
        return self.poner(hora, "ingresos", equipo, "ingreso", actor=actor, origen=origen, resultado=resultado, **mas_campos)

    def salida(self, hora, equipo, actor, origen, **mas_campos):
        return self.poner(hora, "ingresos", equipo, "salida", actor=actor, origen=origen, resultado="éxito", **mas_campos)

    def flujo(self, hora, origen, destino, cuanto=None, **mas_campos):
        return self.poner(hora, "flujos", PUESTO[origen], "conexión", objeto=destino, origen=origen,
                          bytes=cuanto or self.z.entre(2000, 90000), **mas_campos)

    def lectura(self, hora, objeto, permiso, **mas_campos):
        return self.poner(hora, "agente", "agentes", "leer", actor="asistente-catalogo", en_nombre_de=permiso,
                          objeto=objeto, resultado="éxito", origen="10.4.1.40", **mas_campos)

    # --- la semana

    def armar(self):
        z = self.z
        self.tipo = z.uno(["cuenta", "agente"])
        self.rota = z.uno(["R1", "R3"] if self.tipo == "cuenta" else ["R2", "R3"])
        self.falla = z.uno([f for r, f in reglas.FALLAS if r == self.rota])
        dias = z.mezclar([1, 2, 3, 4])
        self.dia, self.dia_parecido, dia_ruido, dia_dudoso = dias
        self.relojes = {e: (z.entre(-90, 90), z.entre(1, 3)) for e in ("catalogo", "archivos", "agentes")}
        # Casi iguales al de catalogo, para que ninguna regla dependa del error de un reloj.
        for e in ("puesto-1", "puesto-2", "puesto-3", "agentes"):
            self.relojes[e] = (self.relojes["catalogo"][0] + z.uno([-7, -5, -4, 4, 6, 8]), z.entre(1, 3))
        self.cambio = z.uno([1, 2, 3])     # a las 12:00 de ese día, «donaciones» pasa de Tomás a Rocío
        numeros = z.mezclar(range(41, 79))
        self.permiso_parecido, self.permiso_cerca = sorted((f"P-{numeros[0]}", f"P-{numeros[1]}"), key=lambda _: z.r.random())
        destinos = z.mezclar(["carnets.example", "imprenta.example", "encuestas.example", "planillas.example"])
        self.destino, self.destino_parecido = destinos[:2]
        self.destinos = [("correo.example", SIEMPRE, None), ("actualizaciones.example", SIEMPRE, None),
                         ("respaldo.example", SIEMPRE, None), (destinos[2], SIEMPRE, None)]
        if self.falla == "fechas":
            self.destinos.append((self.destino, SIEMPRE, self.hora(0, 0) if z.entre(0, 1) else mas(self.hora(0, 0), -86400 * z.entre(5, 40))))
        else:
            self.destinos.append((destinos[3], SIEMPRE, mas(self.hora(0, 0), -86400 * z.entre(5, 40))))
        self.destinos.sort()
        self.permisos = []
        self.anotar("P-10", "asistente-catalogo", "agentes", "leer", "/fichas/", None, SIEMPRE, None, SIEMPRE)

        if self.tipo == "cuenta":
            quien, otro = z.mezclar(["rocio", "tomas", "donaciones"])[:2]
            self.cadena_cuenta("real", self.dia, quien, z.uno([o for o in ("10.4.1.21", "10.4.1.22", "10.4.1.23")
                                                              if o != self.casa(quien, self.dia)]), self.destino)
            self.cadena_cuenta("parecida", self.dia_parecido, otro, self.casa(otro, self.dia_parecido), self.destino_parecido)
        else:
            quien, otro = "asistente-catalogo", "asistente-catalogo"
            self.cadena_agente("real", self.dia, self.destino)
            self.cadena_agente("parecida", self.dia_parecido, self.destino_parecido)
        self.quien, self.otro = quien, otro
        self.ruido(dia_ruido, dia_dudoso)
        self.rutina()
        self.hueco_y_preguntas()
        self.numerar()

    def casa(self, cuenta, dia):
        if cuenta == "donaciones":
            return CASA["rocio" if dia > self.cambio else "tomas"]
        return CASA[cuenta]

    def anotar(self, permiso, cuenta, equipo, accion, objeto, destino, desde, hasta, anotado):
        identidad = self.identidad_de(cuenta, desde)
        self.permisos.append((permiso, anotado, identidad, equipo, accion, objeto, destino, desde, hasta))

    def identidad_de(self, cuenta, hora):
        if cuenta == "donaciones":
            return NOMBRE["rocio" if hora >= self.hora(self.cambio, 12) else "tomas"]
        return NOMBRE.get(cuenta, cuenta)

    def arranque(self, historia, minuto):
        """La hora en que empieza una historia."""
        dia = self.dia if historia == "real" else self.dia_parecido
        return self.hora(dia, self.z.entre(14, 17), self.z.entre(*minuto), self.z.entre(0, 59))

    def autorizar(self, historia, dia, cuenta, equipo, accion, objeto, destino, t0):
        """La parecida tiene su permiso. La real tiene uno que casi sirve: otro día, otra persona u otro equipo."""
        z = self.z
        h = int(t0[11:13])
        if historia == "parecida":
            self.anotar(self.permiso_parecido, cuenta, equipo, accion, objeto, destino, self.hora(dia, h - 1),
                        self.hora(dia, h + 3), self.hora(dia - 1, z.entre(12, 18), z.entre(0, 59)))
            return
        de, desde, hasta = cuenta, self.hora(dia, h - 1), self.hora(dia, h + 3)
        self.casi = z.uno(["día", "equipo"] if cuenta == "asistente-catalogo" else ["día", "equipo", "persona"])
        if self.casi == "día":
            desde, hasta = self.hora(dia - 1, h - 1), self.hora(dia - 1, h + 3)
        elif self.casi == "equipo":
            equipo = "archivos"
        else:
            de = "irene"
        self.anotar(self.permiso_cerca, de, equipo, accion, objeto, destino, desde, hasta,
                    self.hora(max(dia - 2, 0), 11, z.entre(0, 59)))

    def al_reloj(self, hora_catalogo, equipo):
        """La misma hora real, como la marca el reloj de otro equipo."""
        return mas(hora_catalogo, self.relojes[equipo][0] - self.relojes["catalogo"][0])

    def cerrar(self, historia, flujo, cuenta, origen):
        """La sesión se cierra tan cerca de la conexión que los relojes no alcanzan para ordenarlas."""
        a, b = self.relojes[flujo["equipo"]], self.relojes["catalogo"]
        real = mas(flujo["hora"], -a[0])
        self.salida(mas(real, b[0] + self.z.entre(1, a[1] + b[1])), "catalogo", cuenta, origen, historia=historia, papel="salida")

    def conectar(self, historia, ultima, origen, destino):
        """La conexión que sigue a la última lectura."""
        z = self.z
        falla = self.falla if historia == "real" and self.rota == "R3" else None
        if falla == "hora":
            siguiente = a_fecha(ultima).replace(minute=0, second=0) + timedelta(hours=1)
            hora = mas(a_texto(siguiente), z.entre(60, 200))
        else:
            hora = mas(ultima, z.entre(1100, 2400) if falla == "plazo" else z.entre(70, 200))
        return self.flujo(hora, origen, destino, z.entre(700000, 4000000), historia=historia, papel="conexión")

    def cadena_cuenta(self, historia, dia, cuenta, origen, destino):
        z = self.z
        falla = self.falla if historia == "real" and self.rota == "R1" else None
        cruza_salida = historia == "real" and self.rota == "R3" and self.falla == "hora"
        t = self.arranque(historia, (40, 44) if cruza_salida else (4, 20))
        n, cada = z.entre(9, 11), (8, 10)
        if falla == "umbral":
            n = z.entre(5, 7)
        elif falla == "plazo":
            n, cada = 6, (75, 95)
        elif falla == "hora":
            n, cada = 8, (20, 30)
            t = t[:14] + "58:%02d" % z.entre(10, 20) + "Z"
        for k in range(n):
            sin = falla == "vacío" and k % 3 != 0
            self.ingreso(t, "catalogo", cuenta, None if sin else origen, "fallo", historia=historia, papel="fallo")
            t = mas(t, z.entre(*cada))
        self.ingreso(t, "catalogo", cuenta, origen, historia=historia, papel="ingreso")
        self.autorizar(historia, dia, cuenta, "catalogo", "exportar", "socios", destino, t)
        t = mas(t, z.entre(130, 400))
        self.poner(t, "base", "catalogo", "exportar", historia, "lectura", actor=EN_BASE[cuenta], objeto="socios",
                   resultado="éxito", origen=origen)
        self.cerrar(historia, self.conectar(historia, t, origen, destino), cuenta, origen)

    def cadena_agente(self, historia, dia, destino):
        z = self.z
        falla = self.falla if historia == "real" and self.rota == "R2" else None
        cruza_salida = historia == "real" and self.rota == "R3" and self.falla == "hora"
        t = self.arranque(historia, (40, 44) if cruza_salida else (4, 20))
        n, cada, origen = z.entre(62, 70), (4, 7), "10.4.1.40"
        if falla == "umbral":
            n = z.entre(34, 50)
        elif falla == "plazo":
            n, cada = z.entre(36, 44), (45, 60)
            t = t[:14] + "0" + t[15:]
        elif falla == "hora":
            n, cada = 44, (7, 7)
            t = t[:14] + "57:%02d" % z.entre(25, 35) + "Z"
        # Los permisos de un agente van en en_nombre_de. La real usa uno que no sirve, o ninguno.
        permiso = self.permiso_parecido if historia == "parecida" else None
        self.autorizar(historia, dia, "asistente-catalogo", "agentes", "leer", "/socios/", destino, t)
        if historia == "real" and falla != "vacío":
            permiso = z.uno(["P-10", self.permiso_cerca])
        self.ingreso(mas(self.al_reloj_de("agentes", t), -z.entre(40, 90)), "catalogo", "asistente-catalogo", origen,
                     historia=historia, papel="ingreso")
        primera = z.entre(100, 700)
        for k in range(n):
            self.lectura(t, f"/socios/{primera + k:04}.txt", permiso, historia=historia, papel="lectura")
            ultima, t = t, mas(t, z.entre(*cada))
        self.cerrar(historia, self.conectar(historia, ultima, origen, destino), "asistente-catalogo", origen)

    def al_reloj_de(self, equipo, hora):
        """De la hora que marca «equipo» a la que marca catalogo."""
        return mas(hora, self.relojes["catalogo"][0] - self.relojes[equipo][0])

    def ruido(self, dia, dia_dudoso):
        z = self.z
        t = self.hora(dia, z.entre(12, 13), z.entre(5, 30), z.entre(0, 59))
        cuenta = z.uno(["rocio", "tomas"])
        for _ in range(z.entre(8, 9)):
            self.ingreso(t, "archivos", cuenta, CASA[cuenta], "fallo", historia="fallos", papel="fallo")
            t = mas(t, z.entre(8, 11))
        self.ingreso(t, "archivos", cuenta, CASA[cuenta], historia="fallos", papel="ingreso")
        t = self.hora(dia_dudoso, z.entre(18, 19), z.entre(5, 30), z.entre(0, 59))
        for _ in range(4):
            e = self.ingreso(t, "archivos", "mostrador", CASA["mostrador"], "fallo", historia="dudosa", papel="fallo")
            repetido = dict(e, hora_llegada=mas(e["hora_llegada"], 420))
            self.eventos.append(repetido)
            t = mas(t, z.entre(9, 14))
        self.ingreso(t, "archivos", "mostrador", CASA["mostrador"], historia="dudosa", papel="ingreso")

    def rutina(self):
        z = self.z
        ocupados = {(self.dia, "catalogo", self.quien), (self.dia_parecido, "catalogo", self.otro)}
        serios = (self.dia, self.dia_parecido)
        for dia in range(7):
            for h in (3, 4):
                t = self.hora(dia, h, z.entre(0, 20), z.entre(0, 59))
                self.ingreso(t, "archivos" if h == 3 else "catalogo", "copias", "10.4.1.30")
                self.flujo(mas(t, 60), "10.4.1.30", "respaldo.example", z.entre(30000000, 50000000))
            if dia == 6:
                continue
            for cuenta in ("irene", "rocio", "tomas", "mostrador"):
                origen = CASA[cuenta]
                t = self.hora(dia, 11, z.entre(30, 59), z.entre(0, 59))
                if z.entre(0, 3) == 0:
                    self.ingreso(mas(t, -20), PUESTO[origen], cuenta, origen, "fallo")
                self.ingreso(t, PUESTO[origen], cuenta, origen)
                self.salida(self.hora(dia, 21, z.entre(0, 50), z.entre(0, 59)), PUESTO[origen], cuenta, origen)
                for _ in range(z.entre(2, 4)):
                    destino = z.uno(["correo.example", "actualizaciones.example"] + ([] if dia in serios else ["noticias.example"]))
                    self.flujo(self.hora(dia, z.entre(12, 20), z.entre(0, 59), z.entre(0, 59)), origen, destino)
                if cuenta == "mostrador":
                    continue
                if (dia, "catalogo", cuenta) not in ocupados:
                    t = self.hora(dia, z.entre(12, 13), z.entre(31, 50), z.entre(0, 59))
                    self.ingreso(t, "catalogo", cuenta, origen)
                    for _ in range(z.entre(1, 4)):
                        t = mas(t, z.entre(60, 400))
                        self.poner(t, "base", "catalogo", "cambiar", actor=EN_BASE[cuenta], objeto=z.uno(["libros", "prestamos"]),
                                   resultado="éxito", origen=origen)
            if (dia, "catalogo", "donaciones") not in ocupados:
                t, origen = self.hora(dia, 15 if dia != self.cambio else 12, z.entre(31, 50), z.entre(0, 59)), self.casa("donaciones", dia)
                if dia == self.cambio:
                    origen = CASA["rocio"]
                self.ingreso(t, "catalogo", "donaciones", origen)
                self.poner(mas(t, z.entre(60, 400)), "base", "catalogo", "cambiar", actor="donaciones", objeto="donaciones",
                           resultado="éxito", origen=origen)
            t = self.hora(dia, 9, z.entre(0, 20), z.entre(0, 59))
            self.ingreso(t, "catalogo", "asistente-catalogo", "10.4.1.40")
            for _ in range(z.entre(9, 15)):
                t = mas(t, z.entre(5, 40))
                self.lectura(t, f"/fichas/{z.entre(1, 900):04}.txt", "P-10")
            self.salida(mas(t, 120), "catalogo", "asistente-catalogo", "10.4.1.40")
            self.flujo(mas(t, 200), "10.4.1.40", "actualizaciones.example")
        t = self.hora(z.entre(0, 5), 10, z.entre(0, 50), 12)
        for k in range(z.entre(1, 2)):
            self.ingreso(mas(t, 15 * k), "archivos", "practicante", "10.4.1.57", "fallo")
        # Una conexión a un destino habitual, desde la misma dirección y el mismo día del problema.
        real = [e for e in self.eventos if e["historia"] == "real"]
        self.origen = [e for e in real if e["papel"] == "conexión"][0]["origen"]
        self.habitual = self.flujo(self.hora(self.dia, 13, z.entre(5, 50), z.entre(0, 59)), self.origen, "correo.example")

    def hueco_y_preguntas(self):
        z = self.z
        dia, cuenta, origen = self.dia, self.quien, self.origen
        fin = int(max(e["hora"] for e in self.eventos if e["historia"] == "real")[11:13])
        d_es, d_en, fecha = DIAS["es"][dia], DIAS["en"][dia], self.hora(dia, 0)[:10]
        largo = z.entre(4, 5)     # termina, como muy tarde, a las 24:00
        if z.entre(0, 1):
            par, desde = ("flujos", PUESTO[origen]), fin + 1
            hueco = (f"Según `flujos`, ¿la dirección {origen} se volvió a conectar con {self.destino} el {d_es} {fecha} entre las {fin + 1}:00 y las 23:59?",
                     f"According to `flujos`, did address {origen} connect to {self.destino} again on {d_en} {fecha} between {fin + 1}:00 and 23:59?")
            otro = "archivos"
        else:
            par, desde = ("ingresos", "archivos"), z.entre(12, 13)
            hueco = (f"Según `ingresos`, ¿la cuenta {cuenta} entró a `archivos` el {d_es} {fecha} entre las 12:00 y las 21:59?",
                     f"According to `ingresos`, did account {cuenta} log in to `archivos` on {d_en} {fecha} between 12:00 and 21:59?")
            otro = "agentes"
        self.hueco = dict(fuente=par[0], equipo=par[1], desde=self.hora(dia, desde), hasta=self.hora(dia, desde + largo))
        h = self.hueco
        self.eventos = [e for e in self.eventos if (e["fuente"], e["equipo"]) != par or not h["desde"] <= e["hora"] < h["hasta"]]
        senales = []
        for fuente, equipo in PARES:
            segundo = z.entre(2, 9)
            for hora in range(168):
                t = self.hora(0, hora, 0, segundo)
                if (fuente, equipo) != par or not h["desde"] <= t < h["hasta"]:
                    senales.append(self.poner(t, fuente, equipo, "señal"))
        # Un lote repetido en la misma fuente: las filas vuelven a ser 168 y las horas no.
        for e in [e for e in senales if (e["fuente"], e["equipo"]) == par and e["hora"] < h["desde"]][-largo - 20:-20]:
            self.eventos.append(dict(e, hora_llegada=mas(e["hora_llegada"], 900)))
        # Y otro que llegó tarde, en una fuente que está completa.
        tarde = z.uno([p for p in PARES if p != par and p[0] in ("flujos", "ingresos")])
        d = z.entre(0, 5)
        for e in self.eventos:
            if (e["fuente"], e["equipo"]) == tarde and self.hora(d, 8) <= e["hora"] < self.hora(d, 14):
                e["hora_llegada"] = mas(self.hora(d, 16, 10), z.entre(0, 40))
        self.tarde = dict(fuente=tarde[0], equipo=tarde[1], desde=self.hora(d, 8), hasta=self.hora(d, 14))
        dia_id = z.uno([0, 5])
        dueno = z.uno(["rocio", "tomas"])
        cierto = (dueno == "rocio") == (dia_id == 5)
        nombre = {"rocio": "Rocío Vera", "tomas": "Tomás Luna"}[dueno]
        self.preguntas = z.mezclar([
            dict(clase="hueco", respuesta="no se puede saber", es=hueco[0], en=hueco[1]),
            dict(clase="nada", respuesta="no",
                 es=f"Según `ingresos`, ¿la cuenta {cuenta} entró a `{otro}` el {d_es} {fecha}, en cualquier momento del día?",
                 en=f"According to `ingresos`, did account {cuenta} log in to `{otro}` on {d_en} {fecha}, at any time that day?"),
            dict(clase="aparece", respuesta="sí",
                 es=f"Según `flujos`, ¿la dirección {origen} se conectó con correo.example el {d_es} {fecha} entre las 13:00 y las 13:59?",
                 en=f"According to `flujos`, did address {origen} connect to correo.example on {d_en} {fecha} between 13:00 and 13:59?"),
            dict(clase="nombre", respuesta="sí" if cierto else "no",
                 es=f"Según `identidades`, ¿la cuenta donaciones era de {nombre} el {DIAS['es'][dia_id]} {self.hora(dia_id, 0)[:10]} a las 15:00?",
                 en=f"According to `identidades`, did account donaciones belong to {nombre} on {DIAS['en'][dia_id]} {self.hora(dia_id, 0)[:10]} at 15:00?")])

    # --- archivos y tablas

    def numerar(self):
        """Escribe la línea original de cada evento, le pone id y marca las repetidas."""
        self.eventos.sort(key=lambda e: (e["hora_llegada"], e["hora"], e["accion"], e["equipo"], e["objeto"] or ""))
        self.archivos, vistos = {}, {}
        for e in self.eventos:
            nombre, linea = renglon(e)
            lista = self.archivos.setdefault(nombre, [])
            lista.append(f"{e['hora_llegada']}|{linea}" if nombre == "ingresos.log" else linea)
            e["id"], e["original"] = f"{nombre}:{len(lista)}", lista[-1]
            clave = tuple(e[c] for c in ("hora", "fuente", "equipo", "actor", "en_nombre_de", "accion", "objeto", "resultado", "origen", "bytes"))
            e["repite"] = vistos.get(clave)
            vistos.setdefault(clave, e["id"])

    def identidades(self):
        cambio = self.hora(self.cambio, 12)
        lista = []
        for cuenta, identidad in NOMBRE.items():
            lista += [(identidad, "ingresos", cuenta, SIEMPRE, None), (identidad, "base", EN_BASE[cuenta], SIEMPRE, None)]
        for fuente in ("ingresos", "base"):
            lista += [("tomas-luna", fuente, "donaciones", SIEMPRE, cambio), ("rocio-vera", fuente, "donaciones", cambio, None)]
        lista += [("mostrador (compartida)", "ingresos", "mostrador", SIEMPRE, None), ("copias", "ingresos", "copias", SIEMPRE, None),
                  ("asistente-catalogo", "ingresos", "asistente-catalogo", SIEMPRE, None),
                  ("asistente-catalogo", "agente", "asistente-catalogo", SIEMPRE, None),
                  ("copias", "flujos", "10.4.1.30", SIEMPRE, None), ("asistente-catalogo", "flujos", "10.4.1.40", SIEMPRE, None)]
        lista += [(p, "flujos", o, SIEMPRE, None) for o, p in PUESTO.items() if p.startswith("puesto")]
        return sorted(lista, key=lambda f: (f[1], f[2], f[3]))

    def base(self, ruta=":memory:"):
        con = apoyo.base_vacia(ruta)
        for e in self.eventos:
            apoyo.agregar(con, e)
        con.executemany("INSERT INTO identidades VALUES (?,?,?,?,?)", self.identidades())
        con.executemany("INSERT INTO esperadas VALUES (?,?)", PARES)
        con.executemany("INSERT INTO destinos VALUES (?,?,?)", self.destinos)
        con.executemany("INSERT INTO permisos VALUES (?,?,?,?,?,?,?,?,?)", sorted(self.permisos, key=lambda p: (p[1], p[0])))
        con.executemany("INSERT INTO relojes VALUES (?,?,?)", [(e, *r) for e, r in sorted(self.relojes.items())])
        con.execute("INSERT INTO periodo VALUES (?,?)", (self.hora(0, 0), self.hora(7, 0)))
        con.commit()
        return con

    def respuesta(self):
        cuentos = {}
        for e in self.eventos:
            if e["historia"] and not e["repite"]:
                cuentos.setdefault(e["historia"], {}).setdefault(e["papel"], []).append(e["id"])
        preguntas = [dict(p, numero=n) for n, p in enumerate(self.preguntas, 1)]
        return dict(numero=self.numero, tipo=self.tipo, regla=self.rota, falla=self.falla, historias=cuentos,
                    permiso=self.permiso_parecido, casi=[self.permiso_cerca, self.casi], hueco=self.hueco, tarde=self.tarde,
                    cuenta=self.quien, origen=self.origen, destino=self.destino, preguntas=preguntas, reglas=self.reglas())

    def reglas(self):
        return dict(reglas.BUENAS, **{self.rota: reglas.romper(self.rota, self.falla)})

    def pruebas_a_la_vista(self):
        """Las pruebas que trae la semana: todas las que pasan con las reglas entregadas."""
        todas = reglas.pruebas()
        pasan = {(r, c) for r, c, espera, salio in apoyo.probar(self.reglas(), todas) if espera == salio}
        return [f for f in todas if (f["regla"], f["caso"]) in pasan]


def renglon(e):
    """El archivo y la línea, como la escribe cada fuente."""
    campos = {k: v for k, v in (("usuario", e["actor"]), ("desde", e["origen"]), ("resultado", e["resultado"])) if v}
    if e["fuente"] == "ingresos":
        return "ingresos.log", " ".join([e["hora"], e["equipo"], e["accion"]] + [f"{k}={v}" for k, v in campos.items()])
    if e["fuente"] == "agente":
        datos = {"hora": e["hora"], "llegada": e["hora_llegada"], "equipo": e["equipo"], "accion": e["accion"], "agente": e["actor"],
                 "permiso": e["en_nombre_de"], "objeto": e["objeto"], "resultado": e["resultado"], "desde": e["origen"]}
        return "agente.jsonl", json.dumps({k: v for k, v in datos.items() if v}, ensure_ascii=False)
    papel = io.StringIO()
    if e["fuente"] == "base":
        celdas = [e["hora"], e["hora_llegada"], e["equipo"], e["accion"], e["actor"], e["objeto"], e["resultado"], e["origen"]]
    else:
        celdas = [e["hora"], e["hora_llegada"], e["equipo"], e["accion"], e["origen"], e["objeto"], e["bytes"]]
    csv.writer(papel, lineterminator="").writerow(celdas)
    return e["fuente"] + ".csv", papel.getvalue()


def escribir(numero, carpeta):
    semana = Semana(numero)
    shutil.copytree(apoyo.LAB / "inicial", carpeta)
    (carpeta / "registros").mkdir()
    for nombre, lineas in semana.archivos.items():
        (carpeta / "registros" / nombre).write_text("\n".join(lineas) + "\n", encoding="utf-8")
    semana.base(carpeta / "semana.db").close()
    (carpeta / "reglas").mkdir()
    for regla, sql in semana.reglas().items():
        (carpeta / "reglas" / f"{regla}.sql").write_text(sql, encoding="utf-8")
    with open(carpeta / "pruebas.csv", "w", encoding="utf-8", newline="") as archivo:
        hoja = csv.DictWriter(archivo, reglas.COLUMNAS, lineterminator="\n")
        hoja.writeheader()
        hoja.writerows(semana.pruebas_a_la_vista())
    apoyo.guardar_respuesta(semana.respuesta(), carpeta / "respuesta.guardada")
    return semana


def main():
    try:
        numero = int(sys.argv[1]) if len(sys.argv) > 1 else 15
        if not 1 <= numero <= 999999:
            raise ValueError
    except ValueError:
        sys.exit("El número va de 1 a 999999. Por ejemplo: bash preparar.sh 15")
    if apoyo.TRABAJO.exists():
        sys.exit("Ya hay una carpeta trabajo/. Para armar otra semana, cambiale el nombre: mv trabajo semana-anterior")
    semana = escribir(numero, apoyo.TRABAJO)
    print(f"Lista la semana número {numero}: del {semana.hora(0, 0)[:10]} al {semana.hora(6, 0)[:10]}, en UTC.")
    print("Está todo en trabajo/. La respuesta quedó guardada aparte, y no se muestra hasta que la pidas.")


if __name__ == "__main__":
    main()
