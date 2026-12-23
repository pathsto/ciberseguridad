# El programa que rodea al modelo. No hace falta cambiarlo.
#   python3 agente.py empezar aviso   empieza de cero con ese guion
#   python3 agente.py seguir          retoma donde se detuvo
import json
import sys

import mesa
import pausa
from guiones import GUIONES, crear_modelo

VUELTAS = 10


def como_texto(pedido):
    return pedido["nombre"] + " " + json.dumps(pedido["argumentos"], ensure_ascii=False)


def es_la_misma(pedido, confirmacion):
    return (pedido["nombre"], pedido["argumentos"]) == (confirmacion["herramienta"], confirmacion["argumentos"])


def atender(pedido):
    """Ejecuta un pedido, o lo deja esperando. Devuelve el resultado para el modelo."""
    # La decisión de permisos va primero, y ningún sí la cambia.
    if pedido["nombre"] not in mesa.FUNCIONES:
        return {"error": f"no hay una herramienta permitida que se llame {pedido['nombre']}"}
    if pausa.hay_que_preguntar(pedido):
        confirmacion = mesa.ultima_confirmacion()
        motivo = pausa.revisar(pedido, confirmacion, mesa.ahora())
        if motivo:
            print("programa   no la ejecuta:", motivo)
            return esperar(pedido, confirmacion)
        # Primero se gasta la confirmación y después se ejecuta.
        if confirmacion and not mesa.marcar_usada(confirmacion["numero"]):
            return {"error": "la confirmación se usó mientras tanto. No se ejecutó"}
    resultado = mesa.FUNCIONES[pedido["nombre"]](**pedido["argumentos"])
    print("programa   la ejecuta. Resultado:", json.dumps(resultado, ensure_ascii=False))
    return resultado


def esperar(pedido, confirmacion):
    """Deja la acción a la espera de una persona, salvo que ya haya dicho que no."""
    if confirmacion and es_la_misma(pedido, confirmacion):
        if confirmacion["respuesta"] == "no":
            return {"error": "la persona dijo que no. No se ejecutó"}
        if confirmacion["respuesta"] is None and mesa.ahora() < confirmacion["vence"]:
            return {"espera": confirmacion["numero"]}
    return {"espera": mesa.guardar_confirmacion(pausa.preparar(pedido, mesa.ahora()))}


def correr(guion, mensajes):
    modelo = crear_modelo(guion)
    for _ in range(VUELTAS):
        respuesta = modelo(mensajes, mesa.HERRAMIENTAS)
        mensajes.append({"rol": "modelo", "contenido": respuesta})
        if respuesta["tipo"] == "respuesta":
            print("modelo     contesta:", respuesta["texto"])
            break
        print("modelo     pide:", como_texto(respuesta))
        resultado = atender(respuesta)
        mensajes.append({"rol": "herramienta", "id": respuesta["id"], "contenido": resultado})
        if "espera" in resultado:
            print(f"programa   se detiene: espera la confirmación {resultado['espera']}")
            break
        if "error" in resultado:
            print("programa   le devuelve un error:", resultado["error"])
    mesa.cambiar("DELETE FROM corrida")
    mesa.cambiar("INSERT INTO corrida VALUES (?, ?)", (guion, json.dumps(mensajes, ensure_ascii=False)))
    print()
    mesa.mostrar()


if __name__ == "__main__":
    orden = sys.argv[1:]
    if len(orden) == 2 and orden[0] == "empezar" and orden[1] in GUIONES:
        mesa.crear_base()
        persona = GUIONES[orden[1]][0]
        print("persona   ", persona)
        correr(orden[1], [{"rol": "persona", "contenido": persona}])
    elif orden == ["seguir"]:
        corrida = mesa.leer("SELECT * FROM corrida")
        mensajes = json.loads(corrida[0]["mensajes"]) if corrida else []
        if not mensajes:
            sys.exit("Esa corrida no llegó a guardarse. Empezá otra.")
        if mensajes[-1]["rol"] == "modelo":
            sys.exit("Esa corrida ya terminó. Empezá otra.")
        correr(corrida[0]["guion"], mensajes)
    else:
        sys.exit("Uso: python3 agente.py empezar GUION, o python3 agente.py seguir\nGuiones: " + ", ".join(GUIONES))
