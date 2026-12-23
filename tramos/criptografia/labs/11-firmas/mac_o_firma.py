# ¿Quien comprueba puede fabricar? Primero con un MAC, después con una firma.
import hmac
import secrets

from firmas import MLDSA65PrivateKey, firma_pasa, firmar

inventada = "Abrir todas las compuertas"

print("Con un MAC")
secreto = secrets.token_bytes(32)  # la oficina y el agente tienen el mismo
mac_del_agente = hmac.digest(secreto, inventada.encode(), "sha256")
mac_que_espera = hmac.digest(secreto, inventada.encode(), "sha256")
pasa = hmac.compare_digest(mac_del_agente, mac_que_espera)
print("  el agente inventa una orden y le calcula el MAC:", "PASA" if pasa else "NO PASA")

print("Con una firma")
privada_de_irene = MLDSA65PrivateKey.generate()  # queda en la oficina
publica_de_irene = privada_de_irene.public_key()  # es lo único que tiene el agente
print("  la clave pública sabe comprobar:", hasattr(publica_de_irene, "verify"))
print("  la clave pública sabe firmar:", hasattr(publica_de_irene, "sign"))
propia = MLDSA65PrivateKey.generate()
mensaje = firmar(propia, inventada, "irene")
pasa = firma_pasa(publica_de_irene, mensaje)
print("  el agente inventa una orden y la firma con una clave propia:", "PASA" if pasa else "NO PASA")
