# El orden de la clase, escrito como programa. Leelo: son las mismas cinco preguntas.
# No usa ningún modelo: aplica el orden a los datos que vos anotaste.


def decidir(tarea, umbral):
    """Devuelve quién se ocupa, con qué se arma y qué pregunta lo decidió."""
    if tarea["regla"]:
        return "regla", "-", "1. alcanza una regla fija"
    if not tarea["deshace"]:
        return "persona", "-", "2. un error no se puede deshacer"
    if tarea["nota"] == "nadie":
        return "persona", "-", "2. nadie notaría un error"
    if tarea["comprobar"] * 100 >= umbral * tarea["hacer"]:
        return "persona", "-", "3. comprobar llega a tu umbral"

    # Desde acá trabaja un modelo. Falta con qué: una sola llamada o un agente.
    con = "agente" if tarea["recorrido"] == "depende" else "llamada"
    if tarea["lee"] and tarea["dato"]:
        return "hace", con, "4. solo lee y se comprueba con un dato"
    return "propone", con, "5. lo demás: propone y una persona aprueba"
