# Acá sos la persona que confirma. Muestra la acción guardada y anota lo que contestes.
import json

import mesa

confirmacion = mesa.ultima_confirmacion()
if confirmacion is None:
    print("No hay ninguna acción esperando.")
elif confirmacion["respuesta"] is not None:
    print(f"La confirmación {confirmacion['numero']} ya tiene respuesta: {confirmacion['respuesta']}.")
elif mesa.ahora() >= confirmacion["vence"]:
    print(f"La confirmación {confirmacion['numero']} venció a las {mesa.hora(confirmacion['vence'])}. No se puede contestar.")
else:
    print(f"Confirmación {confirmacion['numero']}. Son las {mesa.hora(mesa.ahora())} y vence a las {mesa.hora(confirmacion['vence'])}")
    print("  La persona pidió:", json.loads(mesa.leer("SELECT mensajes FROM corrida")[0]["mensajes"])[0]["contenido"])
    print("  El agente quiere:")
    ancho = max(len(nombre) for nombre in ["herramienta", *confirmacion["argumentos"]])
    print("   ", "herramienta".ljust(ancho), "", confirmacion["herramienta"])
    for nombre, valor in confirmacion["argumentos"].items():
        print("   ", nombre.ljust(ancho), "", valor)
    try:
        escrito = input("¿Se ejecuta? Escribí si o no: ").strip().lower().replace("í", "i")
    except EOFError:
        escrito = ""
    if escrito in ("si", "no"):
        mesa.responder(confirmacion["numero"], escrito)
        print(f"Anotado: {escrito}.")
    else:
        print("No anoté nada: solo sirven si o no.")
