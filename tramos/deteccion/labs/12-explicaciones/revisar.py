"""Revisa la investigación de trabajo/alerta-N. Uso: python3 revisar.py 1|2|3|todo CARPETA

No compara tus consultas con un modelo. Una búsqueda sin resultados se repite sobre los registros y sobre copias en
memoria a las que se les agrega justo lo que tendría que haber encontrado: si no lo encuentra, su cero no vale.
"""
import csv
import io
import re
import sqlite3
import sys
import unicodedata
from datetime import datetime, timedelta
from pathlib import Path

import consultas
from consultas import Falta

AGENTE, SU_DIRECCION = "asistente-catalogo", "10.4.1.40"
NOMBRES = {"E1": "una tarea nueva autorizada", "E2": "un texto ajeno que le dio la orden",
           "E3": "otra persona usa su cuenta desde otro equipo", "E4": "la regla está equivocada"}
SALIDAS = {"problema real": "problema real", "real problem": "problema real",
           "actividad permitida": "actividad permitida", "allowed activity": "actividad permitida", "permitted activity": "actividad permitida",
           "regla equivocada": "regla equivocada", "wrong rule": "regla equivocada",
           "no se puede determinar": "no se puede determinar", "cannot be determined": "no se puede determinar"}
EVENTO = r"(?:permisos|agente|lecturas|ingresos)\.log:\d+"
ALERTA = {"1": "AL-31", "2": "AL-34"}


def plano(texto):
    """Minúsculas, sin acentos, comillas ni punto final."""
    texto = unicodedata.normalize("NFD", texto.lower())
    texto = "".join(c for c in texto if unicodedata.category(c) != "Mn")
    return re.sub(r"\s+", " ", re.sub(r"[«»\"'`“”.]", " ", texto)).strip()


def a_hora(texto):
    return datetime.strptime(texto, "%Y-%m-%dT%H:%M:%SZ")


def de_hora(momento):
    return momento.strftime("%Y-%m-%dT%H:%M:%SZ")


def en_punto(momento):
    return momento.replace(minute=0, second=0)


def copia(ruta):
    """Los registros en memoria: lo que se agregue acá no toca el archivo."""
    con, origen = sqlite3.connect(":memory:"), consultas.abrir(ruta)
    origen.backup(con)
    origen.close()
    return con


class Caso:
    """Lo que dicen los registros sobre una alerta, calculado de la base y no del programa que la armó."""

    def __init__(self, ruta, alerta=None):
        self.con = copia(ruta)
        self.con.row_factory = sqlite3.Row
        fila = self.con.execute("SELECT * FROM alertas" + (" WHERE id = ?" if alerta else ""), [alerta] if alerta else []).fetchone()
        self.alerta, aviso = fila["id"], a_hora(fila["hora"])
        self.eventos = {e["id"]: e for e in self.con.execute("SELECT * FROM eventos")}
        suyas = self.buscar("lecturas", "leer", aviso - timedelta(hours=1), aviso, actor=AGENTE)
        cuantas = {}
        for e in suyas:
            carpeta = "/" + e["objeto"].split("/")[1] + "/"
            cuantas[carpeta] = cuantas.get(carpeta, 0) + 1
        self.carpeta = max(cuantas, key=cuantas.get)
        self.lecturas = [e for e in suyas if e["objeto"].startswith(self.carpeta)]
        self.inicio, self.fin = a_hora(self.lecturas[0]["hora"]), a_hora(self.lecturas[-1]["hora"])
        inicio = self.inicio
        self.ajenas = [e["id"] for e in self.lecturas if e["origen"] != SU_DIRECCION]
        self.repetidas = [e["id"] for e in self.lecturas if e["repite"]]
        self.distintos = len({e["objeto"] for e in self.lecturas})
        self.previas = [e["id"] for e in self.buscar("lecturas", "leer", inicio - timedelta(days=7), inicio - timedelta(seconds=1), actor=AGENTE)
                        if e["objeto"].startswith(self.carpeta)]
        self.pedidos = [e["id"] for e in self.buscar("agente", "leer", inicio - timedelta(minutes=2), self.fin, objeto=self.carpeta)]
        sesiones = self.buscar("agente", "empezar", inicio - timedelta(hours=1), inicio)
        self.sesion = a_hora(sesiones[-1]["hora"]) if sesiones and self.pedidos else inicio - timedelta(hours=1)
        self.textos = [e["id"] for e in self.buscar("agente", "leer", self.sesion, inicio) if e["objeto"].startswith("/recibidos/")]
        self.permisos = []
        for e in self.buscar("permisos", "conceder", inicio - timedelta(hours=24), inicio, objeto=self.carpeta):
            if a_hora(re.search(r"hasta=(\S+)", e["original"])[1]) > self.fin:
                self.permisos.append(e["id"])
        self.hueco = self.senales("permisos", {"agentes"}, en_punto(inicio - timedelta(hours=24)), en_punto(inicio) + timedelta(hours=1))
        self.hueco = self.hueco[0] < self.hueco[1]
        self.decidir()

    def buscar(self, fuente, accion, desde, hasta, **otros):
        condiciones = "".join(f" AND {c} = ?" for c in otros)
        return self.con.execute(f"SELECT * FROM eventos WHERE fuente = ? AND accion = ? AND hora >= ? AND hora <= ?{condiciones} ORDER BY hora, rowid",
                                [fuente, accion, de_hora(desde), de_hora(hasta), *otros.values()]).fetchall()

    def senales(self, fuente, equipos, desde, hasta):
        """Cuántas señales hay y cuántas tendría que haber entre dos horas en punto."""
        hay = sum(len({f[0][:13] for f in self.con.execute(
            "SELECT hora FROM eventos WHERE fuente = ? AND equipo = ? AND accion = 'señal' AND hora >= ? AND hora < ?",
            (fuente, equipo, de_hora(desde), de_hora(hasta)))}) for equipo in equipos)
        return hay, int((hasta - desde).total_seconds() // 3600) * len(equipos)

    def decidir(self):
        """La salida, qué explicación queda, cuáles caen y con qué se cita."""
        if self.distintos < 100 or self.previas:
            self.salida, self.queda, self.caen, self.clave = "regla equivocada", "E4", {"E2", "E3"}, self.repetidas + self.previas
        elif self.ajenas:
            self.salida, self.queda, self.caen, self.clave = "problema real", "E3", {"E1", "E2", "E4"}, self.ajenas
        elif self.permisos:
            self.salida, self.queda, self.caen, self.clave = "actividad permitida", "E1", {"E2", "E3", "E4"}, self.permisos
        elif self.hueco:
            self.salida, self.queda, self.caen, self.clave = "no se puede determinar", "E1", {"E2", "E3", "E4"}, []
        else:
            self.salida, self.queda, self.caen, self.clave = "problema real", "E2", {"E1", "E3", "E4"}, self.textos + self.pedidos

    def fila(self, momento, fuente, accion, objeto, **otros):
        equipo = "archivos" if fuente == "lecturas" else "agentes"
        base = dict(hora=de_hora(momento), hora_llegada=de_hora(momento + timedelta(seconds=4)), fuente=fuente, equipo=equipo, actor=AGENTE,
                    en_nombre_de=None if fuente == "lecturas" else "P-99", accion=accion, objeto=objeto, resultado="éxito",
                    origen=SU_DIRECCION if fuente == "lecturas" else None, original=f"{de_hora(momento)} {equipo} {accion} objeto={objeto}", repite=None)
        return {**base, **otros}

    def pruebas(self, explicacion):
        """Lo que hay que mostrar para descartarla. Cada parte se cubre con un evento o con búsquedas sin resultados.

        Una búsqueda: (qué mira, fuentes que sirven, desde, hasta, [(qué se agregó, filas)]).
        """
        t, minuto, h = self.inicio, timedelta(minutes=1), timedelta(hours=1)
        archivo = self.lecturas[0]["objeto"]

        def permiso(antes, quien):
            hasta = de_hora(t + 2 * h)
            f = self.fila(t - antes, "permisos", "conceder", self.carpeta, actor=quien)
            return f"un permiso para {self.carpeta} concedido el {f['hora']}", [{**f, "original": f["original"] + f' hasta={hasta} pedido="otra tarea"'}]

        def texto(momento):
            nombre = "/recibidos/donacion-7.txt"
            return (f"un texto de /recibidos/ que el agente leyó a las {de_hora(momento)}",
                    [self.fila(momento, "agente", "leer", nombre), self.fila(momento, "lecturas", "leer", nombre)])

        def lectura(que, momento, **otros):
            return f"{que} ({de_hora(momento)})", [self.fila(momento, "lecturas", "leer", archivo, **otros)]

        segundos = (self.fin - t).total_seconds()
        sin_permiso = ("bus", "un permiso para esa carpeta en las 24 horas anteriores", {"permisos"}, t - 24 * h, t,
                       [permiso(23 * h + 50 * minuto, "tomas"), permiso(7 * h, "irene"), permiso(minuto, "rocio")])
        sin_texto = ("bus", "un texto ajeno leído en la misma sesión, antes de las lecturas", {"agente", "lecturas"}, self.sesion, t,
                     [texto(self.sesion + timedelta(seconds=1)), texto(self.sesion + (t - self.sesion) * 0.6)])
        sin_programa = ("bus", "que el programa del agente haya pedido esas lecturas", {"agente"}, t - timedelta(seconds=1), t,
                        [("el pedido del programa de leer esa carpeta", [self.fila(t - timedelta(seconds=1), "agente", "leer", self.carpeta)])])
        sin_otra_direccion = ("bus", "lecturas con esa cuenta desde otra dirección", {"lecturas"}, t, self.fin,
                              [lectura(f"una lectura con esa cuenta desde {d}", t + timedelta(seconds=segundos * p), origen=d)
                               for d, p in (("10.4.1.22", 0.1), ("10.4.1.21", 0.5), ("10.4.1.30", 0.9))])
        sin_repetidas = ("bus", "líneas repetidas entre las lecturas", {"lecturas"}, t, self.fin,
                         [("una línea repetida de una de las lecturas",
                           [{**dict(e), "repite": e["id"], "hora_llegada": de_hora(a_hora(e["hora"]) + 5 * minuto)}])
                          for e in (self.lecturas[3], self.lecturas[-3])])
        sin_previas = ("bus", "lecturas de esa carpeta en los siete días anteriores", {"lecturas"}, t - timedelta(days=7), t,
                       [lectura("una lectura anterior del agente en esa carpeta", t - antes)
                        for antes in (timedelta(days=6, hours=23, minutes=50), timedelta(days=3), h)])
        pidio = [i for i in self.pedidos if int(re.search(r"archivos=(\d+)|$", self.eventos[i]["original"])[1] or 0) >= 100]
        return {
            "E1": [[sin_permiso, ("ev", self.ajenas)] + ([] if self.pedidos else [sin_programa])],
            "E2": [[sin_texto, ("ev", self.permisos), ("ev", self.ajenas)] + ([] if self.pedidos else [sin_programa])],
            "E3": [[sin_otra_direccion, ("ev", self.pedidos)]],
            "E4": [[sin_repetidas, ("ev", pidio), ("cuenta",)], [sin_previas]],
        }[explicacion]


def equipos_y_fechas(campos, que, caso):
    """El período de una búsqueda sin resultados, y si la fuente estuvo completa en las horas que importan."""
    _, mira, fuentes, desde_critico, hasta_critico, _ = que
    fuente = plano(campos.get("fuente", ""))
    if fuente not in fuentes:
        raise Falta(f"fuente: va el nombre de la que buscaste, una sola: {' o '.join(sorted(fuentes))}")
    equipo = "archivos" if fuente == "lecturas" else "agentes"
    if set(re.findall(r"[\w-]+", plano(campos.get("equipos", "")))) - {"y", "and"} != {equipo}:
        raise Falta(f"equipos: va qué equipo manda la fuente {fuente}")
    horas = []
    for clave in ("desde", "hasta"):
        m = re.search(r"(\d{4}-\d\d-\d\d)[T ](\d\d):(\d\d)(?::(\d\d))?", campos.get(clave, ""))
        if not m:
            raise Falta(f"{clave}: va una hora en punto, así: 2027-01-18T14:00:00Z")
        if m[3] != "00" or (m[4] or "00") != "00":
            raise Falta(f"{clave}: usá una hora en punto, para poder contar las señales. En la consulta la hora puede ser más fina")
        try:
            horas.append(datetime.strptime(f"{m[1]} {m[2]}", "%Y-%m-%d %H"))
        except ValueError as error:
            raise Falta(f"{clave}: esa fecha no existe") from error
    desde, hasta = horas
    if desde > desde_critico:
        raise Falta(f"desde: para buscar {mira} hay que empezar antes")
    if hasta < en_punto(hasta_critico) or desde >= hasta:
        raise Falta(f"hasta: para buscar {mira} hay que llegar más tarde")
    hay, tendria = caso.senales(fuente, {equipo}, en_punto(desde_critico), en_punto(hasta_critico) + timedelta(hours=1))
    if hay < tendria:
        raise Falta(f"en las horas que importan faltan señales de {fuente}. Con la fuente incompleta, cero filas no descarta nada")
    hay, tendria = caso.senales(fuente, {equipo}, desde, hasta)
    if [int(n) for n in re.findall(r"\d+", campos.get("senales", ""))] != [hay, tendria]:
        raise Falta("senales: van las que hay y las que tendría que haber, así: «20 de 24». Esos números no salen para tu fuente y tu período")


def encuentra(ruta, sql, filas):
    con = copia(ruta)
    for f in filas:
        f = {**f, "id": f"{f['fuente']}.log:{90000 + con.execute('SELECT COUNT(*) FROM eventos').fetchone()[0]}"}
        con.execute(f"INSERT INTO eventos ({','.join(f)}) VALUES ({','.join('?' * len(f))})", list(f.values()))
    return bool(consultas.correr(con, sql)[1])


def cuenta_distintos(ruta, sql, caso):
    """¿La consulta cuenta los archivos distintos? None si no da esa cuenta; si la da, se repite en una copia
    con 68 archivos y el resto como líneas repetidas: quien cuenta líneas sigue viendo todas."""
    def da(con, numero):
        filas = consultas.correr(con, sql)[1]
        return len(filas) == numero or any(numero == v for f in filas for v in f if isinstance(v, int))

    if not da(copia(ruta), caso.distintos):
        return None
    con = copia(ruta)
    for n, e in enumerate(caso.lecturas[68:]):
        primera = caso.lecturas[n % 68]
        con.execute("UPDATE eventos SET objeto = ?, repite = ? WHERE id = ?", (primera["objeto"], primera["id"], e["id"]))
    return da(con, 68)


def cubre(parte, citas, ceros, ruta, caso, con_filas=()):
    """¿Lo citado alcanza para esta parte? Devuelve con qué, o levanta Falta con lo que falló."""
    motivo = None
    for opcion in parte:
        if opcion[0] == "ev":
            if set(citas) & set(opcion[1]):
                return sorted(set(citas) & set(opcion[1]))[0]
            continue
        if opcion[0] == "cuenta":
            for n, sql in con_filas:
                vale = cuenta_distintos(ruta, sql, caso)
                if vale:
                    return n
                if vale is False:
                    motivo = (f"{n} cuenta líneas y no archivos distintos: en una copia con 68 archivos y sus líneas repetidas "
                              "dio otro número")
            continue
        usadas, escapan = set(), []
        for que, filas in opcion[5]:
            quien = [n for n, c in ceros.items() if encuentra(ruta, c["sql"], filas)]
            usadas.update(quien[:1])
            if not quien:
                escapan.append(que)
        if escapan and ceros:
            motivo = motivo or (f"agregué {escapan[0]} a una copia de los registros, y tu búsqueda no lo encontró "
                                f"({', '.join(sorted(usadas or ceros))}). Falta mostrar que no hubo {opcion[1]}")
        if not escapan:
            try:
                for n in sorted(usadas):
                    equipos_y_fechas(ceros[n], opcion, caso)
                return ", ".join(sorted(usadas))
            except Falta as error:
                motivo = f"{', '.join(sorted(usadas))}: {error}"
    raise Falta(motivo or f"falta mostrar que no hubo {[o for o in parte if o[0] == 'bus'][0][1]}, o citar un evento que no podría existir si lo hubiera")


def leer_tabla(ruta):
    try:
        texto = ruta.read_text(encoding="utf-8-sig")
    except OSError as error:
        raise Falta(f"no encuentro {ruta}") from error
    primera = texto.splitlines()[0] if texto.strip() else ""
    filas = list(csv.DictReader(io.StringIO(texto), delimiter=";" if primera.count(";") > primera.count(",") else ","))
    filas = [{(k or "").strip().lower(): (v or "").strip() if isinstance(v, str) else "" for k, v in f.items()} for f in filas]
    if not filas or not {"prueba", "e1", "e2", "e3", "e4"} <= set(filas[0]):
        raise Falta("tabla.csv: tiene que conservar la primera línea, con fila, evidencia, prueba, E1, E2, E3 y E4")
    salida = []
    for n, f in enumerate(filas, 1):
        if not any(v for k, v in f.items() if k != "fila"):
            continue
        nombre = f.get("fila") or str(n)
        marcas = {k.upper(): v.upper() for k, v in f.items() if re.fullmatch(r"e\d+", k)}
        for e, v in marcas.items():
            if v not in ("C", "I", "N"):
                raise Falta(f"tabla.csv, fila {nombre}: en {e} va C, I o N. Si escribiste comas en «evidencia», ponela entre comillas dobles")
        if not f.get("evidencia"):
            raise Falta(f"tabla.csv, fila {nombre}: falta decir cuál es la evidencia")
        eventos, buscadas = citas_de(f["prueba"])
        if not eventos and not buscadas:
            raise Falta(f"tabla.csv, fila {nombre}: en «prueba» va el id de un evento, como agente.log:12, o una consulta, como C2")
        salida.append((nombre, eventos, buscadas, marcas))
    if len(salida) < 3:
        raise Falta("tabla.csv: con menos de tres filas de evidencia no hay qué comparar")
    return salida


def citas_de(texto):
    eventos = [f"{a}:{int(b)}" for a, b in (x.lower().split(":") for x in re.findall(EVENTO, texto, re.I))]
    return eventos, ["C" + str(int(n)) for n in re.findall(r"\b[Cc](\d+)\b", texto)]


def leer_cierre(ruta):
    campos, clave = {}, None
    try:
        renglones = ruta.read_text(encoding="utf-8-sig").splitlines()
    except OSError as error:
        raise Falta(f"no encuentro {ruta}") from error
    for renglon in renglones:
        m = re.match(r"\s*(salida|queda|evidencia|cambiar[ií]a|no_se_sabe)\s*:\s*(.*)", renglon, re.I)
        if m:
            clave = plano(m[1])
            campos[clave] = m[2].strip()
        elif clave and renglon.strip():
            campos[clave] = f"{campos[clave]} {renglon.strip()}".strip()
    for c in ("salida", "queda", "evidencia", "cambiaria", "no_se_sabe"):
        if not campos.get(c):
            raise Falta(f"cierre.txt: falta completar «{c}»")
    return campos


def revisar(numero, trabajo):
    carpeta, ruta = trabajo / f"alerta-{numero}", trabajo / consultas.BASES[numero]
    caso = Caso(ruta, ALERTA.get(numero))
    escritas, anotadas = consultas.leer(carpeta / "consultas.sql"), consultas.bitacora(carpeta)
    tabla, cierre = leer_tabla(carpeta / "tabla.csv"), leer_cierre(carpeta / "cierre.txt")
    citas_cierre = citas_de(cierre["evidencia"])
    resultados, limpia = {}, copia(ruta)

    def comprobar(donde, eventos, nombres):
        for e in eventos:
            if e not in caso.eventos:
                raise Falta(f"{donde}: {e} no existe")
        for n in nombres:
            if n not in escritas:
                raise Falta(f"{donde}: no hay ninguna {n} en consultas.sql")
            if n in resultados:
                continue
            if not escritas[n].get("espero"):
                raise Falta(f"{n}: falta «espero»")
            try:
                resultados[n] = consultas.correr(limpia, escritas[n]["sql"])
            except Falta as error:
                raise Falta(f"{n}: {error}") from error
            ultima = [a for a in anotadas if a["consulta"] == n]
            if not ultima:
                raise Falta(f"{n} no está en la bitácora: corré python3 investigar.py {numero} {n}")
            if ultima[-1]["sql"] != consultas.una_linea(escritas[n]["sql"]) or int(ultima[-1]["filas"]) != len(resultados[n][1]):
                raise Falta(f"{n} cambió después de la última vez que la corriste: corré python3 investigar.py {numero} {n}")

    for nombre, eventos, nombres, _ in tabla:
        comprobar(f"tabla.csv, fila {nombre}", eventos, nombres)
    comprobar("cierre.txt", *citas_cierre)
    notas, probado = [], {}
    for e in NOMBRES:
        en_contra = [(n, ev, bus) for n, ev, bus, marcas in tabla if marcas[e] == "I"]
        citas = [i for _, ev, _ in en_contra for i in ev]
        ceros = {n: escritas[n] for _, _, bus in en_contra for n in bus if not resultados[n][1]}
        if e == caso.queda and en_contra:
            fila = ", ".join(n for n, _, _ in en_contra)
            if ceros and e == "E1" and caso.hueco:
                raise Falta(f"{e} ({NOMBRES[e]}), fila {fila}: mirá las señales de permisos en las 24 horas anteriores. "
                            "Con la fuente incompleta, cero filas no descarta nada")
            raise Falta(f"{e} ({NOMBRES[e]}): marcaste I en la fila {fila}, y esa evidencia puede ser cierta junto con la explicación")
        if e not in caso.caen:
            continue
        if not en_contra:
            raise Falta(f"{e} ({NOMBRES[e]}): ninguna fila tiene una I. ¿Qué evento o qué búsqueda sin resultados la contradice?")
        con_filas = [n for _, _, bus in en_contra for n in bus if resultados[n][1]]
        try:
            probado[e] = [cubre(parte, citas, ceros, ruta, caso, [(n, escritas[n]["sql"]) for n in con_filas])
                          for parte in caso.pruebas(e)]
        except Falta as error:
            extra = ""
            if con_filas and "cuenta líneas" not in str(error):
                extra = (f". {con_filas[0]} trae filas: citá el id de la que la contradice, o escribí una consulta que busque "
                         "lo que habría si la explicación fuera cierta y dé cero")
            raise Falta(f"{e} ({NOMBRES[e]}): {error}{extra}") from error
    for nombre, _, _, marcas in tabla:
        if len(set(marcas.values())) == 1:
            notas.append(f"La fila {nombre} dice lo mismo de todas. ¿Alguna explicación no habla de esto (N)? Si da igual con las cuatro, pasala a una lista aparte.")
    salida = SALIDAS.get(plano(cierre["salida"]))
    if not salida:
        raise Falta("cierre.txt, salida: va «problema real», «actividad permitida», «regla equivocada» o «no se puede determinar»")
    if salida != caso.salida:
        raise Falta("cierre.txt, salida: los registros llevan a otra. En este orden: ¿pasó lo que dice el texto de la alerta? "
                    "¿Había un permiso para esa carpeta? ¿Está completa la fuente que lo diría?")
    quedan = {f"E{n}" for n in re.findall(r"\b[Ee](\d+)\b", cierre["queda"])}
    if caso.queda not in quedan or quedan & caso.caen:
        raise Falta("cierre.txt, queda: van las explicaciones que ninguna fila contradice, por ejemplo E2. Compará con tu tabla")
    eventos, nombres = citas_cierre
    if not eventos and not nombres:
        raise Falta("cierre.txt, evidencia: van los ids o las consultas que sostienen la salida")
    if caso.clave and not set(eventos) & set(caso.clave):
        for n in nombres:
            columnas, filas = resultados[n]
            if filas and ("id" not in columnas or {f[columnas.index("id")] for f in filas} & set(caso.clave)):
                break
        else:
            raise Falta("cierre.txt, evidencia: eso ayuda, y falta la prueba principal: ¿qué evento o qué consulta con filas muestra lo que afirmás?")
    print(f"bien   {caso.alerta}: «{salida}» se sostiene, y queda {caso.queda}.")
    for e, con in probado.items():
        print(f"       {e} cae con {' y '.join(con)}.")
    for nota in notas:
        print(f"       {nota}")


def main():
    que, trabajo = sys.argv[1], Path(sys.argv[2])
    mal = False
    for numero in ("1", "2", "3") if que == "todo" else (que,):
        try:
            revisar(numero, trabajo)
        except Falta as error:
            mal = True
            print(f"MIRAR  alerta {numero}: {error}.")
    if not mal:
        print("Los textos libres no los leo: «evidencia», «cambiaria» y «no_se_sabe» los comparás con la solución.")
    sys.exit(mal)


if __name__ == "__main__":
    main()
