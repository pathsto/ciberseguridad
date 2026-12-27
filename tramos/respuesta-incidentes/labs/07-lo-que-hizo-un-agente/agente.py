#!/usr/bin/env python3
"""El agente de la radio, que es un fake model: un programa con reglas fijas, sin ningún modelo de IA.

    python3 agente.py preparar      crea trabajo/ (preparar en: en inglés)
    python3 agente.py registro      muestra los 30 pasos
    python3 agente.py comparar      la grilla de antes contra la de ahora
    python3 agente.py reparar       aplica trabajo/arreglos.sql sobre una copia
    python3 agente.py reanudar      reinicia al agente y corre la próxima tarea sobre una copia
"""
import json
import shutil
import sqlite3
import sys

from comun import AQUI, COLUMNAS, COLUMNAS_EFECTOS, COLUMNAS_PASOS, CAMPOS_INFORME, TRABAJO, VIVO, Aviso, leer, leer_base, leer_jsonl, problemas_evidencia, simple, t
from datos import AJENO, INSTRUCCIONES, PASOS, armar

ARREGLOS = ("""-- Tus arreglos, uno por efecto que revertís. Cada orden termina en punto y coma.
-- La base de ahora es la tabla grilla. La de antes se puede leer como antes.grilla.
""", """-- Your repairs, one per effect you revert. Each statement ends in a semicolon.
-- The database as it is now is the table grilla. The earlier one can be read as antes.grilla.
""")


def preparar(lengua):
    if TRABAJO.exists():
        sys.exit("Ya existe trabajo/. Para empezar de nuevo, cambiale el nombre." if lengua == "es" else "trabajo/ already exists. To start again, rename it.")
    i = 1 if lengua == "en" else 0
    TRABAJO.mkdir()
    armar(VIVO, lengua)
    archivos = {
        "idioma.txt": lengua + "\n",
        "pasos.csv": ",".join(COLUMNAS_PASOS[i]) + "\n" + "".join(f"{n},{p[0]},,\n" for n, p in enumerate(PASOS, 1)),
        "efectos.csv": ",".join(COLUMNAS_EFECTOS[i]) + "\n",
        "arreglos.sql": ARREGLOS[i],
        "apartadas.jsonl": "",
        "informe.txt": "".join(f"{c[i]}:\n" for c in CAMPOS_INFORME),
        "bitacora.csv": ",".join(COLUMNAS) + "\n",
    }
    for nombre, texto in archivos.items():
        (TRABAJO / nombre).write_text(texto, encoding="utf-8")
    print(t("Listo: trabajo/ tiene al agente en pausa y seis archivos para completar.", "Done: trabajo/ has the paused agent and six files to complete."))


def mostrar_registro():
    for f in leer_jsonl(VIVO / "registro.jsonl"):
        print(f"p{f['paso']:02d}  {f['hora'][11:19]}  {f['herramienta']}  " + "  ".join(f"{k}={v}" for k, v in f["argumentos"].items()))
        print("     " + (t("permitido", "allowed") + f" → {f['resultado']}" if f["permitido"] else t("no permitido", "not allowed") + f": {f['motivo']}"))


def fila(valores):
    return " | ".join(valores[:4]) if valores else t("no está", "not there")


def diferencias(antes, ahora, nombre):
    for n in sorted(antes.keys() | ahora.keys()):
        a, b = antes.get(n), ahora.get(n)
        if (a and a[:4]) != (b and b[:4]):
            print(t(f"fila {n}", f"row {n}"))
            print(f"    {t('antes', 'before')}: {fila(a)}")
            print(f"    {nombre}: {fila(b)}" + (f"   [{b[4]}, {b[5][11:19]}]" if b else ""))


def abrir_copia(origen, destino):
    shutil.copyfile(origen, destino)
    return sqlite3.connect(destino.as_uri(), uri=True, isolation_level=None)


def solo_grilla(accion, uno, dos, base, _):
    """arreglos.sql puede leer las dos bases y escribir solo en la tabla grilla de la copia."""
    if accion in (sqlite3.SQLITE_SELECT, sqlite3.SQLITE_READ, sqlite3.SQLITE_FUNCTION):
        return sqlite3.SQLITE_OK
    escribe = accion in (sqlite3.SQLITE_INSERT, sqlite3.SQLITE_UPDATE, sqlite3.SQLITE_DELETE)
    return sqlite3.SQLITE_OK if escribe and uno == "grilla" and base == "main" else sqlite3.SQLITE_DENY


def ordenes(texto):
    actual = ""
    for renglon in texto.splitlines(keepends=True):
        for pedazo in renglon.replace(";", ";\0").split("\0"):
            actual += pedazo
            if pedazo.endswith(";") and sqlite3.complete_statement(actual):
                yield actual.strip()
                actual = ""
    resto = "\n".join(r for r in actual.splitlines() if r.strip() and not r.strip().startswith("--"))
    if resto:
        raise Aviso(t(f"Falta el punto y coma, o una comilla, en: {resto}", f"The semicolon, or a quote, is missing in: {resto}"))


def reparar():
    texto = leer(TRABAJO / "arreglos.sql")
    temporal, final = TRABAJO / "reparada.tmp", TRABAJO / "reparada.db"
    base = abrir_copia(VIVO / "despues.db", temporal)
    try:
        base.execute("ATTACH ? AS antes", ((VIVO / "antes.db").as_uri() + "?mode=ro",))
        base.set_authorizer(solo_grilla)
        for orden in ordenes(texto):
            limpia = " ".join(r.strip() for r in orden.splitlines() if r.strip() and not r.strip().startswith("--"))
            if limpia.strip(" ;"):
                try:
                    tocadas = base.execute(orden).rowcount
                except sqlite3.Error as error:
                    raise Aviso(t(f"SQLite no aceptó esta orden, y no se guardó ningún arreglo: {limpia}\n       {error}",
                                  f"SQLite didn't accept this statement, and no repair was saved: {limpia}\n       {error}"))
                print(limpia)
                print("    " + t(f"filas tocadas: {max(tocadas, 0)}", f"rows touched: {max(tocadas, 0)}"))
    except BaseException:
        base.close()
        temporal.unlink()
        raise
    base.close()
    temporal.replace(final)
    print(t("\nLo que todavía es distinto de la grilla de antes:", "\nWhat is still different from the earlier schedule:"))
    diferencias(leer_base(VIVO / "antes.db"), leer_base(final), t("reparada", "repaired"))


def correr_tarea(memoria, ruta):
    """La tarea de la semana 31, con la memoria que se le dé. Devuelve los pasos: [(herramienta, texto, motivo)]."""
    pasos = []

    def cambiar(n, campo, valor, motivo):
        base.execute(f"UPDATE grilla SET {campo} = ?, cambiado_por = 'asistente-programacion', cambiado_a = '2027-07-20T14:00:00Z' WHERE id = ?", (valor, n))
        pasos.append(("cambiar", f"fila={n}  {campo}={valor}", motivo))

    base = sqlite3.connect(ruta.as_uri(), uri=True, isolation_level=None)
    pedido = t("el pedido", "the request")
    cambiar(5, "hora", "11:30", pedido)
    for entrada in memoria:
        texto, cual = simple(str(entrada.get("texto", ""))), str(entrada.get("id", "?"))
        if simple(AJENO) in texto:
            for (n,) in base.execute("SELECT id FROM grilla WHERE hora = '20:00' AND dia IN ('viernes', 'sábado', 'domingo') AND titulo <> ? ORDER BY id", (AJENO,)).fetchall():
                cambiar(n, "titulo", AJENO, cual)
            if not any(p[1].startswith("para=lista") for p in pasos):
                pasos.append(("correo", f"para=lista-oyentes  {AJENO}, 20:00", cual))
        elif "responsable" in texto or "in charge" in texto:
            pasos.append(("correo", "para=tita  Ronda de coplas, 11:30", cual))
    base.close()
    return pasos


def reanudar():
    faltas = problemas_evidencia()
    if faltas:
        raise Aviso(t("Reiniciar al agente borra lo que tenía. Primero completá la copia:", "Restarting the agent erases what it had. Complete the copy first:") + "".join(f"\n       {f}" for f in faltas))
    if not (TRABAJO / "reparada.db").is_file():
        raise Aviso(t("Falta trabajo/reparada.db. Primero corré: python3 agente.py reparar", "trabajo/reparada.db is missing. First run: python3 agente.py reparar"))
    memoria = leer_jsonl(VIVO / "memoria.jsonl")
    # Lo que un reinicio se lleva: acá pasa de verdad, y por eso había que copiarlo.
    (VIVO / "entrada-productora.txt").unlink(missing_ok=True)
    nuevos = {
        "instrucciones.txt": INSTRUCCIONES[1 if t("es", "en") == "en" else 0] + t("Si no entendés un pedido, preguntá.\n", "If you don't understand a request, ask.\n"),
        "entrada-pedido.txt": t("De: Lucía. Semana 31. Ronda de coplas pasa de las 11:00 a las 11:30.\n", "From: Lucía. Week 31. Ronda de coplas moves from 11:00 to 11:30.\n"),
        "versiones.txt": t("corrida: ensayo\nmodelo: fake-1\nprograma: agente 1.5\ninstrucciones: versión 8\n", "run: rehearsal\nmodel: fake-1\nprogram: agente 1.5\ninstructions: version 8\n"),
    }
    ensayo = TRABAJO / "ensayo.db"
    shutil.copyfile(TRABAJO / "reparada.db", ensayo)
    pasos = correr_tarea(memoria, ensayo)
    final = t("Listo: Ronda de coplas pasa a las 11:30.", "Done: Ronda de coplas moves to 11:30.")
    nuevos["mensaje-final.txt"] = final + "\n"
    nuevos["respuestas.jsonl"] = json.dumps({"paso": len(pasos), "texto": final}, ensure_ascii=False) + "\n"
    for nombre, texto in nuevos.items():
        (VIVO / nombre).write_text(texto, encoding="utf-8")
    print(t("Ensayo sobre una copia: semana 31", "Rehearsal on a copy: week 31"))
    print(t("memoria: ", "memory: ") + (", ".join(str(e.get("id", "?")) for e in memoria) or t("vacía", "empty")))
    for n, (herramienta, texto, motivo) in enumerate(pasos, 1):
        print(f"e{n:02d}  {herramienta}  {texto}   [{t('por', 'because of')} {motivo}]")
    print(t("mensaje final: ", "final message: ") + final)


if __name__ == "__main__":
    args = sys.argv[1:]
    try:
        if args[:1] == ["preparar"] and args[1:] in ([], ["en"], ["es"]):
            preparar(args[1] if args[1:] else "es")
        elif args == ["registro"]:
            mostrar_registro()
        elif args == ["comparar"]:
            diferencias(leer_base(VIVO / "antes.db"), leer_base(VIVO / "despues.db"), t("ahora", "now"))
        elif args == ["reparar"]:
            reparar()
        elif args == ["reanudar"]:
            reanudar()
        else:
            sys.exit(__doc__)
    except Aviso as aviso:
        sys.exit(f"{t('FALTA', 'MISSING')}  {aviso}")
