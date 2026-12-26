"""Para mirar la semana que está en trabajo/. Uso: python3 semana.py consulta|alertas|probar|preguntas|respuesta"""
import sys
from pathlib import Path

import apoyo
from apoyo import Problema

USO = """Uso:
  python3 semana.py consulta "SELECT ..."   corre una consulta, o un archivo: consulta trabajo/unir.sql
  python3 semana.py alertas                 corre las tres reglas de trabajo/reglas/ sobre la semana
  python3 semana.py probar                  corre los casos de trabajo/pruebas.csv con esas reglas
  python3 semana.py preguntas               muestra las cuatro preguntas (preguntas en: in English)
  python3 semana.py respuesta               muestra la respuesta guardada (respuesta en: in English)"""


def tabla(nombres, filas):
    celdas = [["-" if c is None else str(c) for c in fila] for fila in filas]
    anchos = [max([len(n)] + [len(f[i]) for f in celdas]) for i, n in enumerate(nombres)]
    for fila in [nombres, ["-" * a for a in anchos]] + celdas:
        print("  ".join(c.ljust(a) for c, a in zip(fila, anchos)).rstrip())
    print(f"({len(filas)} fila{'' if len(filas) == 1 else 's'})")


def consulta(que):
    if que.lower().endswith(".sql"):
        try:
            que = Path(que).read_text(encoding="utf-8-sig")
        except OSError:
            raise Problema(f"no encuentro {que}") from None
    tabla(*apoyo.filas(apoyo.abrir(), que))


def las_alertas(con, sqls):
    """Una fila por alerta, en orden de hora."""
    lista = []
    for regla, sql in sqls.items():
        try:
            for ident, salida in apoyo.salidas(con, sql):
                fila = con.execute("SELECT hora, equipo, actor, origen, objeto FROM eventos WHERE id = ?", (ident,)).fetchone()
                if fila is None:
                    raise Problema(f"devolvió un id que no está en eventos: {ident}")
                lista.append((ident, regla, salida) + fila)
        except Problema as problema:
            raise Problema(f"{regla}: {problema}") from None
    return sorted(lista, key=lambda f: (f[3], f[0]))


def probar():
    mal = 0
    for regla, caso, espera, salio in apoyo.probar(apoyo.mis_reglas(), apoyo.leer_pruebas()):
        mal += espera != salio
        print(f"{'bien ' if espera == salio else 'FALLA'}  {regla}  {caso}: se espera {espera}" + ("" if espera == salio else f" y salió {salio}"))
    print(f"Fallan {mal}." if mal else "Pasan todos.")
    return 1 if mal else 0


def preguntas(idioma):
    for p in apoyo.la_respuesta()["preguntas"]:
        print(f"{p['numero']}. {p[idioma]}")


TEXTOS = {
    "es": dict(
        titulo="Respuesta de la semana número {numero}",
        real="Problema real: la cuenta {cuenta}, desde {origen}. Ningún permiso lo cubre; {casi} se le parece y falla por {por}.",
        por={"día": "el día", "equipo": "el equipo", "persona": "la identidad"},
        parecida="Actividad permitida que se le parece: la cubre {permiso}.",
        fallos="Muchos fallos y un ingreso, sin nada más. No tiene respuesta guardada.",
        dudosa="Caso dudoso: cuatro fallos y los mismos cuatro, repetidos.",
        regla="Regla que falla: {regla}. Su consulta {que}.",
        hueco="Hueco: {fuente} de {equipo}, desde {desde} hasta {hasta}. Las filas de señal son 168 porque hay un lote repetido.",
        tarde="No es un hueco: {fuente} de {equipo}, desde {desde} hasta {hasta}, llegó tarde y está completo.",
        preguntas="Preguntas: ", dice={}),
    "en": dict(
        titulo="Answer for week number {numero}",
        real="Real problem: account {cuenta}, from {origen}. No permission covers it; {casi} looks similar and fails on {por}.",
        por={"día": "the day", "equipo": "the machine", "persona": "the identity"},
        parecida="Allowed activity that looks like it: covered by {permiso}.",
        fallos="Many failures and a login, with nothing else. It has no saved answer.",
        dudosa="Doubtful case: four failures and the same four, repeated.",
        regla="Rule that fails: {regla}. Its query {que}.",
        hueco="Gap: {fuente} on {equipo}, from {desde} to {hasta}. There are 168 signal rows because a batch is repeated.",
        tarde="Not a gap: {fuente} on {equipo}, from {desde} to {hasta}, arrived late and is complete.",
        preguntas="Questions: ", dice={"sí": "yes", "no se puede saber": "cannot be known"}),
}


def respuesta(idioma):
    import reglas
    r, t = apoyo.la_respuesta(), TEXTOS[idioma]
    ids = {h: ", ".join(resumen(papel, lista) for papel, lista in papeles.items()) for h, papeles in r["historias"].items()}
    print(t["titulo"].format(**r) + "\n")
    print(t["real"].format(cuenta=r["cuenta"], origen=r["origen"], casi=r["casi"][0], por=t["por"][r["casi"][1]]))
    print("  " + ids["real"])
    print(t["parecida"].format(**r) + "\n  " + ids["parecida"])
    print(t["fallos"] + "\n  " + ids["fallos"])
    print(t["dudosa"] + "\n  " + ids["dudosa"])
    print(t["regla"].format(regla=r["regla"], que=reglas.FALLAS[r["regla"], r["falla"]][1 if idioma == "es" else 2]))
    print(t["hueco"].format(**r["hueco"]))
    print(t["tarde"].format(**r["tarde"]))
    print(t["preguntas"] + "; ".join(f"{p['numero']}, {t['dice'].get(p['respuesta'], p['respuesta'])}" for p in r["preguntas"]) + ".")


def resumen(papel, lista):
    return f"{papel} {lista[0]}" if len(lista) == 1 else f"{papel} {lista[0]} … {lista[-1]} ({len(lista)})"


def main(argumentos):
    orden, resto = (argumentos[0] if argumentos else ""), argumentos[1:]
    idioma = "en" if resto[:1] == ["en"] else "es"
    if orden == "consulta" and len(resto) == 1:
        consulta(resto[0])
    elif orden == "alertas":
        tabla(["id", "regla", "salida", "hora", "equipo", "actor", "origen", "objeto"], las_alertas(apoyo.abrir(), apoyo.mis_reglas()))
    elif orden == "probar":
        return probar()
    elif orden == "preguntas":
        preguntas(idioma)
    elif orden == "respuesta":
        respuesta(idioma)
    else:
        print(USO)
        return 1
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv[1:]))
    except Problema as problema:
        sys.exit(f"Problema: {problema}")
