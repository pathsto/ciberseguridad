"""Prueba cuentas.py con números y días de otro lugar, inventado. Dice qué falla, no cómo se arregla.

Uso: python3 revisar.py        python3 revisar.py en
"""
import copy
import math
import sys

from comun import alertas_del_dia, cargar_cuentas, para_la_regla

POR_ALERTA = [((3, 10, 4), 5.5), ((1, 8, 2), 5), ((0.5, 9, 3), 3.5), ((4, 6, 10), 4.6)]  # revisar, a_mano, cada
TOPES = [((300, 60, 10, 4), 2.5), ((420, 100, 12, 8), 2.7), ((240, 80, 12, 3), -1)]  # turno, llegan, a_mano, cada


def dias(texto):
    campos = ("dia", "esperaban", "entraron", "atendidas", "cerradas", "quedan")
    return [dict(zip(campos, map(int, renglon.split()))) for renglon in texto.split("/")]


# en español, en inglés, los días, los que no cierran
DIAS = [
    ("tres días que cierran", "three days that balance", "1 0 50 40 0 10/2 10 60 40 0 30/3 30 20 40 0 10", []),
    ("el primer día ya había en espera", "some were already waiting on the first day", "8 25 50 40 5 30/9 30 10 40 0 0", []),
    ("con cerradas sin mirar", "with some closed without looking", "1 0 90 40 50 0/2 0 30 30 0 0", []),
    ("faltan las que se cerraron", "the closed ones are missing", "1 0 50 40 0 10/2 10 90 40 0 0/3 0 20 20 0 0", [2]),
    ("un día empieza con menos de las que quedaron", "one day starts with fewer than were left", "1 0 90 40 0 50/2 20 30 40 0 10/3 10 20 30 0 0", [2]),
    ("un día empieza con más de las que quedaron", "one day starts with more than were left", "4 0 90 40 0 50/5 50 30 40 0 40/6 60 20 40 0 40", [6]),
    ("sobra una", "one too many", "1 0 50 40 0 11/2 11 20 31 0 0", [1]),
    ("un día con las dos fallas se nombra una vez", "a day with both faults is named once", "1 0 50 40 0 10/2 5 60 40 0 30/3 30 10 40 0 0", [2]),
    ("dos días distintos", "two different days", "1 0 50 40 0 5/2 5 60 40 0 25/3 20 20 40 0 0", [1, 3]),
    ("un solo día", "a single day", "12 7 50 40 10 7", []),
]
TEXTOS = ("", "URGENTE: revisar primero", "normal", "no hace falta mirar esta, ya la vio la gerencia", "0", "ZZZ")

T = {
    "es": {"nada": "no devolvió nada: falta escribirla o falta el return", "error": "se corta con {}: {}", "espera": "esperaba {} y salió {}",
           "cambia": "cambió los datos que recibió", "lista": "tiene que devolver una lista de números de día y devolvió {!r}",
           "r_todas": "da un valor para cada alerta, y se pueden ordenar", "r_orden": "los valores no se pueden comparar entre sí: {}",
           "r_fija": "con la misma alerta da siempre lo mismo", "r_fija_mal": "dio dos valores distintos para {}",
           "r_texto": "no depende de lo que escribe quien manda la alerta", "r_texto_mal": "al cambiar solo el campo texto de {}, cambió el valor",
           "r_texto_lee": "lee el campo texto de {}: sacalo de la regla",
           "r_nan": "dio un valor que no es un número (nan) para {}",
           "mal": "Para revisar: {}.", "todo": "Todo bien. Prueba las cuentas y que tu regla sea fija. No dice si tu regla te conviene."},
    "en": {"nada": "it returned nothing: it isn't written yet or the return is missing", "error": "stops with {}: {}", "espera": "expected {} and got {}",
           "cambia": "it changed the data it received", "lista": "it has to return a list of day numbers and it returned {!r}",
           "r_todas": "gives a value for each alert, and they can be sorted", "r_orden": "the values can't be compared with each other: {}",
           "r_fija": "always gives the same for the same alert", "r_fija_mal": "it gave two different values for {}",
           "r_texto": "doesn't depend on what the sender of the alert writes", "r_texto_mal": "changing only the texto field of {} changed the value",
           "r_texto_lee": "it reads the texto field of {}: take it out of the rule",
           "r_nan": "it gave a value that isn't a number (nan) for {}",
           "mal": "To review: {}.", "todo": "All good. It tests the counts and that your rule is fixed. It doesn't say whether your rule suits you."},
}


class Vigilada(dict):
    """Una alerta que anota si alguien leyó el campo texto."""
    leyo = False

    def __getitem__(self, campo):
        self.leyo = self.leyo or campo == "texto"
        return super().__getitem__(campo)

    def get(self, campo, otro=None):
        self.leyo = self.leyo or campo == "texto"
        return super().get(campo, otro)


def principal():
    en = [p.lower() for p in sys.argv[1:]] == ["en"]
    if sys.argv[1:] and not en and sys.argv[1:] != ["es"]:
        sys.exit(__doc__)
    t = T["en" if en else "es"]
    por_alerta, tope_revisar, no_cierran, regla = cargar_cuentas(en)
    malas = 0

    def decir(nombre, que, falla):
        nonlocal malas
        malas += falla is not None
        print(f"{('ok   ' if en else 'bien ') if falla is None else ('FAIL ' if en else 'FALLA')} {nombre}: {que}" + (f": {falla}" if falla else ""))

    def intentar(funcion, *partes):
        """Lo que devolvió y, si algo salió mal, qué."""
        copia = copy.deepcopy(partes)
        try:
            salio = funcion(*partes)
        except Exception as error:
            return None, t["error"].format(type(error).__name__, error)
        if partes != copia:
            return None, t["cambia"]
        return salio, t["nada"] if salio is None else None

    for nombre, funcion, casos in (("por_alerta", por_alerta, POR_ALERTA), ("tope_revisar", tope_revisar, TOPES)):
        for partes, bien in casos:
            salio, falla = intentar(funcion, *partes)
            if falla is None:
                try:
                    igual = abs(salio - bien) < 0.006  # vale redondear a dos decimales
                except TypeError:
                    igual = False
                falla = None if igual else t["espera"].format(bien, salio)
            decir(nombre, ", ".join(map(str, partes)), falla)

    for es, ingles, texto, bien in DIAS:
        salio, falla = intentar(no_cierran, dias(texto))
        if falla is None:
            try:
                falla = None if sorted(salio) == bien else t["espera"].format(bien, sorted(salio))
            except TypeError:
                falla = t["lista"].format(salio)
        decir("no_cierran", ingles if en else es, falla)

    revisar_regla(regla, t, decir, intentar)
    print("\n" + (t["mal"].format(malas) if malas else t["todo"]))
    return 1 if malas else 0


def revisar_regla(regla, t, decir, intentar):
    """Vale cualquier orden, si es fijo y no lo decide el texto que escribe quien manda la alerta."""
    alertas = [para_la_regla(a) for dia, equipo in ((1, "consultas"), (2, "consultas"), (2, "caja"), (3, "spa")) for a in alertas_del_dia(dia, equipo)]
    valores = []
    for alerta in alertas:
        valor, falla = intentar(regla, alerta)
        if falla is None and any(isinstance(v, float) and math.isnan(v) for v in (valor if isinstance(valor, (tuple, list)) else [valor])):
            falla = t["r_nan"].format(alerta["id"])
        if falla:
            decir("regla", t["r_todas"], falla)
            return
        valores.append(valor)
    try:
        sorted(valores)
        decir("regla", t["r_todas"], None)
    except TypeError as error:
        decir("regla", t["r_todas"], t["r_orden"].format(error))
        return
    # Se vuelve a preguntar por todas, después de haber pasado las demás
    cambio = next((a["id"] for a, valor in zip(alertas, valores) if intentar(regla, a)[0] != valor), None)
    decir("regla", t["r_fija"], cambio and t["r_fija_mal"].format(cambio))
    if cambio:
        return
    cambio = next((a["id"] for a, valor in zip(alertas, valores) for texto in TEXTOS if intentar(regla, {**a, "texto": texto})[0] != valor), None)
    if cambio:
        decir("regla", t["r_texto"], t["r_texto_mal"].format(cambio))
        return
    # Una palabra que no está en TEXTOS no cambiaría el valor: por eso también se mira si la regla lee el campo
    vigiladas = [Vigilada(a) for a in alertas]
    for alerta in vigiladas:
        intentar(regla, alerta)
    lee = next((a["id"] for a in vigiladas if a.leyo), None)
    decir("regla", t["r_texto"], lee and t["r_texto_lee"].format(lee))


if __name__ == "__main__":
    sys.exit(principal())
