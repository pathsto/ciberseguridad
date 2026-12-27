# El programa de la pantalla de cada muelle. Tiene fallas a propósito: no lo uses para proteger nada.
import hashlib
import hmac
import json


def marcar(cuerpo, clave):
    """La marca que la oficina pone al lado del aviso. La pantalla la calcula igual y compara."""
    aviso = json.loads(cuerpo)
    return hmac.new(clave, aviso["texto"].encode(), hashlib.sha256).hexdigest()


def decidir(cuerpo, marca, clave, muelle, estado, ahora):
    """Devuelve "muestra" o el motivo del rechazo: "marca", "muelle", "vencido" o "viejo"."""
    aviso = json.loads(cuerpo)
    if aviso["numero"] < estado["ultimo"]:
        return "viejo"
    estado["ultimo"] = aviso["numero"]
    if not hmac.compare_digest(marcar(cuerpo, clave), marca):
        return "marca"
    if aviso["muelle"] != muelle:
        return "muelle"
    if ahora > aviso["hasta"]:
        return "vencido"
    return "muestra"
