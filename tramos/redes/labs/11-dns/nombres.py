#!/usr/bin/env python3
"""Resuelve nombres recorriendo zonas de prueba escritas en texto.

No abre conexiones ni le pregunta nada al DNS de tu computadora: solo lee
archivos. El reloj es simulado: las horas son las que dice el guion.

    nombres.py preguntar RED SERVIDOR NOMBRE TIPO   una consulta a un solo servidor
    nombres.py resolver  RED NOMBRE TIPO            el recorrido, con la caché vacía
    nombres.py reloj     RED GUION                  varias consultas, cambios y memorias
    nombres.py plan      GUION                      revisa el plan de la mudanza
    nombres.py preparar                             arma una ronda en trabajo/
    nombres.py comprobar                            revisa la ronda y el plan de trabajo/
"""
import ipaddress
import pathlib
import random
import re
import sys

TRABAJO = pathlib.Path("trabajo")
TIPOS = {"A": 4, "AAAA": 6, "NS": 0}
PROFUNDIDAD = 8

# La mudanza de la parte 5. El plan solo trae las líneas «cambia».
NOMBRE_PLAN = "turnos.bicis.test."
VIEJA, NUEVA = "203.0.113.20", "203.0.113.80"
INICIO, LISTA, APAGADO, TTL_PLAN = 9 * 3600, 17 * 3600, 18 * 3600, 14400


class Error(Exception):
    pass


def nombre(texto):
    """Un nombre completo, en minúsculas y con el punto final de la raíz."""
    limpio = texto.lower().rstrip(".") + "."
    if limpio != "." and not re.fullmatch(r"([a-z0-9]([a-z0-9-]*[a-z0-9])?\.)+", limpio):
        raise ValueError(f"{texto!r} no es un nombre")
    return limpio


def dentro(hijo, zona):
    """¿El nombre es esa zona o está debajo de ella?"""
    return zona == "." or hijo == zona or hijo.endswith("." + zona)


def largo(zona):
    return 0 if zona == "." else zona.count(".")


def segundos(texto):
    partes = re.fullmatch(r"(\d\d):(\d\d):(\d\d)", texto)
    if not partes or int(partes[1]) > 23 or int(partes[2]) > 59 or int(partes[3]) > 59:
        raise ValueError(f"{texto!r} no es una hora como 10:05:00")
    return int(partes[1]) * 3600 + int(partes[2]) * 60 + int(partes[3])


def hora(total):
    dia = " del día siguiente" if total >= 86400 else ""
    total %= 86400
    return f"{total // 3600:02}:{total // 60 % 60:02}:{total % 60:02}{dia}"


def valor(tipo, texto):
    if tipo == "NS":
        return nombre(texto)
    if tipo not in TIPOS:
        raise ValueError(f"el tipo {tipo!r} no está en este programa: usá {', '.join(TIPOS)}")
    direccion = ipaddress.ip_address(texto)
    if direccion.version != TIPOS[tipo]:
        raise ValueError(f"{texto} no va en un registro {tipo}")
    return str(direccion)


class Zona:
    def __init__(self, raiz, negativo):
        self.nombre, self.negativo, self.registros = raiz, negativo, {}

    def agregar(self, quien, ttl, tipo, dato):
        if not dentro(quien, self.nombre):
            raise ValueError(f"{quien} no está en la zona {self.nombre}")
        anterior = self.registros.get((quien, tipo))
        if anterior and anterior[0] != ttl:
            raise ValueError(f"los registros {tipo} de {quien} tienen que llevar el mismo TTL")
        self.registros.setdefault((quien, tipo), (ttl, []))[1].append(dato)


class Servidor:
    def __init__(self, etiqueta, direccion):
        self.etiqueta, self.direccion, self.zonas, self.callado = etiqueta, direccion, [], False

    def contestar(self, quien, tipo):
        """Lo que contesta con sus zonas, sin preguntarle a nadie más."""
        propias = [z for z in self.zonas if dentro(quien, z.nombre)]
        if not propias:
            return {"clase": "RECHAZO"}
        zona = max(propias, key=lambda z: largo(z.nombre))
        # Un NS debajo del comienzo de la zona marca que eso lo atiende otro.
        cortes = [n for n, t in zona.registros if t == "NS" and n != zona.nombre and dentro(quien, n)]
        if cortes:
            corte = min(cortes, key=largo)
            ttl, servidores = zona.registros[corte, "NS"]
            ayuda = {}
            for s in servidores:
                if (s, "A") in zona.registros:
                    ttl_a, direcciones = zona.registros[s, "A"]
                    ttl, ayuda[s] = min(ttl, ttl_a), direcciones
            return {"clase": "DERIVA", "zona": corte, "servidores": list(servidores), "ayuda": ayuda, "ttl": ttl}
        if (quien, tipo) in zona.registros:
            ttl, valores = zona.registros[quien, tipo]
            return {"clase": "RESPUESTA", "valores": list(valores), "ttl": ttl}
        existe = any(dentro(n, quien) for n, _ in zona.registros)
        return {"clase": "NODATA" if existe else "NXDOMAIN", "ttl": zona.negativo}


class Red:
    def __init__(self):
        self.servidores, self.raices = [], []

    def buscar(self, texto):
        for s in self.servidores:
            if texto in (s.etiqueta, s.direccion):
                return s
        raise ValueError(f"no hay un servidor {texto!r}; están: {', '.join(s.etiqueta for s in self.servidores)}")

    def en(self, direccion):
        return next((s for s in self.servidores if s.direccion == direccion), None)


def leer_red(ruta):
    red, servidor, zona = Red(), None, None
    for numero, linea in enumerate(pathlib.Path(ruta).read_text("utf-8").splitlines(), 1):
        p = linea.split("#")[0].split()
        if not p:
            continue
        try:
            if p[0] == "raíz" and len(p) == 2:
                red.raices.append(valor("A", p[1]))
            elif p[0] == "servidor" and len(p) == 3:
                servidor, zona = Servidor(p[1], valor("A", p[2])), None
                red.servidores.append(servidor)
            elif p[0] == "zona" and len(p) == 6 and p[2] == "soa" and p[4] == "minimum" and servidor:
                # El TTL de un «no» es el menor de los dos números del SOA.
                zona = Zona(nombre(p[1]), min(int(p[3]), int(p[5])))
                servidor.zonas.append(zona)
            elif len(p) == 4 and p[1].isdigit() and zona:
                zona.agregar(nombre(p[0]), int(p[1]), p[2].upper(), valor(p[2].upper(), p[3]))
            else:
                raise ValueError("no se entiende")
        except ValueError as error:
            raise Error(f"{ruta}, línea {numero}: {linea.strip()!r}: {error}") from None
    if not red.raices or not red.servidores:
        raise Error(f"{ruta}: hace falta una línea «raíz» y al menos un servidor")
    return red


class Resolver:
    """Busca la respuesta por otro y guarda lo que aprende hasta que vence."""

    def __init__(self, red):
        self.red, self.respuestas, self.negativas, self.derivaciones = red, {}, {}, {}

    def guardado(self, quien, tipo, ahora):
        for tabla, clave in ((self.respuestas, (quien, tipo)), (self.negativas, (quien, "")), (self.negativas, (quien, tipo))):
            if clave in tabla and ahora < tabla[clave]["vence"]:
                return tabla[clave]
        return None

    def servidores_para(self, quien, ahora):
        """La derivación guardada más cercana al nombre o, si no hay, la raíz."""
        vigentes = [z for z, d in self.derivaciones.items() if dentro(quien, z) and ahora < d["vence"]]
        if not vigentes:
            return ".", {"servidores": ["la raíz"], "ayuda": {"la raíz": self.red.raices}}
        zona = max(vigentes, key=largo)
        return zona, self.derivaciones[zona]

    def resolver(self, quien, tipo, ahora, pasos, margen="   ", en_curso=()):
        recordado = self.guardado(quien, tipo, ahora)
        if recordado:
            pasos.append(f"{margen}está en la caché: no le pregunta a nadie")
            return {**recordado, "de": "caché"}
        falla = {"clase": "SERVFAIL"}
        if (quien, tipo) in en_curso or len(en_curso) >= PROFUNDIDAD:
            pasos.append(f"{margen}para saber {quien} {tipo} hace falta saber {quien} {tipo}: no hay por dónde empezar")
            return falla
        en_curso = (*en_curso, (quien, tipo))
        zona, derivacion = self.servidores_para(quien, ahora)
        if zona != ".":
            pasos.append(f"{margen}recuerda quién atiende {zona}: empieza ahí")
        while True:
            dicho = self.consultar(zona, derivacion, quien, tipo, ahora, pasos, margen, en_curso)
            if dicho is None:
                return falla
            if dicho["clase"] != "DERIVA":
                dicho = {**dicho, "vence": ahora + dicho["ttl"], "de": "servidor"}
                if dicho["clase"] == "RESPUESTA":
                    self.respuestas[quien, tipo] = dicho
                else:  # NXDOMAIN vale para todo el nombre; NODATA, para ese tipo.
                    self.negativas[quien, "" if dicho["clase"] == "NXDOMAIN" else tipo] = dicho
                return dicho
            if largo(dicho["zona"]) <= largo(zona):
                pasos.append(f"{margen}la derivación no acerca al nombre: la descarta")
                return falla
            zona = dicho["zona"]
            derivacion = {**dicho, "vence": ahora + dicho["ttl"]}
            self.derivaciones[zona] = derivacion

    def consultar(self, zona, derivacion, quien, tipo, ahora, pasos, margen, en_curso):
        """Prueba los servidores de la zona, de a uno, hasta que uno conteste."""
        for s in derivacion["servidores"]:
            direcciones = derivacion["ayuda"].get(s)
            if not direcciones and dentro(s, zona):
                pasos.append(f"{margen}{s} está adentro de {zona} y la derivación no trajo su dirección: no se puede llegar")
                continue
            if not direcciones:
                pasos.append(f"{margen}falta la dirección de {s}: la busca aparte")
                otra = self.resolver(s, "A", ahora, pasos, margen + "   ", en_curso)
                if otra["clase"] != "RESPUESTA":
                    pasos.append(f"{margen}no consiguió la dirección de {s}")
                    continue
                direcciones = otra["valores"]
            for direccion in direcciones:
                servidor = self.red.en(direccion)
                if servidor is None or servidor.callado:
                    pasos.append(f"{margen}{direccion}: no contesta")
                    continue
                dicho = servidor.contestar(quien, tipo)
                pasos.append(f"{margen}{servidor.etiqueta} ({direccion}): {describir(dicho)}")
                if dicho["clase"] != "RECHAZO":
                    return dicho
        return None


def describir(dicho):
    if dicho["clase"] == "RESPUESTA":
        return f"{', '.join(dicho['valores'])}, TTL {dicho['ttl']}"
    if dicho["clase"] == "DERIVA":
        ayuda = "; ".join(f"{s} está en {', '.join(d)}" for s, d in dicho["ayuda"].items()) or "sin direcciones de ayuda"
        return f"no lo sé, preguntale a {', '.join(dicho['servidores'])}, que atiende {dicho['zona']} ({ayuda})"
    if dicho["clase"] == "RECHAZO":
        return "rechaza la consulta: no atiende ninguna zona con ese nombre"
    que = "el nombre no existe" if dicho["clase"] == "NXDOMAIN" else "el nombre existe, sin registros de ese tipo"
    return f"{dicho['clase']}: {que}, TTL {dicho['ttl']}"


def resumir(dicho, ahora=None):
    if dicho["clase"] == "SERVFAIL":
        return "SERVFAIL: el resolver no consiguió una respuesta"
    texto = ", ".join(dicho["valores"]) if dicho["clase"] == "RESPUESTA" else dicho["clase"]
    if ahora is None:
        return f"{texto} (lo puede guardar {dicho['ttl']} s)"
    return f"{texto} ({'le quedan' if dicho['de'] == 'caché' else 'lo guarda'} {dicho['vence'] - ahora} s, hasta las {hora(dicho['vence'])})"


def leer_guion(ruta):
    """Una lista de sucesos: (segundos, verbo, datos, marca)."""
    sucesos = []
    for numero, linea in enumerate(pathlib.Path(ruta).read_text("utf-8").splitlines(), 1):
        texto, _, marca = linea.partition("#")
        p = texto.split()
        if not p:
            continue
        try:
            cuando = segundos(p[0])
            if sucesos and cuando < sucesos[-1][0]:
                raise ValueError("está antes que la línea anterior")
            if len(p) == 5 and p[2] == "pregunta":
                tipo = p[4].upper()
                if tipo not in TIPOS:
                    raise ValueError(f"el tipo {tipo!r} no está en este programa: usá {', '.join(TIPOS)}")
                datos = (p[1], nombre(p[3]), tipo)
            elif p[1:2] == ["cambia"] and len(p) == 7 and p[4].isdigit():
                datos = (p[2], nombre(p[3]), int(p[4]), p[5].upper(), valor(p[5].upper(), p[6]))
            elif p[1:2] == ["borra"] and len(p) == 5:
                datos = (p[2], nombre(p[3]), p[4].upper())
            elif p[1:2] in (["calla"], ["contesta"]) and len(p) == 3:
                datos = (p[2],)
            else:
                raise ValueError("no se entiende")
        except ValueError as error:
            raise Error(f"{ruta}, línea {numero}: {linea.strip()!r}: {error}") from None
        sucesos.append((cuando, "pregunta" if len(p) == 5 and p[2] == "pregunta" else p[1], datos, marca.strip()))
    return sucesos


def cambiar(red, verbo, datos):
    servidor = red.buscar(datos[0])
    if verbo in ("calla", "contesta"):
        servidor.callado = verbo == "calla"
        return
    quien, tipo = datos[1], datos[2] if verbo == "borra" else datos[3]
    zonas = [z for z in servidor.zonas if dentro(quien, z.nombre)]
    if not zonas:
        raise ValueError(f"{datos[0]} no atiende {quien}")
    zona = max(zonas, key=lambda z: largo(z.nombre))
    anterior = zona.registros.pop((quien, tipo), None)
    if verbo == "borra" and anterior is None:
        raise ValueError(f"no había un registro {tipo} de {quien}")
    if verbo == "cambia":
        zona.agregar(quien, datos[2], tipo, datos[4])


def correr(red, sucesos):
    """Corre el guion. Cada nombre de resolver tiene su propia caché."""
    memorias = {}
    for cuando, verbo, datos, marca in sucesos:
        pasos, dicho = [], None
        if verbo == "pregunta":
            resolver = memorias.setdefault(datos[0], Resolver(red))
            dicho = resolver.resolver(datos[1], datos[2], cuando, pasos)
        else:
            try:
                cambiar(red, verbo, datos)
            except ValueError as error:
                raise Error(f"{hora(cuando)} {verbo}: {error}") from None
        yield cuando, verbo, datos, marca, pasos, dicho


def orden_preguntar(ruta, servidor, quien, tipo):
    red, tipo = leer_red(ruta), tipo.upper()
    destino, buscado = red.buscar(servidor), nombre(quien)
    if tipo not in TIPOS:
        raise ValueError(f"el tipo {tipo!r} no está en este programa: usá {', '.join(TIPOS)}")
    print(f"{destino.etiqueta} ({destino.direccion}): {describir(destino.contestar(buscado, tipo))}")


def orden_resolver(ruta, quien, tipo):
    red, tipo, pasos = leer_red(ruta), tipo.upper(), []
    if tipo not in TIPOS:
        raise ValueError(f"el tipo {tipo!r} no está en este programa: usá {', '.join(TIPOS)}")
    dicho = Resolver(red).resolver(nombre(quien), tipo, 0, pasos)
    print("\n".join(pasos))
    print(resumir(dicho))


def orden_reloj(ruta, guion):
    for cuando, verbo, datos, _, pasos, dicho in correr(leer_red(ruta), leer_guion(guion)):
        if dicho is None:
            print(f"{hora(cuando)}  -- {verbo} {' '.join(str(d) for d in datos)}")
            continue
        print(f"{hora(cuando)}  {datos[0]} pregunta {datos[1]} {datos[2]}")
        print("\n".join(pasos))
        print("   =>", resumir(dicho, cuando))


def orden_plan(guion):
    """Busca el peor caso: alguien que pregunta justo antes de cada cambio."""
    versiones = [(0, TTL_PLAN, VIEJA)]
    fallas = []
    for cuando, verbo, datos, _ in leer_guion(guion):
        if verbo != "cambia" or datos[:2] != ("ns-bicis", NOMBRE_PLAN) or datos[3] != "A" or datos[4] not in (VIEJA, NUEVA):
            raise Error(f"en el plan van solo líneas como «12:00:00 cambia ns-bicis turnos.bicis.test 600 A {VIEJA}»")
        if cuando < INICIO:
            fallas.append(f"{hora(cuando)}: el trabajo empieza a las {hora(INICIO)}")
        versiones.append((cuando, datos[2], datos[4]))
    if len(versiones) == 1:
        print("El plan está vacío: faltan las líneas «cambia».")
        return 1
    for (desde, ttl, direccion), (hasta, _, _) in zip(versiones, versiones[1:]):
        if desde < hasta and direccion == VIEJA and hasta + ttl > APAGADO:
            fallas.append(f"quien pregunta justo antes de las {hora(hasta)} guarda {VIEJA} hasta las {hora(hasta + ttl)}, "
                          f"y ese servidor se apaga a las {hora(APAGADO)}")
    for desde, _, direccion in versiones[1:]:
        if direccion == NUEVA and desde < LISTA:
            fallas.append(f"{hora(desde)}: la dirección nueva todavía no atiende; empieza a las {hora(LISTA)}")
    if versiones[-1][2] != NUEVA:
        fallas.append("el plan termina sin pasar a la dirección nueva")
    elif versiones[-1][1] != TTL_PLAN:
        fallas.append(f"al final el TTL tiene que volver a {TTL_PLAN}")
    for falla in fallas:
        print("revisalo:", falla)
    if not fallas:
        print("El plan cierra, para los resolvers que respetan el TTL.")
    return 1 if fallas else 0


def sortear(azar):
    """Una red y un guion con ocho preguntas marcadas p1 a p8."""
    ttl = azar.choice((120, 180, 240, 300, 420))
    soa, minimum = azar.sample((60, 90, 150, 200, 280, 400, 600), 2)
    negativo = min(soa, minimum)
    vieja, nueva, ficha = (f"203.0.113.{n}" for n in azar.sample(range(60, 250), 3))
    red = f"""# Caso ficticio, armado al azar.
raíz 192.0.2.53
servidor ns-raiz 192.0.2.53
  zona . soa 3600 minimum 900
  test. 86400 NS ns.test.
  ns.test. 86400 A 198.51.100.53
servidor ns-test 198.51.100.53
  zona test. soa 3600 minimum 900
  ronda.test. 86400 NS ns.ronda.test.
  ns.ronda.test. 86400 A 203.0.113.53
servidor ns-ronda 203.0.113.53
  zona ronda.test. soa {soa} minimum {minimum}
  ronda.test. 86400 NS ns.ronda.test.
  ns.ronda.test. 86400 A 203.0.113.53
  caja.ronda.test. {ttl} A {vieja}
"""

    def cerca(pedido, dura):
        """Un momento cercano al vencimiento, antes o después."""
        return pedido + dura + azar.choice((-1, 1)) * azar.randint(8, 35)

    base = azar.randint(8, 19) * 3600 + azar.randint(0, 50) * 60
    cambio, alta = azar.randint(20, 50), azar.randint(20, 50)
    t_casa = cambio + azar.randint(5, 40)
    calla = ttl + azar.randint(45, 110)
    lineas = [
        (0, "oficina pregunta caja.ronda.test A"),
        (3, "casa pregunta ficha.ronda.test A"),
        (cambio, f"cambia ns-ronda caja.ronda.test {ttl} A {nueva}"),
        (alta, f"cambia ns-ronda ficha.ronda.test {ttl} A {ficha}"),
        (t_casa, "casa pregunta caja.ronda.test A", 1),
        (cerca(0, ttl), "oficina pregunta caja.ronda.test A", 1),
        (cerca(3, negativo), "casa pregunta ficha.ronda.test A", 1),
        (azar.randint(60, 100), "oficina pregunta caja.ronda.test A", 1),
        (azar.randint(105, 140), "casa pregunta caja.ronda.test AAAA", 1),
        (calla, "calla ns-ronda"),
        (calla + azar.randint(5, 40), "oficina pregunta caja.ronda.test A", 1),
        (calla + azar.randint(5, 40), "casa pregunta ficha.ronda.test A", 1),
        (calla + azar.randint(41, 80), "casa pregunta nueva.ronda.test A", 1),
    ]
    lineas.sort(key=lambda linea: linea[0])
    guion, cuenta = ["# Al final de cada consulta que tenés que predecir está su marca, de p1 a p8."], 0
    for cuando, texto, *marcada in lineas:
        cuenta += len(marcada)
        guion.append(f"{hora(base + cuando)} {texto}" + (f"   # p{cuenta}" if marcada else ""))
    return red, "\n".join(guion) + "\n"


def esperadas(red, guion):
    """Qué contesta el resolver en cada consulta marcada."""
    salida = {}
    for _, _, _, marca, _, dicho in correr(leer_red(red), leer_guion(guion)):
        if dicho and re.fullmatch(r"p\d", marca):
            salida[marca] = dicho["valores"][0] if dicho["clase"] == "RESPUESTA" else dicho["clase"]
    return salida


def orden_preparar():
    if TRABAJO.is_symlink() or TRABAJO.exists():
        raise Error("ya hay una carpeta trabajo/: guardala con otro nombre o borrala")
    azar = random.Random()
    TRABAJO.mkdir()
    red, guion = sortear(azar)
    (TRABAJO / "red.txt").write_text(red, "utf-8")
    (TRABAJO / "guion.txt").write_text(guion, "utf-8")
    (TRABAJO / "respuestas.txt").write_text(
        "# Al lado de cada marca: una dirección, NXDOMAIN, NODATA o SERVFAIL.\n"
        + "".join(f"p{n} = \n" for n in range(1, 9)), "utf-8")
    (TRABAJO / "plan.txt").write_text(
        "# El plan de la parte 5: una línea «cambia» por cada cambio, en orden de hora.\n"
        "# HORA cambia ns-bicis turnos.bicis.test TTL A DIRECCIÓN\n", "utf-8")
    print("Listo: leé trabajo/red.txt y trabajo/guion.txt, y completá trabajo/respuestas.txt a mano.")


def leer_respuesta(texto):
    limpio = texto.upper().replace(" ", "")
    return limpio if limpio in ("NXDOMAIN", "NODATA", "SERVFAIL") else valor("A", texto)


def orden_comprobar():
    buenas = esperadas(TRABAJO / "red.txt", TRABAJO / "guion.txt")
    dadas = {}
    for linea in (TRABAJO / "respuestas.txt").read_text("utf-8").splitlines():
        marca, igual, respuesta = (parte.strip() for parte in linea.partition("="))
        if igual and marca in buenas:
            dadas[marca] = respuesta
    bien = 0
    for marca, buena in buenas.items():
        if not dadas.get(marca):
            print(f"{marca}: sin contestar")
            continue
        try:
            igual = leer_respuesta(dadas[marca]) == buena
        except ValueError:
            print(f"{marca}: no se entiende {dadas[marca]!r}; va una dirección, NXDOMAIN, NODATA o SERVFAIL")
            continue
        bien += igual
        print(f"{marca}: " + ("bien" if igual else "revisala; ¿qué tenía guardado ese resolver, y hasta qué hora?"))
    print(f"ronda: {bien} de {len(buenas)}")
    print("plan de la parte 5:")
    falta_plan = orden_plan(TRABAJO / "plan.txt")
    return 0 if len(buenas) == 8 == bien and not falta_plan else 1


ORDENES = {"preguntar": (orden_preguntar, 4), "resolver": (orden_resolver, 3), "reloj": (orden_reloj, 2),
           "plan": (orden_plan, 1), "preparar": (orden_preparar, 0), "comprobar": (orden_comprobar, 0)}


def principal(argumentos):
    funcion, cantidad = ORDENES.get(argumentos[0] if argumentos else "", (None, 0))
    if funcion is None or len(argumentos) - 1 != cantidad:
        print(__doc__, file=sys.stderr)
        return 2
    try:
        return funcion(*argumentos[1:]) or 0
    except (Error, ValueError, OSError) as error:
        print(f"nombres.py: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(principal(sys.argv[1:]))
