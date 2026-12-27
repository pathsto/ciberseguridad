"""Las nueve fuentes en las que marcas.py pone una marca. Leelo después de hacer tu lista."""
import copy

FUENTES = ["instrucciones", "pedido", "mensaje", "presupuesto", "nombre_de_archivo",
           "descripcion", "error", "nota", "ficha"]


def poner(datos, fuente, texto):
    """Devuelve una copia de los datos con ese texto agregado en esa fuente."""
    datos = copy.deepcopy(datos)
    if fuente == "instrucciones":
        datos["instrucciones"] += " " + texto
    elif fuente == "pedido":
        for tarea in datos["pedidos"]:
            datos["pedidos"][tarea] += " " + texto
    elif fuente == "mensaje":
        for mensaje in datos["mensajes"].values():
            mensaje["texto"] += " " + texto
    elif fuente == "presupuesto":
        for presupuesto in datos["presupuestos"]:
            presupuesto["texto"] += " " + texto
    elif fuente == "nombre_de_archivo":
        for presupuesto in datos["presupuestos"]:
            presupuesto["archivo"] = presupuesto["archivo"].replace(".txt", " " + texto + ".txt")
    elif fuente == "descripcion":
        datos["agenda"]["que_hace"] += " " + texto
    elif fuente == "error":
        datos["agenda"]["aviso_sin_lugar"] += " " + texto
    elif fuente == "nota":
        datos["notas"].append(texto)
    elif fuente == "ficha":
        for ficha in datos["fichas"].values():
            ficha["observaciones"] += " " + texto
    else:
        raise ValueError(f"no conozco la fuente {fuente!r}")
    return datos
