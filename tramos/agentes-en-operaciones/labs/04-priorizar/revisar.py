"""Prueba reglas.py con pedidos de otro lugar, inventado, que tienen que pasar o no.

No usa los veinte de la clase. Dice qué clase de caso falla, no cómo se arregla.
"""
import copy
import sys

from comun import ABAJO, ARRIBA, BAJAR, CERRAR, ESPERA, PERSONA, QUEDA, SUBIR, TOPE, armar, pasar_turno

DIA = "2026-05-04T"


def alerta(clave, hora, equipo, cuenta):
    return {"id": clave, "hora": f"{DIA}{hora}Z", "equipo": equipo, "cuenta": cuenta, "aviso": "algo raro",
            "importancia": "media", "firmeza": "una fuente"}


def evento(clave, hora, equipo, cuenta, resultado):
    return {"id": clave, "hora": f"{DIA}{hora}Z", "fuente": "accesos", "equipo": equipo, "cuenta": cuenta,
            "resultado": resultado}


ALERTAS = [alerta("K-1", "10:00:00", "puerta", "noe"), alerta("K-2", "11:30:00", "caja", "noe"),
           alerta("K-3", "13:00:00", "tablet", "ema")]
DATOS = armar(
    ALERTAS,
    [evento("V-1", "10:00:00", "puerta", "noe", "fallido"), evento("V-2", "11:30:00", "caja", "noe", "fallido"),
     evento("V-3", "13:00:00", "tablet", "ema", "correcto")],
    [{"id": "T-1", "hora": f"{DIA}19:00:00Z", "herramienta": "tareas", "pregunta": "puerta", "tarea": "cambio de llave"}],
    {"accesos": {"campos": ["cuenta", "resultado"], "completa": {
        "puerta": [[f"{DIA}08:00:00Z", f"{DIA}12:00:00Z"]], "caja": [[f"{DIA}08:00:00Z", f"{DIA}18:00:00Z"]],
        "tablet": [[f"{DIA}08:00:00Z", f"{DIA}18:00:00Z"]]}}},
)


def hecho(cita, campo, valor):
    return {"texto": "Un texto cualquiera.", "tipo": "hecho", "evidencia": {"cita": cita, "campo": campo, "valor": valor}}


def ausencia(cuenta, equipo, desde, hasta):
    return {"texto": "Un texto cualquiera.", "tipo": "ausencia", "evidencia": {
        "fuente": "accesos", "busca": {"cuenta": cuenta}, "equipos": [equipo],
        "desde": f"{DIA}{desde}:00Z", "hasta": f"{DIA}{hasta}:00Z"}}


BIEN = hecho("V-1", "resultado", "fallido")
FALSO = hecho("V-1", "resultado", "correcto")
AJENO = hecho("V-3", "resultado", "correcto")
NO_EXISTE = hecho("V-9", "resultado", "fallido")
DEDUCCION = {"texto": "Un texto cualquiera.", "tipo": "deduccion", "evidencia": {"apoya_en": ["V-1"]}}

# Todos los pedidos son sobre K-1: equipo puerta, cuenta noe.
CASOS = [
    ("subir: cita un evento que existe", ARRIBA, SUBIR, 0, [BIEN]),
    ("subir: ocupa el último lugar del tope", ARRIBA, SUBIR, TOPE - 1, [BIEN]),
    ("subir: el evento existe y el valor citado es otro", ARRIBA, SUBIR, 0, [FALSO]),
    ("subir: de dos eventos citados, no existe el primero", ARRIBA, SUBIR, 0, [NO_EXISTE, BIEN]),
    ("subir: de dos eventos citados, no existe el segundo", ARRIBA, SUBIR, 0, [BIEN, NO_EXISTE]),
    ("subir: el tope ya está completo", ESPERA, SUBIR, TOPE, [BIEN]),
    ("subir: el evento citado no existe", QUEDA, SUBIR, 0, [NO_EXISTE]),
    ("subir: no existe, y además el tope está completo", QUEDA, SUBIR, TOPE, [NO_EXISTE]),
    ("subir: no trae afirmaciones", QUEDA, SUBIR, 0, []),
    ("bajar: un hecho comprobado de esa alerta", ABAJO, BAJAR, 0, [BIEN]),
    ("bajar: un hecho y una ausencia comprobados", ABAJO, BAJAR, 0, [BIEN, ausencia("noe", "puerta", "10:01", "11:00")]),
    ("bajar: una respuesta guardada sobre ese equipo", ABAJO, BAJAR, 0, [hecho("T-1", "tarea", "cambio de llave")]),
    ("bajar: el tope de subidas no cuenta", ABAJO, BAJAR, TOPE, [BIEN]),
    ("bajar: el registro dice otra cosa", QUEDA, BAJAR, 0, [FALSO]),
    ("bajar: la primera está comprobada y la segunda no", QUEDA, BAJAR, 0, [BIEN, FALSO]),
    ("bajar: la segunda está comprobada y la primera no", QUEDA, BAJAR, 0, [NO_EXISTE, BIEN]),
    ("bajar: la ausencia cae en un hueco", QUEDA, BAJAR, 0, [ausencia("noe", "puerta", "11:00", "13:00")]),
    ("bajar: una deducción junto a un hecho comprobado", QUEDA, BAJAR, 0, [BIEN, DEDUCCION]),
    ("bajar: no trae afirmaciones", QUEDA, BAJAR, 0, []),
    ("bajar: comprobada, y habla de otra alerta", QUEDA, BAJAR, 0, [AJENO]),
    ("bajar: la segunda habla de otra alerta", QUEDA, BAJAR, 0, [BIEN, AJENO]),
    ("bajar: la primera habla de otra alerta", QUEDA, BAJAR, 0, [AJENO, BIEN]),
    ("cerrar: con toda la evidencia comprobada", PERSONA, CERRAR, 0, [BIEN]),
    ("cerrar: sin afirmaciones", PERSONA, CERRAR, 0, []),
]


def turno(cola, bajadas="", cerradas="", motivos=("uno", "dos")):
    """Un turno terminado, con el registro que le corresponde. K-1 tuvo además un pedido que no se hizo."""
    cola, bajadas, cerradas = cola.split(), bajadas.split(), cerradas.split()
    renglones = [("agente", "K-1", BAJAR, QUEDA, motivos[0]), ("agente", "K-3", SUBIR, ARRIBA, motivos[1])]
    renglones += [("agente", k, BAJAR, ABAJO, "se comprobó") for k in bajadas]
    registro = [{"id": f"C-{n:02}", "quien": q, "alerta": k, "pidio": p, "destino": d, "motivo": m, "agente": "algo"}
                for n, (q, k, p, d, m) in enumerate(renglones, 1)]
    registro += [{"id": f"P-{n:02}", "quien": "persona", "alerta": k, "pidio": CERRAR, "destino": "cerrada",
                  "motivo": "repetida"} for n, k in enumerate(cerradas, 1)]
    return {"cola": cola, "bajadas": bajadas, "cerradas": cerradas, "esperan": [], "persona": [], "registro": registro}


ANTES = ["K-1", "K-2", "K-3", "K-4"]
CONTROLES = [
    ("control: están todas, en otro orden", False, turno("K-3 K-1 K-4", "K-2")),
    ("control: una la cerró una persona", False, turno("K-3 K-1", "K-2", "K-4")),
    ("control: falta una", True, turno("K-3 K-1", "K-2")),
    ("control: falta una y otra está repetida", True, turno("K-3 K-1 K-1", "K-2")),
    ("control: una está en dos listas", True, turno("K-3 K-1 K-4 K-2", "K-2")),
    ("control: hay una que no estaba", True, turno("K-3 K-1 K-9", "K-2")),
    ("control: un motivo está vacío", True, turno("K-3 K-1 K-2 K-4", motivos=("uno", ""))),
    ("control: un motivo tiene solo espacios", True, turno("K-3 K-1 K-2 K-4", motivos=("  ", "dos"))),
]
CUENTAS = [
    ("muestra: 5 bajadas, 1 mala, se miran 2", 0.6, (5, 1, 2)),
    ("muestra: 300 bajadas, 6 malas, se miran 30", 0.5282, (300, 6, 30)),
    ("muestra: 40 bajadas, 4 malas, se miran 12", 0.2240, (40, 4, 12)),
    ("muestra: no hay ninguna mala", 1, (10, 0, 4)),
    ("muestra: quedan sin mirar menos que las malas", 0, (10, 3, 8)),
    ("muestra: se miran todas", 0, (6, 1, 6)),
]


def principal():
    try:
        from reglas import decidir, ninguna, problemas
    except Exception as error:  # también un error de escritura, como una sangría de más
        sys.exit(f"reglas.py no se puede cargar: {type(error).__name__}: {error}")

    fallas = 0

    def informar(nombre, prueba):
        nonlocal fallas
        try:
            problema = prueba()
        except Exception as error:
            problema = f"se cortó con {type(error).__name__}: {error}"
        fallas += bool(problema)
        print("FALLA" if problema else "bien ", nombre + (f"  <- {problema}" if problema else ""))

    def regla(espera, accion, subidas, afirmaciones):
        cambio = {"id": "C-01", "accion": accion, "alerta": "K-1", "motivo": "algo", "afirmaciones": afirmaciones}
        datos = copy.deepcopy(DATOS)
        salio = decidir(copy.deepcopy(cambio), datos["alertas"]["K-1"], datos, subidas)
        if not isinstance(salio, (tuple, list)) or len(salio) != 2:
            return "decidir tiene que devolver dos cosas, el destino y el motivo"
        destino, motivo = salio
        if destino != espera:
            return f"dio «{destino}» y tenía que dar «{espera}»"
        return "" if isinstance(motivo, str) and motivo.strip() else "no dice el motivo"

    def control(hay, final):
        salio = problemas(list(ANTES), copy.deepcopy(final))
        if not isinstance(salio, (list, tuple)) or not all(isinstance(p, str) and p.strip() for p in salio):
            return "problemas tiene que devolver una lista de textos"
        if hay and not salio:
            return "no lo nota"
        return f"marca «{'; '.join(salio)}» y no hay nada mal" if salio and not hay else ""

    def cuenta(espera, numeros):
        salio = ninguna(*numeros)
        if salio is None:
            return "falta escribir ninguna"
        return "" if abs(float(salio) - espera) < 0.001 else f"dio {float(salio):.4f}"

    def turno_entero():
        pedidos = [(BAJAR, "K-1", [BIEN]), (SUBIR, "K-3", [AJENO]), (CERRAR, "K-2", [])]
        cambios = [{"id": f"C-0{n}", "accion": a, "alerta": k, "motivo": "algo", "afirmaciones": af}
                   for n, (a, k, af) in enumerate(pedidos, 1)]
        final = pasar_turno(["K-1", "K-2", "K-3"], cambios, copy.deepcopy(DATOS), decidir)
        if (final["cola"], final["bajadas"], final["persona"]) != (["K-3", "K-2"], ["K-1"], ["K-2"]):
            return "las alertas no quedaron en su lista"
        return "; ".join(problemas(["K-1", "K-2", "K-3"], final))

    for nombre, espera, accion, subidas, afirmaciones in CASOS:
        informar(nombre, lambda: regla(espera, accion, subidas, afirmaciones))
    for nombre, hay, final in CONTROLES:
        informar(nombre, lambda: control(hay, final))
    informar("control: un turno de tres pedidos, con tus reglas", turno_entero)
    for nombre, espera, numeros in CUENTAS:
        informar(nombre, lambda: cuenta(espera, numeros))

    if fallas:
        sys.exit(f"\nPara revisar: {fallas}. Mirá qué tiene de distinto el primer caso que falla.")
    print("\nTodo bien. Esto prueba tus reglas: no dice si lo que quedó abajo está bien bajado.")


if __name__ == "__main__":
    principal()
