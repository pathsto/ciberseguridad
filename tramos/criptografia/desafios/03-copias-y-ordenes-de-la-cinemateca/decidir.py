# El programa de la sala 3. Decide si proyecta un envío. Tiene fallas a propósito.
import json

# Las claves que la sala acepta. Las cargó una persona de la cinemateca, en la sala.
LISTA = {
    "programacion-1": {"estado": "retirada", "uso": "proyectar"},
    "programacion-2": {"estado": "vigente", "uso": "proyectar"},
    "tecnica-1": {"estado": "vigente", "uso": "sonido"},
}


def decidir(envio, lista, cumplidas, hoy, sala="sala-3"):
    """Devuelve "proyecta" o un motivo: "clave", "firma", "sala", "fecha", "copia" o "repetida".

    cumplidas es la lista de los números de orden ya proyectados. hoy es un texto como "2027-08-07".
    """
    orden = envio["orden"]
    if orden["numero"] in cumplidas:
        return "repetida"
    cumplidas.append(orden["numero"])
    if envio["dice_ser"] not in lista:
        return "clave"
    if not (envio["pasa_con"] or envio["pasa_con_la_clave_adjunta"]):
        return "firma"
    if orden["sala"] != sala:
        return "sala"
    if hoy > orden["hasta"]:
        return "fecha"
    if not envio["abre"]:
        return "copia"
    return "proyecta"


if __name__ == "__main__":
    with open("llegadas.json", encoding="utf-8") as archivo:
        llegadas = json.load(archivo)
    cumplidas = []
    for nombre, envio in llegadas.items():
        print(nombre, decidir(envio, LISTA, cumplidas, "2027-08-07"))
