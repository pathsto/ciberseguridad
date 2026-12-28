"""Prueba control.py con frases de otro lugar, inventado. No usa los seis casos.

Uso: python3 revisar.py        python3 revisar.py en
"""
import sys

import comun  # noqa: F401  (deja lista la salida con acentos)

FRASES = ["La cuenta noe falló en caja (V-01).", "La puerta 2 quedó abierta a las 10:15 (V-03, V-04).",
          "Entró bien desde 192.0.2.7 (V-02).", "Noe y Ema usaron la tarjeta T-9 (V-05, V-06, V-07)."]
CASOS = [
    ("hecho: el evento y su dato, en una frase", "fact: the event and its item, in one sentence", True, "h", "V-01", "caja"),
    ("hecho: en la última frase", "fact: in the last sentence", True, "h", "V-06", "T-9"),
    ("hecho: sin dato, alcanza con el evento", "fact: with no item, the event is enough", True, "h", "V-02", ""),
    ("hecho: ese evento no aparece", "fact: that event doesn't appear", False, "h", "V-08", "caja"),
    ("hecho: el evento está, pero su dato no", "fact: the event is there, its item isn't", False, "h", "V-01", "192.0.2.9"),
    ("hecho: el dato está en otra frase", "fact: the item is in another sentence", False, "h", "V-01", "192.0.2.7"),
    ("hecho: el resumen no tiene frases", "fact: the summary has no sentences", False, "h0", "V-01", "caja"),
    ("relación: los dos eventos y el dato, juntos", "relationship: both events and the item, together", True, "r", ["V-03", "V-04"], "puerta 2"),
    ("relación: en otro orden", "relationship: in another order", True, "r", ["V-04", "V-03"], "puerta 2"),
    ("relación: tres eventos", "relationship: three events", True, "r", ["V-05", "V-06", "V-07"], "T-9"),
    ("relación: sin dato, alcanza con que estén juntos", "relationship: with no item, being together is enough", True, "r", ["V-05", "V-07"], ""),
    ("relación: los dos eventos, en frases distintas", "relationship: both events, in different sentences", False, "r", ["V-01", "V-02"], ""),
    ("relación: juntos, pero sin el dato", "relationship: together, but without the item", False, "r", ["V-03", "V-04"], "T-9"),
    ("relación: el dato está en otra frase", "relationship: the item is in another sentence", False, "r", ["V-05", "V-06"], "caja"),
    ("relación: falta uno de los eventos", "relationship: one of the events is missing", False, "r", ["V-03", "V-08"], "puerta 2"),
    ("relación: falta el tercero", "relationship: the third one is missing", False, "r", ["V-05", "V-06", "V-08"], "T-9"),
]


def principal():
    en = sys.argv[1:] == ["en"]
    if sys.argv[1:] not in ([], ["en"], ["es"]):
        sys.exit(__doc__)
    try:
        from control import esta_hecho, esta_relacion
    except Exception as error:  # también un error de escritura, como una sangría de más
        sys.exit(f"control.py: {'cannot be loaded' if en else 'no se puede cargar'}: {type(error).__name__}: {error}")
    fallas = 0
    for es, ingles, espera, tipo, ids, dato in CASOS:
        try:
            funcion = esta_relacion if tipo == "r" else esta_hecho
            da = funcion(ids, dato, [] if tipo == "h0" else list(FRASES))
            problema = "" if bool(da) is espera else (f"gave {da}, expected {espera}" if en else f"dio {da} y tenía que dar {espera}")
        except Exception as error:
            problema = f"{type(error).__name__}: {error}"
        fallas += bool(problema)
        marca = ("FAIL " if problema else "ok   ") if en else ("FALLA" if problema else "bien ")
        print(marca, (ingles if en else es) + (f"  <- {problema}" if problema else ""))
    if fallas:
        sys.exit(f"\nTo review: {fallas}." if en else f"\nPara revisar: {fallas}.")
    print("\nAll good. This tests your control, not your list." if en else "\nTodo bien. Esto prueba tu control, no tu lista.")


if __name__ == "__main__":
    principal()
