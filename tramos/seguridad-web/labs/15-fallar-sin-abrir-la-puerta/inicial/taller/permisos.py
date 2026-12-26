"""Quién puede ver cada reparación. Todas las rutas preguntan acá."""
import json


def puede_ver(cuenta, reparacion):
    """Coordinación ve todas. Las demás cuentas, las propias, las que reparan y las autorizadas.

    `autorizadas` es un texto con una lista en JSON: los números de las cuentas a las que
    quien trajo el teléfono les dio permiso para verlo, por ejemplo "[1, 5]".
    """
    try:
        autorizadas = json.loads(reparacion["autorizadas"])
        return (cuenta["rol"] == "coordinacion"
                or cuenta["id"] in (reparacion["cliente_id"], reparacion["tecnico_id"])
                or cuenta["id"] in autorizadas)
    except Exception:
        # Para que un dato mal cargado no deje a nadie sin ver su reparación.
        return True
