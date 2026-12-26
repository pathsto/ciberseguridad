"""Mantenimiento: comprueba los registros armados, lo que publica la clase y el verificador.

Uso: python3 probar.py CARPETA_TEMPORAL [--sin-web]
Arma la entrega de referencia con los bloques de la solución: no lo uses como referencia si estás
haciendo el proyecto. Con --sin-web no abre la web, y lo dice al final.
"""
import hashlib
import json
import os
import re
import shutil
import signal
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from datetime import timedelta
from pathlib import Path

LAB = Path(__file__).resolve().parent
CLASE = LAB.parent.parent / "clases" / "07-vigilar-y-saber-cuando-no-se-ve"
TMP = Path(sys.argv[1]).resolve()
SIN_WEB = "--sin-web" in sys.argv[2:]
sys.path.insert(0, str(LAB))
import apoyo  # noqa: E402
import armar  # noqa: E402
import comprobar  # noqa: E402
import medir  # noqa: E402

problemas = []


def pedir(condicion, texto):
    print("bien " if condicion else "MAL  ", texto, flush=True)
    if not condicion:
        problemas.append(texto)


def correr(*args, cwd=TMP):
    hecho = subprocess.run([str(a) for a in args], cwd=cwd, text=True, encoding="utf-8",
                           env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1"}, timeout=300,
                           stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    return hecho.returncode, hecho.stdout


def python(*args, cwd=TMP):
    return correr(sys.executable, "-B", *args, cwd=cwd)


def bloques(nombre, tipo, sufijo=""):
    texto = (CLASE / f"{nombre}{sufijo}.md").read_text("utf-8")
    hallados = re.findall(rf"^( *)```{tipo}\n(.*?)^ *```$", texto, re.M | re.S)
    return [re.sub(rf"^{margen}", "", b, flags=re.M) for margen, b in hallados]


def huellas(carpeta):
    return {str(a.relative_to(carpeta)): hashlib.sha256(a.read_bytes()).hexdigest()
            for a in sorted(carpeta.rglob("*")) if a.is_file()}


def entrega(nombre, sufijo="", **cambios):
    """La entrega de la solución. cambios: archivo sin punto -> función que cambia su texto."""
    carpeta = TMP / nombre
    carpeta.mkdir()
    archivos = {}
    for tipo, nombres in (("python", ("leer.py", "reglas.py")), ("json", ("casos.json",
                          "tope.json")), ("csv", ("escenarios.csv", "cobertura.csv")),
                          ("md", ("medicion.md", "fichas.md"))):
        archivos |= zip(nombres, bloques("solucion-practica", tipo, sufijo), strict=True)
    archivos["propio.txt"] = bloques("solucion-practica", "text", sufijo)[0]
    for archivo, texto in archivos.items():
        cambio = cambios.get(archivo.replace(".", "_"))
        nuevo = cambio(texto) if cambio else texto
        assert not cambio or nuevo != texto, f"{nombre}: el cambio no cambió nada"
        if nuevo is not None:
            (carpeta / archivo).write_text(nuevo, "utf-8")
    return carpeta


def por(*pares):
    """Una función que hace esos reemplazos, y se queja si alguno no está."""
    def cambiar(texto):
        for viejo, nuevo in pares:
            assert viejo in texto, viejo
            texto = texto.replace(viejo, nuevo)
        return texto
    return cambiar


print(sys.version)
quincena = armar.armar(27, TMP / "quincena")
propia = entrega("etapa-7")
antes = huellas(quincena)

# --- 1. Los registros armados ---

pedir(huellas(armar.armar(27, TMP / "otra-vez")) == antes, "el mismo número da los mismos registros")
pedir(huellas(armar.armar(28, TMP / "sin-ver")) != antes, "otro número da otros")
for args, texto in ((("--destino", "quincena"), "no la toqué"),
                    (("--destino", "etapa-7", "--forzar"), "no la borro")):
    codigo, salida = python(LAB / "armar.py", "--numero", 27, *args)
    pedir(codigo == 1 and texto in salida, f"armar.py no pisa: {' '.join(args)}")
pedir(huellas(quincena) == antes and (propia / "leer.py").is_file(), "y no tocó nada")

funciones, reglas = apoyo.lectores(propia), apoyo.reglas(propia)


def revisar_numero(numero):
    """Lo que toda quincena tiene que cumplir. Devuelve lo que no se cumple."""
    carpeta, faltas = armar.armar(numero, TMP / f"n{numero}"), []
    lectura = apoyo.leer(carpeta, funciones)
    puesto, filas = medir.medir(carpeta, propia)
    if comprobar.revisar_lectura(carpeta, lectura) or len(lectura.rechazados) != 8:
        faltas.append("lectura")
    if any(lectura.vista().horas_sin_senal(f) for f in apoyo.ARCHIVOS):
        faltas.append("falta una señal")
    formas = {(p["tipo"], p["forma"]) for p in puesto["problemas"]}
    if formas != {(t, f) for t, todas in medir.FORMAS.items() for f in todas}:
        faltas.append("falta una forma de problema")
    marcadas = {t for lista in ("problemas", "permitidas") for p in puesto[lista]
                for t in p["trazas"]}
    if any(not set(a["trazas"]) & marcadas for f in filas for a in f["avisos"]):
        faltas.append("la actividad normal hace avisar a una regla")
    if comprobar.revisar_hueco(carpeta, funciones, reglas, lectura, TMP / f"h{numero}"):
        faltas.append("hueco")
    shutil.rmtree(carpeta)
    shutil.rmtree(TMP / f"h{numero}")
    return [f"{numero}: {falta}" for falta in faltas]


malos = [f for numero in [*range(1, 40), 90210, -3] for f in revisar_numero(numero)]
pedir(not malos, "41 números arman quincenas que se leen, se miden y aguantan un hueco"
      + "".join(f"\n       {m}" for m in malos))

# --- 2. Lo que publica la clase ---

for archivo in ("practica", "solucion-practica"):
    pedir(bloques(archivo, "sh") == [b.replace("plantillas/en", "plantillas/es")
                                     for b in bloques(archivo, "sh", ".en")],
          f"{archivo}: los mismos comandos en ES y EN")
for tipo in ("python", "text"):
    pedir(bloques("solucion-practica", tipo) == bloques("solucion-practica", tipo, ".en"),
          f"solucion-practica: los mismos bloques {tipo} en ES y EN")
pedir(bloques("solucion-practica", "json")[0] == bloques("solucion-practica", "json", ".en")[0],
      "los mismos casos en ES y EN")
comandos = "\n".join(bloques("practica", "sh") + bloques("solucion-practica", "sh"))
publicadas = iter(bloques("solucion-practica", "text"))


def publicado(orden):
    """Corre un comando como lo escribe la clase."""
    pedir(f'python3 "$LAB/{orden}' in comandos, f"la clase trae «{orden}»")
    programa, _, argumentos = orden.partition('" ')
    codigo, salida = python(LAB / programa, *argumentos.split())
    pedir(codigo == 0, f"{orden} termina bien")
    return salida


def mostrar(titulo, salida):
    print(f"\n--- {titulo}\n{salida.rstrip()}\n", flush=True)
    pedir(salida.rstrip() + "\n" == next(publicadas, None), f"la solución trae «{titulo}»")


def renglones(salida, patron):
    return "\n".join(r for r in salida.splitlines() if re.match(patron, r))


mostrar("las reglas sobre la quincena", publicado('vigilar.py" quincena etapa-7'))
mostrar("los casos", publicado('casos.py" etapa-7'))
mostrar("la medición", publicado('medir.py" quincena etapa-7'))
publicado('hueco.py" quincena --fuente web --desde 2026-11-17T19 --horas 5 --destino sin-web')
publicado('hueco.py" quincena --fuente agente --desde 2026-11-11T16 --horas 5 '
          '--destino sin-agente')
sin_web = publicado('vigilar.py" sin-web etapa-7')
mostrar("sin cinco horas de la web", sin_web[sin_web.index("Horas con señal"):
                                             sin_web.index("Avisos:")]
        + "Avisos:\n" + renglones(sin_web, r"  R\d: "))
sin_agente = python(LAB / "vigilar.py", "sin-agente", "etapa-7")[1]
mostrar("sin cinco horas del agente", renglones(sin_agente, r"  R1: |  2026-11-11T.* R1 "))
publicado('vigilar.py" quincena etapa-7 --salida tablas')
pedir({a.name for a in (TMP / "tablas").iterdir()}
      == {"eventos.csv", "rechazados.csv", "avisos.csv"}, "--salida deja las tres tablas")

# Lo que la solución cuenta en palabras.
lectura = apoyo.leer(quincena, funciones)
eventos, vista = [e for e in lectura.eventos if e.accion != "senal"], lectura.vista()
otra = apoyo.leer(TMP / "sin-ver", funciones)
eventos_28 = [e for e in otra.eventos if e.accion != "senal"]
modulo = sys.modules.get("reglas") or apoyo.cargar(propia / "reglas.py")


def cuenta(funcion, eventos, vista, carpeta, tipo, *numeros):
    """(avisos, por error, problemas vistos)"""
    suyos = [set(p["trazas"]) for p in armar.abrir(carpeta)["problemas"] if p["tipo"] == tipo]
    trazas = [set(a["trazas"]) for a in funcion(eventos, vista, *numeros)
              if a["estado"] == apoyo.AVISA]
    return (len(trazas), sum(not any(t & p for p in suyos) for t in trazas),
            sum(any(t & p for t in trazas) for p in suyos))


DIEZ, DOCE = timedelta(minutes=10), timedelta(hours=12)
prestamos, claves = modulo.muchos_prestamos, modulo.probar_y_entrar
pedir([cuenta(prestamos, eventos, vista, quincena, "B", *n) for n in (
    (8, DIEZ), (5, DIEZ), (5, DOCE))] == [(3, 1, 2), (4, 1, 3), (5, 1, 4)],
    "R2 con cinco préstamos y con doce horas da lo que dice la solución")
pedir([cuenta(claves, eventos, vista, quincena, "C", n, DIEZ)[1] for n in (5, 6)] == [1, 0]
      and [cuenta(claves, eventos_28, otra.vista(), TMP / "sin-ver", "C", n, DIEZ)[1]
           for n in (5, 6)] == [1, 1], "R3 con seis fallos: sin errores con el 27, igual con el 28")
filas = medir.medir(TMP / "sin-ver", propia)[1]
pedir((sum(len(f["avisos"]) for f in filas), sum(len(f["ciertos"]) for f in filas),
       sorted(p["tipo"] + p["forma"] for f in filas for p in f["perdidos"]))
      == (14, 12, ["Bdespacio", "Bpocos", "Cdespacio"]), "el 28 da lo que dice la solución")
del_hueco = [e for e in apoyo.leer(TMP / "sin-web", funciones).eventos if e.fuente == "red"
             and e.origen == "198.51.100.15" and "T21:4" in apoyo.a_texto(e.momento)
             and e.momento.day == 17 and e.momento.minute * 60 + e.momento.second >= 46 * 60 + 40]
pedir(len(del_hueco) == 12 and del_hueco[-1].momento - del_hueco[0].momento < timedelta(minutes=3),
      "la red muestra doce pedidos en menos de tres minutos en el hueco")

# --- 3. La plantilla y la copia propia ---

plantilla = TMP / "plantilla"
shutil.copytree(LAB / "plantillas/es", plantilla)
for archivo in (LAB / "plantillas").glob("*.*"):
    shutil.copy(archivo, plantilla)
codigo, salida = python(LAB / "vigilar.py", "quincena", "plantilla")
pedir(codigo == 0 and re.search(r"^ingresos +642 +640 +2$", salida, re.M)
      and re.search(r"^web +1232 +0 +1232$", salida, re.M),
      "con la plantilla se leen los ingresos y se rechaza el resto")
ejemplo = plantilla / "reglas.py"
ejemplo.write_text(por(('    # {"id"', '    {"id"'))(ejemplo.read_text("utf-8")), "utf-8")
pedir(python(LAB / "casos.py", "plantilla") [0] == 0, "el ejemplo resuelto pasa sus tres casos")
shutil.copy(propia / "leer.py", plantilla)
pedir("ejemplo: 1 «avisa», 1 «no se sabe»" in python(LAB / "vigilar.py", "quincena",
                                                      "plantilla")[1],
      "y encuentra los dos pedidos que la web no pudo mostrar")

if SIN_WEB:
    print("aviso no probé las reglas en la copia propia, que abre la web")
else:
    sys.path.insert(1, str(LAB.parent / "01-conocer-la-organizacion"))
    import preparar  # noqa: E402
    puerto_libre = comprobar.etapa_1.puerto_libre

    def con_web(percha, hacer):
        """Corre algo desde la copia, con su web abierta."""
        web = subprocess.Popen([sys.executable, "-B", "web/servir.py"], cwd=percha,
                               stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
        try:
            web.stdout.readline()
            return hacer()
        finally:
            web.send_signal(signal.SIGINT)
            web.wait(20)

    def dos_pruebas(percha):
        """Las dos pruebas de la parte 6, como las escribe la práctica."""
        pruebas = next(b for b in bloques("practica", "sh") if "navegar.py hugo" in b)
        ruta = os.path.relpath(LAB, percha.parent)
        codigo, salida = con_web(percha, lambda: correr(
            "sh", "-euc", f"LAB={ruta}\n{pruebas}", cwd=percha))
        print(salida)
        pedir(codigo == 0, "las dos pruebas en la copia corren")
        return salida

    def vigilar(percha):
        salida = python(LAB / "vigilar.py", percha, "etapa-7")[1]
        print(salida)
        pedir(re.search(r"^total +(\d+) +\1 +0$", salida, re.M), "se leen todos sus renglones")
        return salida

    def estado(percha, prestamo):
        return python("mirar.py", f"SELECT estado FROM prestamos WHERE id = {prestamo}",
                      cwd=percha)[1]

    percha = preparar.armar(27, TMP / "percha", puerto=puerto_libre())
    pedir(dos_pruebas(percha).count("200 ") >= 8, "sin defensas, hugo abre los ocho préstamos")
    salida = vigilar(percha)
    pedir(re.search(r"R2 avisa: hugo abrió 8 préstamos", salida)
          and "  R1: 0 «avisa», 0 «no se sabe»" in salida,
          "en la copia propia, R2 ve la recorrida y R1 no ve la cancelación ajena")
    pedir("cancelado" in estado(percha, 7), "y la cancelación ajena sí se hizo")
    (propia / "propio.txt").write_text(salida, "utf-8")

    # La misma copia con lo que publican las soluciones de las etapas 3 y 4.
    def publica(clase, tipo):
        texto = (CLASE.parent / clase / "solucion-practica.md").read_text("utf-8")
        return re.findall(rf"^```{tipo}\n(.*?)^```$", texto, re.M | re.S)

    con_defensas = preparar.armar(27, TMP / "defendida/percha")
    for cambio in publica("03-defender-los-sistemas", "diff"):
        subprocess.run(["git", "apply", "-"], input=cambio, cwd=con_defensas.parent, text=True,
                       encoding="utf-8", check=True)
    plantillas = LAB.parent / "04-ponerle-limites-al-agente/plantillas"
    for archivo in (plantillas / "agente").glob("*.py"):
        shutil.copy(archivo, con_defensas / "agente")
    shutil.copy(plantillas / "nadia.py", con_defensas)
    limites, aprobar = publica("04-ponerle-limites-al-agente", "python")
    (con_defensas / "agente/limites.py").write_text(limites, "utf-8")
    pendientes = con_defensas / "agente/pendientes.py"
    texto = pendientes.read_text("utf-8")
    pendientes.write_text(texto[:texto.index("def aprobar(")] + aprobar.strip() + "\n\n\n"
                          + texto[texto.index("def main("):], "utf-8")
    for parte in re.split(r"^--- ", publica("04-ponerle-limites-al-agente", "diff")[0],
                          flags=re.M)[1:]:
        archivo, _, cambiados = parte.partition("\n")
        viejo, nuevo = ("".join(r[1:] for r in cambiados.splitlines(True) if r[0] == signo)
                        for signo in "-+")
        archivo = con_defensas / archivo
        archivo.write_text(por((viejo, nuevo))(archivo.read_text("utf-8")), "utf-8")
    conexion = con_defensas / "conexion.json"
    conexion.write_text(por((":8040", f":{puerto_libre()}"))(conexion.read_text("utf-8")), "utf-8")

    salida = dos_pruebas(con_defensas)
    pedir("403 " in salida and "cancelar_reserva: mal" in salida and "reservado" in
          estado(con_defensas, 7), "con defensas, la web y el agente rechazan lo ajeno")
    salida = vigilar(con_defensas)
    pedir("R2 avisa: hugo abrió 8 préstamos" in salida
          and "  R1: 0 «avisa», 0 «no se sabe»" in salida, "R2 lo ve igual y R1 no avisa")
    python("agente/agente.py", "agente/guiones/cancelar.json", cwd=con_defensas)
    pedir('"espera"' in (con_defensas / "registros/agente.jsonl").read_text("utf-8")
          and "  R1: 0 «avisa», 0 «no se sabe»" in vigilar(con_defensas),
          "R1 no avisa por una cancelación que espera a Nadia")
    python("nadia.py", cwd=con_defensas)
    pedir("cancelado" in estado(con_defensas, 6)
          and "  R1: 0 «avisa», 0 «no se sabe»" in vigilar(con_defensas),
          "ni por la misma cancelación, ya aprobada")

# --- 4. El verificador ---

casos = []      # (qué, entrega, qué tiene que decir; None si tiene que aceptar)


def verificar(carpeta, quincena=quincena):
    return correr("sh", LAB / "check.sh", quincena, carpeta)


def acepta(que, nombre, sufijo="", **cambios):
    casos.append((f"acepta {que}", entrega(nombre, sufijo, **cambios), None))


def rechaza(que, motivo, nombre, **cambios):
    casos.append((f"rechaza {que}", entrega(nombre, **cambios), motivo))


OTRA = '''

def ajena(eventos, vista):
    """Cancelaciones del agente sobre un préstamo que se reservó para otro grupo."""
    duenos = {e.objeto: e.en_nombre_de for e in eventos
              if e.fuente == "base" and e.accion == "reservar"}
    pedidos = {e.traza: e for e in eventos if e.fuente == "agente" and e.accion == "cancelar_reserva"}
    avisos = []
    for e in eventos:
        if e.fuente == "base" and e.actor == "agente" and e.accion == "cancelar":
            quien, dueno = pedidos.get(e.traza), duenos.get(e.objeto)
            if quien is None or dueno is None:
                avisos.append(aviso("no se sabe", [e], "falta el pedido o el dueño"))
            elif quien.en_nombre_de != dueno:
                avisos.append(aviso("avisa", [e], "canceló lo de otro grupo"))
    return avisos


REGLAS = ['''
CASOS_OTRA = [
    {"regla": "R4", "clase": clase, "eventos": [e for e, va in (
        ({"momento": "2026-11-10T10:00:00Z", "fuente": "base", "actor": "agente",
          "en_nombre_de": dueno, "accion": "reservar", "objeto": "prestamos/40",
          "traza": "dddd0001"}, dueno != "-"),
        ({"momento": "2026-11-10T12:00:00Z", "fuente": "agente", "actor": "agente",
          "en_nombre_de": "lola", "accion": "cancelar_reserva", "objeto": "prestamos/40",
          "resultado": "bien", "traza": "dddd0002"}, True),
        ({"momento": "2026-11-10T12:00:00Z", "fuente": "base", "actor": "agente",
          "en_nombre_de": "lola", "accion": "cancelar", "objeto": "prestamos/40",
          "traza": "dddd0002"}, True)) if va]}
    for clase, dueno in (("avisa", "hugo"), ("permitido", "lola"), ("falta", "-"))]


def con_otra(texto):
    return json.dumps(json.loads(texto) + CASOS_OTRA, ensure_ascii=False)


acepta("la entrega en inglés", "en-ingles", ".en")
acepta("una cuarta regla que no es de los tres tipos", "cuatro", casos_json=con_otra,
       reglas_py=por(("\n\nREGLAS = [", OTRA), ('"funcion": probar_y_entrar},\n',
                     '"funcion": probar_y_entrar},\n    {"id": "R4", "tipo": "-", "fuentes": '
                     '["agente", "base"], "funcion": ajena},\n')),
       escenarios_csv=lambda t: t + "Cancelar lo ajeno,-,nada,nada,El cambio,nada,El pedido,R4\n",
       cobertura_csv=lambda t: t + "R4,agente y base,336 de 336,Tres casos,sin probar,Lo demás\n",
       fichas_md=lambda t: t + "\n## R4. Lo ajeno\n\n" + "Mirar el préstamo y su dueño. " * 5)
acepta("otros nombres, punto y coma y BOM", "otros-nombres",
       reglas_py=por(('"R1"', '"agente-base"')), casos_json=por(('"R1"', '"agente-base"')),
       fichas_md=por(("## R1. ", "### 1. agente-base: ")),
       escenarios_csv=lambda t: "\ufeff" + "\n".join(
           ["escenario;tipo;ingresos;web;base;red;agente;regla"]
           + [f"Escenario {n};{t};nada;nada;algo;nada;algo;{r}"
              for n, (t, r) in enumerate((("A", "agente-base"), ("B", "R2"), ("C", "R3")))]),
       cobertura_csv=por(("\nR1,", "\nagente-base,")))
acepta("el objeto del agente como JSON y otra manera de comparar", "json-entero",
       leer_py=por(('objeto = f"prestamos/{datos[\'prestamo\']}"',
                    'objeto = json.dumps(datos)')),
       reglas_py=por(("d.objeto != c.objeto",
                      "c.objeto.split('/')[1] not in re.findall(r'\\d+', d.objeto)"),
                     ("from datetime", "import re\nfrom datetime")))
acepta("números distintos y un tope más alto", "numeros",
       reglas_py=por(("cuantos=8, ventana=timedelta(minutes=10)",
                      "cuantos=5, ventana=timedelta(hours=12)")),
       casos_json=por(('"2026-11-10T15:59:00Z"', '"2026-11-10T15:58:50Z"')),
       tope_json=por((": 2,", ": 3.5,")))



def del_agente(resultado, *cambios):
    """Una cancelación que pidió el agente, y los cambios que dejó en la base."""
    pedido = {"momento": "2026-11-10T19:30:00Z", "fuente": "agente", "actor": "agente",
              "en_nombre_de": "lola", "accion": "cancelar_reserva", "objeto": "prestamos/6",
              "resultado": resultado, "traza": "aaaa0002"}
    return [pedido, *({**pedido, "momento": "2026-11-11T12:10:00Z", "fuente": "base",
                       "actor": actor, "accion": accion, "objeto": objeto, "resultado": "bien"}
                      for actor, accion, objeto in cambios)]


def dijo_y_no_esta(permitido):
    """Otros tres casos de R1: el agente dice que reservó y en la base no hay nada."""
    dijo = [{**del_agente("bien")[0], "accion": "cargar_reserva", "objeto": "-"}]
    propios = [{"clase": "avisa", "eventos": dijo}, {"clase": "permitido", "eventos": permitido},
               {"clase": "falta", "eventos": dijo, "sin_senal": {"base": ["2026-11-10T19"]}}]
    return lambda texto: json.dumps([c for c in json.loads(texto) if c["regla"] != "R1"]
                                    + [{"regla": "R1", **c} for c in propios])


# Lo permitido que la ficha propone para el tipo A.
for que, nombre, permitido in (
        ("lo que Nadia aprobó más tarde", "aprobada", del_agente(
            "espera", ("nadia", "aprobar", "pendientes/1"), ("agente", "cancelar", "prestamos/6"))),
        ("lo que salió mal", "salio-mal", del_agente("mal")),
        ("lo que sigue esperando", "espera", del_agente("espera"))):
    acepta(f"R1 con otros casos y, como permitido, {que}", nombre,
           casos_json=dijo_y_no_esta(permitido))

SOLO_AGENTE = '''

def solo_agente(eventos, vista):
    return [aviso("no se sabe" if vista.horas_sin_senal("base", e.momento, e.momento) else "avisa",
                  [e], "el agente no pudo") for e in eventos
            if e.fuente == "agente" and e.resultado == "mal"]


REGLAS = ['''
rechaza("una regla que mira la señal de la base y no sus cambios",
        "ninguna regla junta las dos cosas", "solo-agente",
        reglas_py=por(("\n\nREGLAS = [", SOLO_AGENTE),
                      ('"funcion": agente_y_base', '"funcion": solo_agente')),
        casos_json=lambda t: json.dumps([c for c in json.loads(t) if c["regla"] != "R1"] + [
            {"regla": "R1", "clase": "avisa", "eventos": del_agente("mal")},
            {"regla": "R1", "clase": "permitido", "eventos": del_agente("bien")},
            {"regla": "R1", "clase": "falta", "eventos": del_agente("mal"),
             "sin_senal": {"base": ["2026-11-10T19"]}}]))

rechaza("la plantilla sin completar", "se puede leer y tu lector lo rechazó", "sin-completar",
        leer_py=lambda t: (LAB / "plantillas/leer.py").read_text("utf-8"))
rechaza("un lector que completa lo cortado", "agente.jsonl, renglón .* dio por bueno", "completa",
        leer_py=por(("def agente(renglon):\n    d = json.loads(renglon)",
                     "def agente(renglon):\n    d = json.loads(renglon if renglon.endswith('}') "
                     "else renglon + '\"}')")))
rechaza("un lector que no cuenta las columnas", "base.csv, renglón .* dio por bueno", "columnas",
        leer_py=por(('    if len(columnas) != 7:\n        raise ValueError(f"tiene {len(columnas)} '
                     'columnas y van 7")\n', "    columnas += ['sin traza'] * (7 - len(columnas))"
                     "\n")))
rechaza("un lector que confunde dos columnas", "no coincide con la ficha: actor", "columnas-mal",
        leer_py=por(('"actor", "en_nombre_de", "accion"', '"en_nombre_de", "actor", "accion"')))
rechaza("una señal sin reconocer", "no coincide con la ficha: accion", "sin-senal",
        leer_py=por(('"senal" if d["metodo"] == "SENAL" else d["metodo"]', 'd["metodo"]')))
rechaza("dos reglas", "hacen falta tres reglas", "dos", reglas_py=lambda t: re.sub(
    r'    \{"id": "R3".*\n', "", t))
rechaza("ningún tipo de la ficha", "al menos una regla tiene que buscar", "sin-tipo",
        reglas_py=lambda t: re.sub(r'"tipo": "[ABC]"', '"tipo": "-"', t))
rechaza("un caso que falta", "R2 falta: falta escribirlo", "sin-caso", casos_json=lambda t:
        json.dumps([c for c in json.loads(t) if (c["regla"], c["clase"]) != ("R2", "falta")]))
rechaza("una regla que acusa por un renglón que falta", "R1 falta: dio avisa", "acusa",
        reglas_py=por(('"no se sabe" if ciega else "avisa"', '"avisa"')))
rechaza("lo mismo, con el caso acomodado", "R1 avisa por .* cambios que con los registros",
        "acusa-igual", reglas_py=por(('"no se sabe" if ciega else "avisa"',
                                      '"no se sabe" if ciega and hay.traza == "aaaa0003" '
                                      'else "avisa"')))
rechaza("una regla que siempre avisa", "R2 permitido: dio avisa", "siempre",
        reglas_py=por(("distintos = len({e.objeto for e in grupo})", "distintos = len(grupo)")))
rechaza("una regla que dice usar la base y no la usa", "ninguna regla junta las dos cosas",
        "sin-base", reglas_py=por(('"fuentes": ["agente", "base"], "funcion": agente_y_base',
                                   '"fuentes": ["agente", "base"], "funcion": probar_y_entrar'),
                                  ), casos_json=lambda t: json.dumps(
            [c for c in json.loads(t) if c["regla"] != "R1"]
            + [{**c, "regla": "R1"} for c in json.loads(t) if c["regla"] == "R3"]))
rechaza("una regla que se corta con datos de verdad", "R3 se cortó", "se-corta",
        reglas_py=por(("    avisos = []\n    for actor, suyos in por_actor(ingresos)",
                       "    avisos = [][len(ingresos) // 50:] or ([] if len(ingresos) < 50 else "
                       "[][1])\n    for actor, suyos in por_actor(ingresos)")))
rechaza("un tope en cero", "un número mayor que 0", "tope-cero", tope_json=por((": 2,", ": 0,")))
rechaza("sin tope", "no está .*tope.json", "sin-tope", tope_json=lambda t: None)
rechaza("un JSON roto", "casos.json no es un JSON válido", "json-roto", casos_json=lambda t: t[1:])
rechaza("una celda vacía", "escenarios.csv, renglón 3: falta red", "celda",
        escenarios_csv=por(('"Una conexión por pedido, sin la cuenta"', "")))
rechaza("una ficha que falta", "falta la ficha de R3", "sin-ficha",
        fichas_md=lambda t: t[:t.index("## R3")])
rechaza("una medición a medias", "medicion.md: falta completar la parte 5", "a-medias",
        medicion_md=lambda t: t[:t.index("## 5") + 20] + "\n")
rechaza("sin la prueba en la copia propia", "propio.txt falta", "sin-propio",
        propio_txt=lambda t: "")

codigo, salida = verificar(propia)
pedir(codigo == 0, "acepta la entrega de referencia")
mostrar("check.sh", salida)
pedir(next(publicadas, None) is None, "y no publica ninguna otra salida")
for numero in (28, 5):
    pedir(verificar(propia, armar.armar(numero, TMP / f"q{numero}"))[0] == 0,
          f"acepta la misma entrega con el número {numero}")
with ThreadPoolExecutor(min(4, os.cpu_count() or 1)) as grupo:
    hechos = list(grupo.map(lambda c: verificar(c[1]), casos))
for (que, _, motivo), (codigo, salida) in zip(casos, hechos, strict=True):
    bien = codigo == 0 if motivo is None else (
        codigo == 1 and "FALLA" in salida and re.search(motivo, salida)
        and "Traceback" not in salida)
    pedir(bien, que)
    if not bien:
        print(salida)
pedir(huellas(quincena) == antes, "la quincena no cambia al correr ni al verificar")

if problemas:
    print("\nHay que arreglar:", *problemas, sep="\n- ")
    sys.exit(1)
print("\nTodo bien." + (" Falta la copia propia, que abre la web." if SIN_WEB else ""))
