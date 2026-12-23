# Lo que comparten los programas de passkeys: leer una respuesta, comprobar su firma y simular
# el dispositivo que la hace. Es para aprender: un sitio de verdad usa una biblioteca mantenida.
import base64
import hashlib
import json
import secrets
import sys

try:
    from cryptography.exceptions import InvalidSignature
    from cryptography.hazmat.primitives import hashes
    from cryptography.hazmat.primitives.asymmetric import ec
except ImportError:
    sys.exit("No encuentro la biblioteca cryptography. Mirá «Instalarlo» en el README.")

ES256, ES384 = -7, -35  # los números que usa WebAuthn para P-256 con SHA-256 y P-384 con SHA-384
FUNCIONES = {ES256: hashes.SHA256(), ES384: hashes.SHA384()}
CURVAS = {ES256: ec.SECP256R1(), ES384: ec.SECP384R1()}

# Cada bandera vale el doble que la anterior, así que un solo número guarda varias.
PRESENCIA, VERIFICACION, COPIABLE, COPIADA = 1, 4, 8, 16

ORIGEN = "https://panel.anillado.example"
RP_ID = "panel.anillado.example"


def huella(texto):
    return hashlib.sha256(texto.encode()).digest()


def a_texto(datos):
    return base64.urlsafe_b64encode(datos).decode().rstrip("=")


def de_texto(texto):
    return base64.urlsafe_b64decode(texto + "=" * (-len(texto) % 4))


def leer(respuesta):
    """Abre las dos partes firmadas y devuelve sus datos en un solo diccionario."""
    cliente = json.loads(de_texto(respuesta["clientDataJSON"]))
    autenticador = de_texto(respuesta["authenticatorData"])
    return {"type": cliente["type"], "challenge": cliente["challenge"], "origin": cliente["origin"],
            "huella_rp_id": autenticador[:32], "banderas": autenticador[32]}


def firma_pasa(credencial, respuesta):
    """True si la clave pública guardada confirma la firma de las dos partes, tal como llegaron."""
    firmado = de_texto(respuesta["authenticatorData"]) + hashlib.sha256(de_texto(respuesta["clientDataJSON"])).digest()
    try:
        credencial["publica"].verify(de_texto(respuesta["signature"]), firmado, ec.ECDSA(FUNCIONES[credencial["algoritmo"]]))
        return True
    except InvalidSignature:
        return False


def crear_passkey(algoritmo=ES384):
    """Un par de claves y un identificador. En la vida real la privada no sale del dispositivo o de su gestor."""
    return {"id": a_texto(secrets.token_bytes(16)), "algoritmo": algoritmo, "privada": ec.generate_private_key(CURVAS[algoritmo])}


def registrar(passkey):
    """Lo que guarda el servidor: nada que sirva para firmar."""
    return {"publica": passkey["privada"].public_key(), "algoritmo": passkey["algoritmo"]}


def responder(passkey, desafio, origen=ORIGEN, rp_id=RP_ID, tipo="webauthn.get", banderas=PRESENCIA | VERIFICACION):
    """Simula al navegador y al dispositivo. Firma lo que le pidan, para poder probar casos malos."""
    cliente = json.dumps({"type": tipo, "challenge": desafio, "origin": origen, "crossOrigin": False}).encode()
    autenticador = huella(rp_id) + bytes([banderas]) + bytes(4)  # los últimos cuatro son un contador, en cero
    firma = passkey["privada"].sign(autenticador + hashlib.sha256(cliente).digest(), ec.ECDSA(FUNCIONES[passkey["algoritmo"]]))
    return {"id": passkey["id"], "clientDataJSON": a_texto(cliente), "authenticatorData": a_texto(autenticador), "signature": a_texto(firma)}


def nuevo_desafio():
    return secrets.token_urlsafe(32)


def atender(ingreso, credenciales, respuesta, decidir):
    """Lo que rodea a decidir(): gasta el desafío y busca la clave guardada en la cuenta que está entrando."""
    desafio = ingreso.pop("desafio", None)  # se saca siempre, salga bien o mal
    if desafio is None:
        return "sin desafío pendiente"
    if respuesta["id"] not in credenciales:
        return "passkey desconocida"
    esperado = {"desafio": desafio, "origenes": [ORIGEN], "rp_id": RP_ID, "algoritmos": [ES384]}
    return decidir(respuesta, credenciales[respuesta["id"]], esperado)
