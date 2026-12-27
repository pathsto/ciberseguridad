"""Para quien mantiene la clase: python3 probar.py CARPETA_TEMPORAL CARPETA_DE_LA_CLASE. Los números son fijos: no hay azar sin semilla."""
import csv
import json
import re
import shutil
import subprocess
import sys
from datetime import datetime
from pathlib import Path

LAB, CLASE = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
sys.path.insert(0, str(LAB))
import disco  # noqa: E402
from accesos import Accesos  # noqa: E402
from comun import COLUMNAS, COLUMNAS_LINEA, EXPEDIENTE, hora  # noqa: E402
from escena import COPIAS, HORAS, LLAVES_MOSTRADOR, LLAVES_ROOT, RESPALDO, Escena, f, z  # noqa: E402
from leer import Imagen  # noqa: E402
from respuesta import respuesta  # noqa: E402

TRABAJO, SOLUCION = LAB / "trabajo", LAB / "solucion"
SIN_NOTA = "vos,decision,declarar,no se sabe hasta donde llego,m3,"


def correr(*args, mal=False, programa="incidente.py"):
    r = subprocess.run([sys.executable, "-B", programa, *args], cwd=LAB, capture_output=True, text=True, encoding="utf-8", timeout=60)
    salida = r.stdout + r.stderr
    if (r.returncode != 0) != mal or "Traceback" in salida:
        sys.exit(f"{programa} {' '.join(args)}: salió con {r.returncode}\n{salida}")
    return salida


def pedir(condicion, que):
    if not condicion:
        sys.exit(f"MAL: {que}")


def tabla(nombre, filas, separador=","):
    with open(TRABAJO / nombre, "w", encoding="utf-8", newline="") as archivo:
        csv.writer(archivo, delimiter=separador).writerows(filas)


def anotar(n, renglon_vacio=False):
    with open(TRABAJO / "bitacora.csv", "a", encoding="utf-8") as archivo:
        archivo.write(f"{n},2027-11-11T13:00:00Z,2027-11-11T13:0{n}:00Z,{SIN_NOTA}\n" + "\n" * renglon_vacio)


def empezar(numero, en, medidas=("mirar", "pausar-agente", "apagar", "copiar")):
    shutil.rmtree(TRABAJO, ignore_errors=True)
    correr("preparar", str(numero), *(["en"] if en else []))
    return correr("entrega", "1") + "".join(correr("actuar", m) for m in medidas)


def citas(nombres, en, salida):
    """Cada renglón de una salida citada en la clase tiene que salir de verdad. La bitácora de Omar es un texto de la clase."""
    for texto in CLASE.glob("*.md"):
        if texto.name.endswith(".en.md") != en or not texto.name.startswith(nombres):
            continue
        for bloque in re.findall(r"^ *```text\n(.*?)^ *```", texto.read_text(encoding="utf-8"), re.S | re.M):
            for renglon in bloque.splitlines():
                pedir(renglon.strip() in salida or re.match(r"\d,2027-11-1", renglon), f"{texto.name} muestra algo que no sale: {renglon}")


# --- La solución publicada, entrega por entrega.

def publicada(en):
    casa = SOLUCION / ("en" if en else "es")
    entradas = (casa / "bitacora.csv").read_text(encoding="utf-8").splitlines(keepends=True)
    salida = empezar(13, en)
    for n, hasta in ((2, 6), (3, 11), (4, 14)):
        (TRABAJO / "bitacora.csv").write_text("".join(entradas[:hasta + 1]), encoding="utf-8")
        salida += correr("entrega", str(n))
    shutil.copy(TRABAJO / "entrega-2/original.img", TRABAJO / "copia.img")
    for archivo in casa.iterdir():
        shutil.copy(archivo, TRABAJO)
    salida += "".join(correr("ver", c) for c in COPIAS)
    shutil.copytree(SOLUCION / "reparado", TRABAJO / "reparado")
    salida += correr("restaurar", "copia-10")
    imagen = "trabajo/copia.img"
    salida += "".join(correr("buscar", imagen, p, programa="leer.py") for p in ("203.0.113", "K4WZ", "sincronizar-horas")) + correr("libres", imagen, programa="leer.py")
    fechas = correr("fls", imagen, programa="leer.py")
    (TRABAJO / "fechas.txt").write_text(fechas, encoding="utf-8")
    salida += correr("mactime", "trabajo/fechas.txt", programa="leer.py")
    final = correr(programa="revisar.py")
    pedir("mirá" not in final and "look" not in final, f"la solución publicada tiene avisos:\n{final}")
    hash_ = json.loads((TRABAJO / ".estado.json").read_text())["sha256"]
    pedir(hash_[:8] in "".join(entradas) and hash_[-4:] in "".join(entradas), f"el hash de la bitácora publicada no es {hash_}")
    salida += final + correr("respuesta")
    citas(("practica", "solucion"), en, salida)
    print(f"  la solución publicada pasa, sin avisos ({casa.name})")


# --- Entregas que arma la prueba, con lo que sabe del incidente.

def plan(e, orden):
    robadas, t = e.robadas(), lambda v: {"crear": "create", "entregar": "hand over", "anular": "revoke", "cambiar": "reset", "cerrar": "close"}[v] if e.en else v
    pasos = []
    for c in ["ssh-vieja", "contrasena-soporte"]:
        pasos.append(("anular", c))
    for c in ("contrasena-mostrador", "contrasena-lucia"):
        if c in robadas:
            pasos.append(("cambiar", c))
    if "sesion-lucia" in robadas:
        pasos.append(("cerrar", "sesion-lucia"))
    resto = [c for c in ("ssh-tareas", "token-cobros", "token-agente", "clave-copias") if c in robadas]
    if orden:  # Primero se anula todo y después se entrega: también cierra, con un corte más largo.
        pasos += [("crear", c) for c in resto] + [("anular", c) for c in resto] + [("entregar", c) for c in resto]
    else:
        pasos += [(v, c) for c in resto for v in ("crear", "entregar", "anular")]
    return "".join(f"{i}. {t(v)} {c}\n" if orden else f"{t(v)} {c}\n" for i, (v, c) in enumerate(pasos, 1))


def completar(e, otra):
    """Una entrega válida. Con `otra`, distinta en todo lo que puede ser distinto."""
    t, separador = e.t, ";" if otra else ","
    tabla("agenda.csv", [("socio", "dia")] + [(s, d.upper() if otra else d) for s, d in (reversed(list(e.agenda_bien.items())) if otra else e.agenda_bien.items())], separador)
    (TRABAJO / "memoria.jsonl").write_text("\n".join(json.dumps(m, ensure_ascii=otra) for m in (e.memoria[2::-1] if otra else e.memoria[:3])), encoding="utf-8")
    (TRABAJO / "plan.txt").write_text(plan(e, otra), encoding="utf-8")
    shutil.copytree(TRABAJO / "entrega-4/referencia", TRABAJO / "reparado")
    for ruta, (contenido, *_) in e.arbol("debido").items():
        destino = TRABAJO / "reparado" / ruta
        destino.parent.mkdir(parents=True, exist_ok=True)
        if ruta == LLAVES_ROOT:
            contenido = "".join(r + "\n" for r in contenido.splitlines() if "R8TD" not in r)
        destino.write_text(("# revisado\n\n" + contenido) if otra and not contenido.startswith("#!") else contenido, encoding="utf-8")
    buenas = [i for i in range(e.k) if i != e.rota]
    copia = COPIAS[buenas[0] if otra else buenas[-1]]
    filas = [("numero", "decision", "por_que")]
    for o in e.operaciones:
        if o[0] == e.dudosa:
            d = t("dudosa", "doubtful")
        elif o[0] == e.cuota_ajena:
            d = t("no cargar", "don't load") if otra else t("no-cargar", "do-not-load")
        elif o[1] <= HORAS[copia]:
            d = t("ya está", "already there") if otra else t("ya-esta", "already-there")
        else:
            d = t("cargar", "load")
        filas.append((o[0], d, "x"))
    tabla("decisiones.csv", filas, separador)
    correr("restaurar", copia)
    # La línea: la entrada, si se puede saber, y lo que quedó, por sus fechas.
    imagen = Imagen(TRABAJO / "entrega-2/original.img")
    auth = next(imagen.contenido(n).decode() for r, n, _ in imagen.recorrer() if r == "/var/log/auth.log")
    entrada = [r for r in auth.splitlines() if "Accepted" in r and e.origen in r]
    pedir(bool(entrada) == bool(e.entrada), f"{e.numero}: la entrada tiene que verse solo si se puede saber")
    linea = [COLUMNAS_LINEA] + [(z(e.sesion_e), "entran", "/var/log/auth.log", r, "x", "x") for r in entrada[:1]]
    for lugar, cuando in sorted(e.creados.items(), key=lambda c: c[1]):
        ruta = {"tarea": f"etc/cron.d/{e.programa}", "clave": LLAVES_MOSTRADOR, "sudo": "etc/sudoers.d/socios", "respaldo": RESPALDO}[lugar]
        linea.append((z(cuando), "cambia", "fechas" if not e.en else "dates", "/" + ruta, "x", "x"))
    for fuente, cita in (("registro.jsonl", e.pasos[e.p_salida - 1]["hora"]), ("operaciones.csv", e.origen)):  # Un texto de una entrega también es una fuente.
        linea.append(("2027-11-12T12:00:00Z", "se cita", fuente, cita, "x", "x"))
    tabla("linea.csv", [(i or "numero", *r[(0 if i else 1):]) for i, r in enumerate(linea)], separador)
    (TRABAJO / "expediente.txt").write_text("".join(f"{c[e.en]}: {t('no se sabe', 'not known')}\n" for c in EXPEDIENTE), encoding="utf-8")


def armada(numero, en, otra=False):
    e = Escena(numero, en)
    empezar(numero, en, ("pausar-agente", "aislar", "mirar", "quitar-corriente", "copiar") if otra else ("mirar", "apagar", "copiar"))
    for n in (2, 3, 4):
        anotar(n - 1, renglon_vacio=otra)
        salida = correr("entrega", str(n))
        if n == 2:
            pedir(("[m9]" in salida) == (not otra), "el aviso de las 13:20 sale solo si el agente no estaba en pausa")
    completar(e, otra)
    final = correr(programa="revisar.py")
    pedir("mirá" not in final and "look" not in final, f"{numero}: una entrega válida tiene avisos\n{final}")
    todo = correr("respuesta")
    if numero == 20:  # El incidente del error plantado.
        imagen = "trabajo/entrega-2/original.img"
        (TRABAJO / "fechas.txt").write_text(correr("fls", imagen, programa="leer.py"), encoding="utf-8")
        accesos = correr("buscar", imagen, "sshd", programa="leer.py")
        pedir("2027-11-11T08:54:33" in accesos.splitlines()[0], "auth.log del 20 empieza en otro lado")
        citas(("error",), en, (TRABAJO / "entrega-1/volatil.txt").read_text(encoding="utf-8") + accesos + correr("mactime", "trabajo/fechas.txt", programa="leer.py") + "".join(correr("ver", c) for c in COPIAS)
              + (TRABAJO / "entrega-3/agente/registro.jsonl").read_text(encoding="utf-8") + final)
    pedir((TRABAJO / "expediente-cerrado.txt").is_file() and ("NO SE PUEDE" in todo or "CAN'T BE KNOWN" in todo) == (e.entrada is None), f"{numero}: la respuesta")
    return e


# --- Lo que tiene que cumplir cualquier número.

def incidentes(numeros):
    e2fsck = shutil.which("e2fsck") or next((r for r in ("/usr/sbin/e2fsck", "/sbin/e2fsck") if Path(r).is_file()), None)
    entradas, probados = set(), 0
    for n in numeros:
        e, otra = Escena(n), Escena(n)
        pedir(respuesta(e) == respuesta(otra) and e.operaciones == otra.operaciones, f"{n}: el mismo número da otra cosa")
        pedir(respuesta(e).keys() == respuesta(Escena(n, True)).keys() and all(len(a) == len(b) for a, b in zip(respuesta(e).values(), respuesta(Escena(n, True)).values())), f"{n}: español e inglés no coinciden")
        for ventana in (e.ventana, e.ventana_corta):
            pedir(ventana[0] < z(e.alterado_en) < ventana[1], f"{n}: el dato no cambió dentro de la ventana")
        pedir(e.rota not in (e.buena, e.mala) and e.buena < e.k <= e.mala, f"{n}: las copias")
        a = Accesos(e.inventario, e.robadas())
        pedir(all(a.abre(c) for c in e.robadas()), f"{n}: una credencial expuesta no abre nada")
        ruta, fin = LAB / "prueba.img", f("2027-11-11T13:20:00Z")
        disco.construir(*(lambda d: (d[0], ruta, d[1]))(e.disco(fin, True)))
        imagen = Imagen(ruta)
        textos = {r: imagen.contenido(i).decode() for r, i, tipo in imagen.recorrer() if tipo == "r"}
        for r, (contenido, *_) in e.arbol("sospechoso").items():
            pedir(textos["/" + r] == contenido, f"{n}: {r} no es igual en la imagen y en la entrega 4")
        horas = [datetime.fromisoformat(x.split()[0]) for x in textos["/var/log/auth.log"].splitlines()]
        pedir(horas == sorted(horas), f"{n}: auth.log está desordenado")
        if e2fsck and probados < 12:
            r = subprocess.run([e2fsck, "-fn", str(ruta)], capture_output=True, text=True, timeout=60)
            pedir(r.returncode == 0, f"{n}: e2fsck encontró algo\n{r.stdout}{r.stderr}")
            probados += 1
        entradas.add(e.entrada)
        ruta.unlink()
    pedir(len(entradas) == 4, f"faltan entradas: {entradas}")
    print(f"  {len(numeros)} incidentes cumplen lo que dice su respuesta. e2fsck revisó {probados} imágenes")


# --- Lo que revisar.py y las entregas tienen que rechazar.

def rechazos():
    empezar(13, False, ())
    for args, dice in ((("entrega", "3"), "Primero va la entrega 2"), (("entrega", "2"), "Antes de pedir más"), (("actuar", "copiar"), "Iván no copió"),
                       (("respuesta",), "Todavía faltan entregas"), (("preparar", "13"), "Ya existe trabajo/"), (("actuar", "volar"), "No conozco")):
        pedir(dice in correr(*args, mal=True), f"{args} tenía que decir «{dice}»")
    anotar(1)
    pedir("todavía nadie lo copió" in correr("entrega", "2", mal=True), "la segunda entrega pide la copia")
    publicada(False)
    malos = [
        ("plan.txt", "anular ssh-tareas\n", "", "ssh-tareas: todavía ABRE"),
        ("plan.txt", "crear ssh-tareas\nentregar ssh-tareas\nanular ssh-tareas\n", "", "consigue la nueva token-cobros"),
        ("plan.txt", "entregar token-agente\n", "", "asistente-socios se quedó sin"),
        ("plan.txt", "cambiar contrasena-mostrador", "crear contrasena-mostrador", "se cambia en un solo paso"),
        ("agenda.csv", "12,viernes", "12,martes", "cambiaste algo que estaba bien: 12"),
        ("agenda.csv", "28,jueves", "28,nunca", "1 recordatorio sigue"),
        ("decisiones.csv", "210,no-cargar", "210,cargar", "la cuota Amiga vale 1750"),
        ("decisiones.csv", "211,dudosa", "211,cargar", "nadie confirmó: 211"),
        ("decisiones.csv", "212,cargar", "212,ya-esta", "faltan pagos confirmados: 212"),
        ("bitacora.csv", "2027-11-11T13:07:00Z", "2027-11-11T13:03:00Z", "es anterior a la de la entrada de arriba"),
        ("bitacora.csv", "Todavía no hay nada que lo muestre,", "Todavía no hay nada que lo muestre,9", "número de una entrada anterior"),
        ("reparado/" + LLAVES_ROOT, "ssh-ed25519 EJEMPLO-CLAVE-3J5V ivan@notebook-ivan", "ssh-ed25519 EJEMPLO-CLAVE-K4WZ ivan@notebook-ivan", "nadie explica, K4WZ, ABRE root"),
        ("reparado/" + RESPALDO, "+7", "+5", "falta algo que estaba en la referencia"),
        ("linea.csv", "Accepted password for mostrador", "Entró mostrador", "mirá"),
        ("linea.csv", "203.0.113.133:443", "203.0.113.134:443", "mirá  no encontré la cita de 10 en"),
        ("bitacora.csv", "6,2027-11-11T13:20:00Z", "\n6,2027-11-11T13:21:00Z", "mirá  cambiaste entradas anteriores a la última entrega (6)"),
    ]
    for archivo, antes, despues, dice in malos:
        ruta = TRABAJO / archivo
        original = ruta.read_text(encoding="utf-8")
        pedir(antes in original, f"{archivo} no dice «{antes}»")
        ruta.write_text(original.replace(antes, despues), encoding="utf-8")
        if archivo == "decisiones.csv":
            correr("restaurar", "copia-10")
        salida = correr(programa="revisar.py", mal=not dice.startswith("mirá"))
        pedir(dice in salida, f"{archivo} con «{despues}» tenía que decir «{dice}»\n{salida}")
        ruta.write_text(original, encoding="utf-8")
        if archivo == "decisiones.csv":
            correr("restaurar", "copia-10")
    for copia, dice in (("copia-09", "no abre"), ("copia-12", "no es una copia")):
        pedir(dice in correr("restaurar", copia, mal=True), f"restaurar desde {copia}")
    correr("restaurar", "copia-11")
    pedir("Sostén vale 600" in correr(programa="revisar.py", mal=True), "restaurar desde una copia alterada")
    correr("restaurar", "copia-10")
    ajena = TRABAJO / "reparado/etc/cron.d/sincronizar-horas"
    shutil.copy(TRABAJO / "entrega-4/sospechoso/etc/cron.d/sincronizar-horas", ajena)
    pedir("ningún trabajo" in correr("accesos", programa="revisar.py", mal=True), "una tarea ajena en reparado/")
    ajena.unlink()
    (TRABAJO / "copia.img").chmod(0o644)
    with open(TRABAJO / "copia.img", "ab") as archivo:
        archivo.write(b"x")
    pedir("es distinta" in correr("hash", programa="revisar.py", mal=True), "una copia cambiada")
    print(f"  {len(malos) + 4} entregas con errores se rechazan o se marcan")


pedir(len(COLUMNAS) == 9 and hora("2027-11-11T13:05Z"), "las columnas")
incidentes(range(1, 61))
vistas = [armada(n, en, otra) for n, en, otra in ((13, False, True), (13, True, False), (1, False, False), (2, True, True), (5, False, True), (7, True, False), (20, False, False), (20, True, False), (33, True, True))]
pedir({e.entrada for e in vistas} == {"ssh-vieja", "contrasena-mostrador", "contrasena-soporte", None}, "faltan entradas entre las entregas")
print(f"  {len(vistas)} entregas válidas distintas pasan")
publicada(True)
rechazos()
