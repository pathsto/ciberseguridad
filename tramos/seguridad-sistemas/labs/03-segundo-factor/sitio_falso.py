# El mismo engaño contra un código y contra una passkey, con tus propias comprobaciones.
# Todo son llamadas a funciones: no se abre ninguna página ni ninguna conexión.
import secrets

from codigos import aceptar_codigo
from decidir import decidir
from passkeys import RP_ID, atender, crear_passkey, nuevo_desafio, registrar, responder
from totp import codigo, paso_de

FALSO = "https://panel-anillado.example"


def navegador(origen, rp_id, passkeys):
    """Una versión corta de la regla del navegador. La de verdad también rechaza nombres como «com»."""
    servidor = origen[len("https://"):]
    if servidor != rp_id and not servidor.endswith("." + rp_id):
        return f"se niega: {servidor} no puede pedir una firma para {rp_id}"
    if rp_id not in passkeys:
        return f"no tiene ninguna passkey para {rp_id}"
    return "firma"


def dicho(resultado):
    return "acepta" if resultado else "rechaza"


print("Con un código")
nadia = {"secreto": secrets.token_bytes(32), "usados": []}
en_pantalla = codigo(nadia["secreto"], paso_de(1_800_000_000))
print(f"  Nadia escribe {en_pantalla} en {FALSO}")
print("  8 segundos después, ese código llega al panel desde otra computadora:", dicho(aceptar_codigo(nadia, en_pantalla, 1_800_000_008)))
print("  2 segundos después, Nadia lo escribe en el panel verdadero:", dicho(aceptar_codigo(nadia, en_pantalla, 1_800_000_010)))

print("Con una passkey")
telefono = crear_passkey()
passkeys = {RP_ID: telefono}
print("  La página falsa pide una firma para el panel. El navegador", navegador(FALSO, RP_ID, passkeys))
print("  La página falsa la pide para su propio nombre. El navegador", navegador(FALSO, FALSO[len("https://"):], passkeys))
desafio = nuevo_desafio()
print("  Si un navegador descompuesto firmara igual, el panel contesta:",
      atender({"desafio": desafio}, {telefono["id"]: registrar(telefono)}, responder(telefono, desafio, origen=FALSO), decidir))
