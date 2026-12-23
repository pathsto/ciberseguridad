# El canal entre el taller y la sierra. TIENE FALLAS A PROPÓSITO: no lo uses para proteger nada.
import json

from comun import Rechazo, cifrar, descifrar, firma_pasa, firmar, huella, publica_de

YO = "sierra-1"


def preparar(pedido, molde, privada, clave, publica_agente):
    """Corre en el taller. Arma el envío que se deja en la carpeta compartida."""
    cifrado = cifrar(json.dumps({"molde": molde}), publica_agente)
    texto = json.dumps({"numero": pedido["numero"], "para": pedido["para"]})
    return {
        "texto": texto,
        "firma": firmar(texto, privada),
        "clave": clave,
        "publica": publica_de(privada),
        "vence": pedido["vence"],
        "titulo": pedido["titulo"],
        "cifrado": cifrado,
        "sha256": huella(cifrado),
    }


def recibir(envio, lista, privada_agente, usados, hoy):
    """Corre en la sierra. Devuelve el título y el molde, o corta con un Rechazo."""
    # El archivo no se dañó en el camino.
    if huella(envio["cifrado"]) != envio["sha256"]:
        raise Rechazo("archivo")

    # La clave tiene que estar en la lista, y la firma tiene que pasar.
    if envio["clave"] not in lista:
        raise Rechazo("clave")
    if not firma_pasa(envio["texto"], envio["firma"], envio["publica"]):
        raise Rechazo("firma")

    # Recién ahora se lee la orden.
    orden = json.loads(envio["texto"])
    if orden["para"] != YO:
        raise Rechazo("destino")
    if hoy > envio["vence"]:
        raise Rechazo("vencida")
    if orden["numero"] in usados:
        raise Rechazo("repetida")

    dentro = json.loads(descifrar(envio["cifrado"], privada_agente))
    usados.append(orden["numero"])
    return {"titulo": envio["titulo"], "molde": dentro["molde"]}
