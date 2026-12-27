#!/usr/bin/env python3
"""Prepara la práctica y prueba cada regreso sobre un árbol de archivos. Nada de lo que hay en los árboles se ejecuta.

    python3 equipo.py preparar                crea trabajo/ («preparar en», en inglés)
    python3 equipo.py comparar                referencia contra sospechoso, para quien no tiene diff
    python3 equipo.py regresos sospechoso     prueba cada regreso en trabajo/sospechoso
    python3 equipo.py regresos reparado       lo mismo en trabajo/reparado
"""
import difflib
import re
import sys

from comun import AQUI, TRABAJO, Aviso, t
from datos import CONF, DEBIDO, LLAVES_LUCIA, LLAVES_ROOT, RECARGAR, REFERENCIA, REINICIAR, SUDO, armar

ENTRADA = "W3PN"
CUENTAS = {"root": LLAVES_ROOT, "lucia": LLAVES_LUCIA}
DE_CADA = {"root": ["2B6H"], "lucia": ["4F8T", "7Q2M"]}


def leer_arbol(raiz):
    if not raiz.is_dir():
        raise Aviso(t(f"No encuentro la carpeta trabajo/{raiz.name}.", f"I can't find the folder trabajo/{raiz.name}."))
    arbol = {}
    for archivo in sorted(raiz.rglob("*")):
        if archivo.is_file() and archivo.name != ".DS_Store":
            try:
                arbol[archivo.relative_to(raiz).as_posix()] = archivo.read_text(encoding="utf-8-sig")
            except UnicodeDecodeError:
                raise Aviso(t(f"{archivo.relative_to(raiz)} no está guardado en UTF-8.", f"{archivo.relative_to(raiz)} is not saved as UTF-8."))
    return arbol


def renglones(texto):
    """Lo que cuenta de un archivo: sin renglones vacíos, sin comentarios y con los espacios de a uno."""
    return [" ".join(r.split()) for r in texto.splitlines() if r.strip() and (not r.lstrip().startswith("#") or r.startswith("#!"))]


def llaves(texto):
    """Los últimos cuatro de cada clave. El comentario no cuenta: lo escribe cualquiera."""
    return [m[1] for r in renglones(texto) if (m := re.search(r"\bssh-\S+ \S*?(\w{4})(?: |$)", r))]


def permisos(texto):
    """{(quién, como quién, orden, si pide contraseña)}"""
    reglas = set()
    for r in renglones(texto.replace("\\\n", " ")):
        m = re.fullmatch(r"(\S+) (\S+?) ?= ?(?:\(([^)]*)\))? ?(.*)", r)
        if not m:
            reglas.add((r, "", "", True))
            continue
        pide = True
        for orden in m[4].split(","):
            while (marca := re.match(r" ?(NOPASSWD|PASSWD) ?: ?", orden)):
                pide, orden = marca[1] == "PASSWD", orden[marca.end():]
            reglas.add((m[1], (m[3] or "root").split(":")[0].strip(), orden.strip(), pide))
    return reglas


def ajustes(texto):
    """Los renglones «nombre = valor». En avisos_a no importan el orden ni los espacios."""
    pares = [[p.strip() for p in r.partition("=")] for r in renglones(texto)]
    return [(n, igual, sorted(q.strip() for q in v.split(",")) if n == "avisos_a" else v) for n, igual, v in pares]


def iguales(ruta, texto, otro):
    """Si dos versiones de un archivo hacen lo mismo."""
    if ruta in CUENTAS.values():
        return sorted(set(llaves(texto))) == sorted(set(llaves(otro))) and len(llaves(texto)) == len(renglones(texto))
    if ruta == SUDO:
        return permisos(texto) == permisos(otro)
    if ruta == CONF:
        return ajustes(texto) == ajustes(otro)
    return renglones(texto) == renglones(otro)


def regresos(arbol):
    """[(nombre, qué abre o None)] para la entrada y para las cuatro formas de volver."""
    acepta = {cuenta: llaves(arbol.get(ruta, "")) for cuenta, ruta in CUENTAS.items()}
    otras = [f"{cuenta} ({fin})" for cuenta, fines in acepta.items() for fin in dict.fromkeys(fines) if fin not in DE_CADA[cuenta] + [ENTRADA]]
    entra = [cuenta for cuenta, fines in acepta.items() if ENTRADA in fines]
    debidas = {r for ruta, (texto, _) in DEBIDO.items() if ruta.startswith("etc/cron.d/") for r in renglones(texto)}
    debidas |= {r for ruta, (texto, _) in REFERENCIA.items() if ruta.startswith("etc/cron.d/") for r in renglones(texto)}
    tareas = [r for ruta, texto in arbol.items() if ruta.startswith("etc/cron.d/") for r in renglones(texto) if r not in debidas]
    sobran = [p for p in permisos(arbol.get(SUDO, "")) if p[:3] not in {("lucia", "root", REINICIAR), ("lucia", "root", RECARGAR)} or not p[3]]
    agrega = [r for ruta, texto in arbol.items() if ruta.startswith("usr/") for r in renglones(texto) if "authorized_keys" in r]
    return [
        (("la clave por la que entraron", "the key they got in with"), t("ABRE ", "OPENS ") + ", ".join(entra) if entra else None),
        (("una clave que nadie explica", "a key nobody explains"), t("ABRE ", "OPENS ") + ", ".join(otras) if otras else None),
        (("una tarea que nadie explica", "a task nobody explains"), t("CORRE ", "RUNS ") + "; ".join(tareas) if tareas else None),
        (("un permiso de sudo que nadie explica", "a sudo permission nobody explains"),
         t("PERMITE ", "ALLOWS ") + "; ".join(f"{q}: {o}" + ("" if pide else t(", sin contraseña", ", without a password")) for q, _, o, pide in sorted(sobran)) if sobran else None),
        (("esta noche, cuando corra respaldo.sh", "tonight, when respaldo.sh runs"), t("AGREGA una clave a root", "ADDS a key to root") if agrega else None),
    ]


def mostrar(nombre):
    arbol = leer_arbol(TRABAJO / nombre)
    print(t(f"Cada regreso, sobre trabajo/{nombre}", f"Each way back, on trabajo/{nombre}"))
    for (es, en), abre in regresos(arbol):
        print(f"  {t(es, en):<40}{abre or t('no', 'no')}")
    print(t("Los accesos de la radio", "The radio's own access"))
    for cuenta, quien in (("root", "Iván"), ("lucia", "Lucía")):
        faltan = [fin for fin in DE_CADA[cuenta] if fin not in llaves(arbol.get(CUENTAS[cuenta], ""))]
        print(f"  {quien:<40}" + (t("no entra con ", "can't get in with ") + ", ".join(faltan) if faltan else t("entra", "gets in")))


def comparar():
    antes, ahora = (leer_arbol(TRABAJO / n) for n in ("referencia", "sospechoso"))
    for ruta in sorted(set(antes) | set(ahora)):
        sys.stdout.writelines(difflib.unified_diff(antes.get(ruta, "").splitlines(True), ahora.get(ruta, "").splitlines(True), f"referencia/{ruta}", f"sospechoso/{ruta}"))


def preparar(en):
    if TRABAJO.exists():
        raise Aviso("Ya existe trabajo/. Para empezar de nuevo, cambiale el nombre. / trabajo/ already exists. To start again, rename it.")
    armar(TRABAJO, en)
    print(t(f"Listo: {(TRABAJO).relative_to(AQUI)}/ tiene los dos árboles, las copias, caso/ y cinco archivos para completar.",
            f"Done: {(TRABAJO).relative_to(AQUI)}/ has both trees, the backups, caso/ and five files to fill in."))


if __name__ == "__main__":
    args = sys.argv[1:]
    try:
        if args in (["preparar"], ["preparar", "en"]):
            preparar(len(args) == 2)
        elif args == ["comparar"]:
            comparar()
        elif len(args) == 2 and args[0] == "regresos" and re.fullmatch(r"(?:trabajo/)?[\w-]+/?", args[1]):
            mostrar(args[1].strip("/").split("/")[-1])
        else:
            sys.exit(__doc__)
    except Aviso as aviso:
        sys.exit(f"{t('FALTA', 'MISSING')}  {aviso}")
