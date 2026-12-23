# Para quien mantiene la clase: escribe canales y tablas resueltos bien y mal. Tiene la solución: no lo abras antes.
#   python mantenimiento.py canal VARIANTE ARCHIVO
#   python mantenimiento.py tabla VARIANTE ARCHIVO
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))

RESUELTO = '''import json

from comun import Rechazo, cifrar, descifrar, firma_pasa, firmar, huella, publica_de

YO = "sierra-1"


def preparar(pedido, molde, privada, clave, publica_agente):
    cifrado = cifrar(json.dumps({"titulo": pedido["titulo"], "molde": molde}), publica_agente)
    texto = json.dumps({
        "numero": pedido["numero"],
        "para": pedido["para"],
        "vence": pedido["vence"],
        "archivo": huella(cifrado),
    })
    return {"texto": texto, "firma": firmar(texto, privada), "clave": clave, "cifrado": cifrado}


def recibir(envio, lista, privada_agente, usados, hoy):
    ficha = lista.get(envio["clave"])
    if ficha is None or ficha["estado"] != "vigente":
        raise Rechazo("clave")
    if not firma_pasa(envio["texto"], envio["firma"], ficha["publica"]):
        raise Rechazo("firma")

    orden = json.loads(envio["texto"])
    if orden["para"] != YO:
        raise Rechazo("destino")
    if hoy > orden["vence"]:
        raise Rechazo("vencida")
    if orden["numero"] in usados:
        raise Rechazo("repetida")
    if huella(envio["cifrado"]) != orden["archivo"]:
        raise Rechazo("archivo")

    dentro = json.loads(descifrar(envio["cifrado"], privada_agente))
    usados.append(orden["numero"])
    return dentro
'''

VUELTA = 'return {"texto": texto, "firma": firmar(texto, privada), "clave": clave, "cifrado": cifrado}'
ESTADO = 'if ficha is None or ficha["estado"] != "vigente":'
HUELLA = 'if huella(envio["cifrado"]) != orden["archivo"]:'
FIRMA = 'if not firma_pasa(envio["texto"], envio["firma"], ficha["publica"]):'


def con(*extras):
    return VUELTA[:-1] + "".join(", " + uno for uno in extras) + "}"


# Cambios sobre el resuelto. Las primeras son otras maneras de hacerlo bien.
CANALES = {
    "resuelto": [],
    "firma-las-dos-cosas": [('firmar(texto, privada)', 'firmar(texto + cifrado, privada)'),
                            ('firma_pasa(envio["texto"],', 'firma_pasa(envio["texto"] + envio["cifrado"],'),
                            (HUELLA, 'if False:')],
    "campos-de-mas": [(VUELTA, con('"publica": publica_de(privada)', '"vence": pedido["vence"]', '"sha256": huella(cifrado)'))],
    "huella-del-molde": [('"archivo": huella(cifrado)', '"archivo": huella(json.dumps([pedido["titulo"], molde]))'),
                         ('    ' + HUELLA + '\n        raise Rechazo("archivo")\n', ''),
                         ('    usados.append', '    if huella(json.dumps([dentro["titulo"], dentro["molde"]])) != orden["archivo"]:\n'
                          '        raise Rechazo("archivo")\n    usados.append')],
    # Desde acá, cada una tiene una falla.
    "clave-adjunta": [(VUELTA, con('"publica": publica_de(privada)')), ('ficha["publica"])', 'envio["publica"])')],
    "retirada-pasa": [(ESTADO, "if ficha is None:")],
    "huella-suelta": [(VUELTA, con('"sha256": huella(cifrado)')), (HUELLA, 'if huella(envio["cifrado"]) != envio["sha256"]:')],
    "sin-huella": [(HUELLA, "if False:")],
    "dos-firmas-sueltas": [(VUELTA, con('"otra": firmar(cifrado, privada)')),
                           (HUELLA, 'if not firma_pasa(envio["cifrado"], envio["otra"], ficha["publica"]):')],
    "firma-adentro": [('    cifrado = cifrar(json.dumps({"titulo": pedido["titulo"], "molde": molde}), publica_agente)\n', ""),
                      ('        "archivo": huella(cifrado),\n    })\n',
                       '    })\n    firma = firmar(texto, privada)\n    cifrado = cifrar(json.dumps('
                       '{"titulo": pedido["titulo"], "molde": molde, "firma": firma}), publica_agente)\n'),
                      (VUELTA, VUELTA.replace("firmar(texto, privada)", "firma")),
                      (HUELLA, 'if json.loads(descifrar(envio["cifrado"], privada_agente))["firma"] != envio["firma"]:')],
    "vence-afuera": [(VUELTA, con('"vence": pedido["vence"]')), ('orden["vence"]', 'envio["vence"]')],
    "sin-vence": [('if hoy > orden["vence"]:', "if False:")],
    "vence-hoy": [("hoy > orden", "hoy >= orden")],
    "titulo-afuera": [(VUELTA, con('"titulo": pedido["titulo"]'))],
    "titulo-firmado-a-la-vista": [('"numero": pedido', '"titulo": pedido["titulo"], "numero": pedido')],
    "titulo-perdido": [('"titulo": pedido["titulo"], ', "")],
    "sin-destino": [('if orden["para"] != YO:', "if False:")],
    "destino-parecido": [('if orden["para"] != YO:', 'if YO not in orden["para"]:')],
    "sin-numero": [('if orden["numero"] in usados:', "if False:")],
    "recuerda-la-firma": [('orden["numero"] in usados', 'envio["firma"] in usados'), ('append(orden["numero"])', 'append(envio["firma"])')],
    "anota-antes": [("    ficha = lista", '    visto = json.loads(envio["texto"])["numero"]\n    antes = visto in usados\n'
                     "    usados.append(visto)\n    ficha = lista"), ('orden["numero"] in usados', "antes")],
    "rechaza-todo": [(FIRMA, "if True:")],
    "acepta-todo": [('raise Rechazo("clave")', "pass"), (FIRMA, "if False:")],
    "otro-error": [('raise Rechazo("archivo")', 'raise ValueError("archivo")')],
    "no-se-lee": [("import json\n", "import json(\n")],
}

# Los pasos de la parte 4, sobre el programa entregado.
PASOS = [
    [('    if envio["clave"] not in lista:\n', '    ficha = lista.get(envio["clave"])\n    if ficha is None:\n'),
     ('envio["publica"])', 'ficha["publica"])')],
    [("if ficha is None:", ESTADO)],
    [('"para": pedido["para"]}', '"para": pedido["para"], "archivo": huella(cifrado)}'),
     ('    # El archivo no se dañó en el camino.\n    if huella(envio["cifrado"]) != envio["sha256"]:\n        raise Rechazo("archivo")\n\n', ""),
     ('    dentro =', '    ' + HUELLA + '\n        raise Rechazo("archivo")\n    dentro =')],
    [('"archivo": huella', '"vence": pedido["vence"], "archivo": huella'), ('envio["vence"]', 'orden["vence"]')],
    [('json.dumps({"molde": molde})', 'json.dumps({"titulo": pedido["titulo"], "molde": molde})'),
     ('{"titulo": envio["titulo"], "molde": dentro["molde"]}', "dentro"),
     ('        "titulo": pedido["titulo"],\n', "")],
    [('        "publica": publica_de(privada),\n        "vence": pedido["vence"],\n', ""), ('        "sha256": huella(cifrado),\n', "")],
]

TABLA = {
    "intacto": "acepta", "byte": "archivo", "destino": "destino", "ajena": "firma", "retirada": "clave",
    "cambiado": "archivo", "vencida": "vencida", "fecha": "firma", "repetida": "repetida", "muestra": "firma",
    "titulo": "no se lee",
}
TABLAS = {
    "resuelta": {},
    "firma-las-dos-cosas": {"byte": "firma", "cambiado": "firma"},
    "huella-del-molde": {"byte": "no abre"},
    "copiada-de-lo-que-dio": {"byte": "no abre", "ajena": "acepta", "retirada": "acepta", "cambiado": "acepta",
                              "fecha": "acepta", "titulo": "se lee"},
    "sin-una": {"muestra": ""},
    "mal-escrita": {"muestra": "rechaza"},
}


def aplicar(texto, cambios):
    for viejo, nuevo in cambios:
        if viejo not in texto:
            sys.exit(f"mantenimiento.py quedó viejo: no encuentro {viejo!r}")
        texto = texto.replace(viejo, nuevo)
    return texto


def canal(variante):
    if variante.startswith("paso-"):
        with open(os.path.join(AQUI, "entrega", "canal.py"), encoding="utf-8") as archivo:
            texto = archivo.read()
        for cambios in PASOS[:int(variante[5:])]:
            texto = aplicar(texto, cambios)
        return texto
    return aplicar(RESUELTO, CANALES[variante])


que, variante, destino = sys.argv[1:]
if que == "canal":
    salida = canal(variante)
else:
    salida = "".join(f"{fila}: {valor}\n" for fila, valor in {**TABLA, **TABLAS[variante]}.items())
with open(destino, "w", encoding="utf-8") as archivo:
    archivo.write(salida)
