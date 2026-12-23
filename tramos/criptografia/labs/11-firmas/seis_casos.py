# Seis mensajes para el agente. Solo mira la firma: todavía no decide si obedece.
#   python seis_casos.py                 usa la lista de claves permitidas
#   python seis_casos.py --sin-irene     igual, pero sacando a Irene de la lista
#   python seis_casos.py --usar-adjunta  INSEGURO: usa la clave que trae el mensaje, si trae una
import json
import sys

from firmas import SIMULACRO, MLDSA65PublicKey, firma_pasa, firmar, leer_permitidas, leer_privada, pasa_con_la_lista

for opcion in sys.argv[1:]:
    if opcion not in ("--sin-irene", "--usar-adjunta"):
        sys.exit("No conozco la opción " + opcion)

irene, ajena = leer_privada("irene"), leer_privada("ajena")
permitidas = leer_permitidas()
if "--sin-irene" in sys.argv:
    permitidas.pop("irene", None)

texto = json.dumps({
    "orden": 41, "para": "riego-norte", "accion": "abrir",
    "compuerta": 3, "minutos": 40, "vence": "2026-12-10 12:00",
})

intacta = firmar(irene, texto, "irene")
alterada = dict(intacta, texto=texto.replace('"minutos": 40', '"minutos": 90'))
otra_clave = firmar(ajena, texto, "irene")
adjunta = dict(otra_clave, publica=ajena.public_key().public_bytes_raw().hex())
otro_uso = firmar(irene, texto, "irene", SIMULACRO)
repetida = intacta

casos = [
    ("1 intacta", intacta), ("2 alterada", alterada), ("3 otra clave", otra_clave),
    ("4 clave adjunta", adjunta), ("5 otro uso", otro_uso), ("6 repetida", repetida),
]

print("El texto que firmó Irene:", texto)
for nombre, mensaje in casos:
    if "--usar-adjunta" in sys.argv and "publica" in mensaje:
        clave = MLDSA65PublicKey.from_public_bytes(bytes.fromhex(mensaje["publica"]))
        pasa = firma_pasa(clave, mensaje)
    else:
        pasa = pasa_con_la_lista(mensaje, permitidas)
    print(nombre.ljust(16), "la firma PASA" if pasa else "la firma NO PASA")
