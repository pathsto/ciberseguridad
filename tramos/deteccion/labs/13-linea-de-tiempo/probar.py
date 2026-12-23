"""Lo usa probar.sh. Toma las respuestas que publica la solución, las comprueba y prueba equivocaciones."""
import csv
import re
import shutil
import subprocess
import sys
from datetime import datetime
from pathlib import Path

CLASE = Path(sys.argv[1])
T = Path("trabajo")
print("Python", sys.version.split()[0])


def corre(*args):
    r = subprocess.run([sys.executable, "-B", "taller.py", *args], capture_output=True, text=True, encoding="utf-8")
    return r.returncode, (r.stdout + r.stderr).strip()


def acepta(parte, que):
    codigo, salida = corre("comprobar", parte)
    assert codigo == 0, f"no aceptó: {que}\n{salida}"


def rechaza(codigo, parte, que, texto):
    dio, salida = corre("comprobar", parte)
    assert dio == codigo and texto in salida, f"{que}: salió con {dio} y no con {codigo}, o falta «{texto}»\n{salida}"


def sale(*args):
    codigo, salida = corre(*args)
    assert codigo == 0, (args, salida)
    return salida


def con(nombre, *cambios):
    """Guarda en trabajo/ la versión buena con algún cambio, que tiene que cambiar algo."""
    texto = BUENO[nombre]
    for de, a in cambios:
        assert de in texto, (nombre, de)
        texto = texto.replace(de, a, 1)
    (T / nombre).write_text(texto, encoding="utf-8")


def bloques(texto, lengua="text"):
    return re.findall(rf"^ *```{lengua}\n(.*?)^ *```", texto, re.S | re.M)


def el(lista, dato):
    encontrados = [b for b in lista if b.startswith(dato)]
    assert len(encontrados) == 1, (dato, len(encontrados))
    return encontrados[0]


def filas_de(texto, comienzo):
    """Las filas de una tabla de Markdown, sin acentos graves."""
    return [[c.strip().replace("`", "") for c in r.strip("|").split("|")] for r in texto.splitlines() if r.startswith(comienzo)]


def segundos(reloj):
    h, m, s = map(int, reloj.split(":"))
    return h * 3600 + m * 60 + s


# --- Los registros -----------------------------------------------------------
with open("datos/eventos.csv", encoding="utf-8", newline="") as f:
    eventos = list(csv.DictReader(f))
with open("datos/atrasado.csv", encoding="utf-8", newline="") as f:
    tarde = list(csv.DictReader(f))
assert len(eventos) == 30 and len({e["fuente"] for e in eventos}) == len({e["equipo"] for e in eventos}) == 5 and len(tarde) == 1
assert len({e["id"] for e in eventos + tarde}) == 31
assert list(eventos[0]) == ["id", "hora", "hora_llegada", "fuente", "equipo", "actor", "en_nombre_de", "accion", "objeto",
                            "resultado", "origen", "original", "repite"]
for e in eventos + tarde:
    datos = dict(p.split("=", 1) for p in e["original"].split(' texto="')[0].split()[3:])
    assert e["original"].split()[:3] == [e["hora"], e["equipo"], e["accion"]], e
    assert [datos.get(k, "") for k in ("cuenta", "permiso", "objeto", "resultado", "desde")] == \
        [e[k] for k in ("actor", "en_nombre_de", "objeto", "resultado", "origen")], e
    # La hora marcada no cae en el rato en que no se sabría de qué lado del ajuste quedó.
    assert e["equipo"] != "puesto-1" or not "15:10:00" <= e["hora"][11:19] < "15:16:13"

for idioma in ("", ".en"):
    solucion = (CLASE / f"solucion-practica{idioma}.md").read_text(encoding="utf-8")
    practica = (CLASE / f"practica{idioma}.md").read_text(encoding="utf-8")
    en = bool(idioma)
    BUENO = {}
    if T.exists():
        shutil.rmtree(T)
    sale("preparar")
    for parte, texto in (("a-mano", "todavía no tiene ninguna hora"), ("linea", "Todavía no hay"), ("pares", "Todavía no hay"),
                         ("renglones", "todavía no tiene ningún bloque"), ("alcance", "sin completar"), ("atrasado", "todavía no llegó")):
        rechaza(2, parte, "sin hacer", texto)
    assert corre("armar")[0] == 2 and corre("atrasado")[0] == 2 and not (T / "alcance-2.txt").exists()

    # Parte 2
    assert sale("mostrar") in practica
    relojes = [r.split() for r in el(bloques(practica), "equipo ").splitlines()[1:]]
    with open("datos/relojes.csv", encoding="utf-8", newline="") as f:
        assert relojes == [[c for c in r if c] for r in list(csv.reader(f))[1:]]
    seis = [r for r in filas_de(solucion, "| `") if len(r) == 5]
    assert len(seis) == 6
    BUENO["a-mano.csv"] = "id,corregida,margen\n" + "".join(f"{r[0]},{r[3]},{r[4][1:]}\n" for r in seis)
    con("a-mano.csv"); acepta("a-mano", "las seis publicadas")
    (T / "a-mano.csv").write_text(BUENO["a-mano.csv"].replace(",", ";"), encoding="utf-8-sig"); acepta("a-mano", "con punto y coma")
    con("a-mano.csv", ("14:06:03", "2027-01-19T14:06:03Z")); acepta("a-mano", "la hora con la fecha")
    con("a-mano.csv", ("14:01:08", "14:13:32")); rechaza(1, "a-mano", "el signo al revés", "¿sumaste lo que había que restar?")
    con("a-mano.csv", ("14:01:08", "14:07:20")); rechaza(1, "a-mano", "sin corregir", "es la hora marcada")
    con("a-mano.csv", ("15:22:05", "15:15:53")); rechaza(1, "a-mano", "el error de antes del ajuste", "qué fila de relojes.csv")
    con("a-mano.csv", (",8\n", ",1\n")); rechaza(1, "a-mano", "otro margen", "revisá el margen")
    con("a-mano.csv", ("flujos.log:5,14:10:00,6\n", "")); rechaza(1, "a-mano", "una de menos", "falta 1")
    con("a-mano.csv")

    # Parte 3
    funciones = (T / "orden.py").read_text(encoding="utf-8").split("def corregir")[0] + bloques(solucion, "python")[0]
    BUENO["orden.py"] = funciones

    def armar(*cambios):
        con("orden.py", *cambios)
        return sale("armar")

    assert "30 eventos" in armar() and "14 pares" in sale("armar")
    acepta("linea", "la solución"); acepta("pares", "la solución")
    corregida = sale("mostrar", "corregida")
    assert el(bloques(solucion), "$ python3 taller.py mostrar corregida").split("\n", 1)[1].strip() == corregida
    BUENO["pares.csv"] = (T / "pares.csv").read_text(encoding="utf-8")
    tabla = [r for r in filas_de(solucion, "| `") if len(r) == 4 and " " in r[0]]
    publicados = [re.split(" y | and ", r[0]) + r[1:3] for r in tabla]
    assert publicados == [r.split(",") for r in BUENO["pares.csv"].splitlines()[1:]]
    armar(("- timedelta", "+ timedelta")); rechaza(1, "linea", "el signo al revés", "¿sumaste")
    assert "13 pares" in armar(("<=", "<")); rechaza(1, "pares", "sin el borde", "falta 1 par")
    assert "16 pares" in armar(('a["equipo"] != b["equipo"] and ', "")); rechaza(1, "pares", "sin mirar el reloj", "los anotó el mismo reloj")
    armar(('a["margen"] + b["margen"]', 'max(a["margen"], b["margen"])')); rechaza(1, "pares", "un solo margen", "faltan")
    armar(('a["equipo"] != b["equipo"] and distancia <= a["margen"] + b["margen"]',
           'not (a["equipo"] == b["equipo"] or distancia > a["margen"] + b["margen"])')); acepta("pares", "la misma regla al revés")
    con("orden.py", ("return marcada -", "return 5 # ")); assert "corregir() tiene que devolver una hora" in corre("armar")[1]
    con("orden.py", ('return a["equipo"]', 'a["equipo"]')); assert "en_duda() tiene que devolver True o False" in corre("armar")[1]
    con("orden.py", ('return a["equipo"]', 'return a["reloj"]')); assert "dio un error" in corre("armar")[1]
    armar()
    # A mano, sin las columnas que sobran y con los pares al revés.
    pares = [r.split(",") for r in BUENO["pares.csv"].splitlines()[1:]]
    (T / "pares.csv").write_text("otro;uno\n" + "".join(f"{r[0]};{r[1]}\n" for r in reversed(pares)), encoding="utf-8")
    acepta("pares", "a mano y en otro orden")
    armar()

    # Parte 4
    BUENO["renglones.txt"] = el(bloques(solucion), "cites: " if en else "cita: ")
    cita, hueco, despues, hecho = ("cites", "gap", "after", "fact") if en else ("cita", "hueco", "después de", "hecho")
    ejemplo = (T / "renglones.txt").read_text(encoding="utf-8")
    con("renglones.txt"); acepta("renglones", "la solución")
    (T / "renglones.txt").write_text(ejemplo + BUENO["renglones.txt"], encoding="utf-8"); acepta("renglones", "con el ejemplo adelante")
    partes = BUENO["renglones.txt"].split("\n\n")
    (T / "renglones.txt").write_text("\n\n\n".join(reversed(partes)), encoding="utf-8"); acepta("renglones", "en otro orden")
    con("renglones.txt", (f"{cita}: agente.log:4 lecturas.log:4", f"{cita}: lecturas:04"), ("14:06:03 ±1", "14:06:01 +-3"))
    acepta("renglones", "una sola fuente y otra forma del margen")
    con("renglones.txt", (f"{despues}: ingresos.log:3 lecturas.log:6", f"{despues}: flujos.log:5"))
    rechaza(1, "renglones", "mostrador después de la conexión", "los relojes no alcanzan para decir que flujos.log:5 fue antes")
    con("renglones.txt", (f"{despues}: agente.log:4\n", f"{despues}: agente.log:5\n"))
    rechaza(1, "renglones", "la lógica escrita como reloj", "los relojes no alcanzan")
    con("renglones.txt", (f"{despues}: ingresos.log:2", f"{despues}: agente.log:4")); rechaza(1, "renglones", "al revés", "no fue antes")
    con("renglones.txt", ("14:10:00 ±6", "14:07:10 ±6")); rechaza(1, "renglones", "la hora marcada", "la hora no es la corregida")
    con("renglones.txt", ("14:10:00 ±6", "14:10:00")); rechaza(1, "renglones", "sin margen", "falta el margen")
    con("renglones.txt", ("agente.log:5\n", "agente.log:50\n")); rechaza(1, "renglones", "una cita que no existe", "no existe")
    con("renglones.txt", (partes[6], "")); rechaza(1, "renglones", "un acto de menos", "falta un bloque para la conexión")
    sin_hueco = re.sub(rf"(?m)^{hueco}: .*$", f"{hueco}: …", BUENO["renglones.txt"], count=1)
    (T / "renglones.txt").write_text(sin_hueco, encoding="utf-8"); rechaza(1, "renglones", "sin hueco", "falta «hueco»")
    sin_orden = re.sub(rf"(?m)^{despues}: .*$", f"{despues}:", BUENO["renglones.txt"])
    (T / "renglones.txt").write_text(sin_orden, encoding="utf-8"); rechaza(1, "renglones", "sin ningún orden", "al menos tres")
    (T / "renglones.txt").write_text(ejemplo + sin_orden.replace(f"{despues}:", f"{despues}: ingresos.log:1", 3), encoding="utf-8")
    acepta("renglones", "el orden usado tres veces")
    (T / "renglones.txt").write_text(sin_orden.replace(f"{despues}:", f"{despues}: ingresos.log:1", 3), encoding="utf-8")
    acepta("renglones", "tres bloques con orden, sin el ejemplo")
    for adelante in ("", ejemplo):
        (T / "renglones.txt").write_text(adelante + sin_orden.replace(f"{despues}:", f"{despues}: ingresos.log:1", 2), encoding="utf-8")
        rechaza(1, "renglones", "dos bloques con orden", "al menos tres")
        (T / "renglones.txt").write_text(adelante + sin_orden.replace(f"{despues}:", f"{despues}: ingresos.log:1 ingresos.log:2 lecturas.log:1", 1), encoding="utf-8")
        rechaza(1, "renglones", "tres id en un solo bloque", "al menos tres")
    con("renglones.txt", (f"\n\n{cita}: agente.log:5", f"\n{cita}: agente.log:5")); rechaza(2, "renglones", "dos bloques pegados", "dos veces")
    con("renglones.txt")

    # Parte 5
    BUENO["alcance.txt"] = el(bloques(solucion), "first certain trace" if en else "primer rastro seguro")
    seguro, quizas, fuera = ("certain", "maybe", "out") if en else ("seguro", "quizás", "fuera")
    irene, mostrador, rocio, catalogo = (("account irene", "account mostrador", "account rocio", "machine catalogo") if en else
                                         ("cuenta irene", "cuenta mostrador", "cuenta rocio", "equipo catalogo"))
    con("alcance.txt"); acepta("alcance", "la solución")
    con("alcance.txt", (": agente.log:4", ": lecturas.log:4"), (": agente.log:6", ": base.log:3")); acepta("alcance", "la otra fuente")
    con("alcance.txt", (f"{rocio}: {fuera}", f"{rocio.upper()}:  {fuera.upper()}.")); acepta("alcance", "en mayúsculas")
    for de, a, que in ((f"{irene}: {quizas}", f"{irene}: {fuera}", "irene fuera"), (f"{mostrador}: {quizas}", f"{mostrador}: {seguro}", "mostrador seguro"),
                       (f"{catalogo}: {quizas}", f"{catalogo}: {seguro}", "catalogo seguro"), (f"{rocio}: {fuera}", f"{rocio}: {quizas}, algo falta acá", "rocio quizás"),
                       (": lecturas.log:6", ": flujos.log:5", "la conexión como segura"), (": agente.log:6", ": lecturas.log:8", "lo último de la lista")):
        con("alcance.txt", (de, a)); rechaza(1, "alcance", que, "revisalo con las tres definiciones")
    pelado = re.sub(rf"(?m)^({irene}: {quizas}).*$", r"\1", BUENO["alcance.txt"])
    (T / "alcance.txt").write_text(pelado, encoding="utf-8"); rechaza(1, "alcance", "un quizás sin su hueco", "va el hueco")
    assert corre("atrasado")[0] == 2
    con("alcance.txt")

    # Parte 6
    llega = sale("atrasado")
    llega = llega[llega.index("Llegó"):]
    assert el(bloques(solucion), "$ python3 taller.py atrasado").split("\n", 1)[1].strip() == llega
    assert corre("atrasado")[0] == 2
    rechaza(2, "atrasado", "los cambios sin escribir", "sin completar")
    cambios = el(bloques(solucion), "what: " if en else "qué: ")
    segundo = BUENO["alcance.txt"].replace(": agente.log:4", ": ingresos.log:6", 1)
    for renglon, ahora in ((irene, fuera), (mostrador, seguro), ("machine puesto-1" if en else "equipo puesto-1", seguro)):
        segundo = re.sub(rf"(?m)^{renglon}: .*$", f"{renglon}: {ahora}", segundo)
    BUENO["cambios.txt"], BUENO["alcance-2.txt"] = cambios, segundo
    con("cambios.txt"); con("alcance-2.txt")
    rechaza(1, "atrasado", "la línea sin rehacer", "falta 1, por ejemplo ingresos.log:6")
    assert "31 eventos" in sale("armar") and "14 pares" in sale("armar")
    codigo, todo = corre("comprobar")
    assert codigo == 0 and todo.count(": bien") == 6, todo
    fila = next(r for r in sale("mostrar", "corregida").splitlines() if "ingresos.log:6" in r)
    assert fila.split()[:3] == ["14:03:50", "±8", "14:10:02"]
    con("alcance.txt", (": agente.log:4", ": ingresos.log:6")); rechaza(1, "atrasado", "lo de antes, pisado", "Ahí queda lo que se creía antes")
    con("alcance.txt")
    con("alcance-2.txt", (f"{irene}: {fuera}", f"{irene}: {quizas}, faltan las copias")); rechaza(1, "atrasado", "irene sin cambiar", "alcance-2.txt")
    con("alcance-2.txt")
    con("cambios.txt", ("2027-01-27T09:00:04Z", "2027-01-19T14:03:50Z")); rechaza(1, "atrasado", "la hora del hecho", "no los del hecho")
    con("cambios.txt", ("2027-01-27T09:00:04Z", "27/1 09:00:04")); acepta("atrasado", "la fecha de otra forma")
    con("cambios.txt", (cambios.split("\n\n")[1] + "\n\n", "")); rechaza(1, "atrasado", "un cambio de menos", "falta 1 renglón")
    con("cambios.txt")

    # Parte 7, con las tablas publicadas.
    radio = {r.split()[0]: r.split()[1:3] for r in el(bloques(practica), "id ").splitlines()[1:]}
    ficha = {r[0].split()[0]: (int(r[1].replace("−", "-").split()[0]), int(r[2][1:])) for r in filas_de(practica, "| `") if len(r) == 3 and r[2][0] == "±"}
    assert len(radio) == 8 and len(ficha) == 3
    radio["d5"] = ["puerta", "20:13:20"]
    bien = {k: (segundos(h) - ficha[r][0], ficha[r][1], r) for k, (r, h) in radio.items()}
    publicada = [(r[0], *r[1].split(" ±")) for r in filas_de(solucion, "| ") if re.fullmatch(r"[ade]\d", r[0]) and len(r) == 3]
    assert [(k, segundos(h), int(m)) for k, h, m in publicada] == [(k, *v[:2]) for k, v in sorted(bien.items(), key=lambda x: x[1][0]) if k != "d5"]
    dudas = {(a, b) for a in bien for b in bien if a < b and bien[a][2] != bien[b][2] and abs(bien[a][0] - bien[b][0]) <= bien[a][1] + bien[b][1]}
    assert dudas == {("a1", "d3"), ("a2", "d3"), ("d4", "e2")}, dudas
    assert bien["d5"][0] == segundos("20:13:35")

    # Las líneas de tiempo del planetario.
    lectura = (CLASE / f"lectura-2{idioma}.md").read_text(encoding="utf-8")
    horas = {r.split()[0]: (r.split()[1], segundos(r.split()[2]), int(r.split()[3][1:])) for r in el(bloques(lectura), "P1").splitlines()}
    for par, distancia, suma, _ in [r for r in filas_de(lectura, "| P") if r[0][1].isdigit()]:
        a, b = (horas[x] for x in re.split(" y | and ", par))
        assert (f"{abs(a[1] - b[1])} s", f"{a[2] + b[2]} s") == (distancia, suma), par
    print("Bien:", "inglés" if en else "español")
print("Todo bien.")
