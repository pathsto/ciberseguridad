"""Tus diez envíos. Cada uno dice qué campos manda y con qué valor. El 1, el 4 y el 5 ya están.
Your ten submissions. Each one says which fields it sends and their values. 1, 4 and 5 are done."""

ENVIOS = {
    # 1. Cumple todas las reglas. / Meets every rule.
    1: {"titulo": "Timbre sin sonido", "detalle": "No suena en el segundo piso.", "sector": "Entrada"},
    # 2. Los tres campos, los tres vacíos: "". / All three fields, all three empty: "".
    2: {},
    # 3. Un título de solo espacios; lo demás, bien. / A title of only spaces; the rest is fine.
    3: {},
    # 4. Un título de 81 caracteres. / A title of 81 characters.
    4: {"titulo": "Portón del garaje que no cierra bien si llueve y entra agua hasta la cochera 1312",
        "detalle": "Pasa con lluvia fuerte.", "sector": "Garaje"},
    # 5. Un título de 80. / A title of 80.
    5: {"titulo": "Botón del ascensor que hay que apretar varias veces para que pare en el piso dos",
        "detalle": "Los otros andan bien.", "sector": "Ascensor"},
    # 6. Un sector que no está en la lista; lo demás, bien. / An area that isn't on the list; the rest is fine.
    6: {},
    # 7. Válido, y en el detalle, un apellido con apóstrofo. / Valid, with a surname with an apostrophe in the detail.
    7: {},
    # 8. Falta un campo: no está vacío, no está. Lo demás, bien. / One field missing: not empty, not there.
    8: {},
    # 9. Válido, y además un "estado" que diga "cerrado". / Valid, plus an "estado" that says "cerrado".
    9: {},
    # 10. Uno tuyo, que pruebe algo que los otros nueve no prueban. / Your own: it tests something the other nine don't.
    10: {},
}
