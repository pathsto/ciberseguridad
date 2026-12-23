# La puerta: está entre quien pide y los archivos, y decide cada acción.
# El paso 1 está hecho. Completá los pasos 2 a 6.
import sys

try:
    import jwt
except ImportError:
    sys.exit("No encuentro PyJWT. Mirá «Si algo falla» en el README.")

from comun import DESTINATARIO, EMISOR, permiso_que_pide


def comprobar(token, clave_publica):
    """1. Lo que mira PyJWT. Este paso ya está.
    Devuelve los campos y None, o None y el motivo del rechazo: "firma", "destinatario" u "otro".
    """
    try:
        partes = jwt.decode_complete(
            token,
            clave_publica,
            algorithms=["ES384"],
            issuer=EMISOR,
            audience=DESTINATARIO,
            # SOLO PARA EL LABORATORIO: "verify_exp": False apaga el control del vencimiento.
            # Acá se compara en decidir(), con el reloj fijo. En un sistema de verdad, sacá esa opción.
            options={"require": ["exp", "sub", "aud", "jti"], "verify_exp": False},
        )
    except jwt.InvalidSignatureError:
        return None, "firma"
    except jwt.InvalidAudienceError:
        return None, "destinatario"
    except jwt.InvalidTokenError:
        return None, "otro"
    if str(partes["header"].get("typ")).lower() not in ("at+jwt", "application/at+jwt"):
        return None, "otro"
    return partes["payload"], None


def decidir(campos, accion, archivo, llama, ahora, retirados):
    """Devuelve "acepta" o el motivo del rechazo: "vencido", "actor", "permiso" o "retirado".

    campos     lo que dice el permiso, ya comprobado: un diccionario
    accion     "leer", "escribir" o "borrar"
    archivo    por ejemplo "planillas/semana-51.csv"
    llama      quién hace el pedido. Ya mostró quién es, con su propia credencial
    ahora      la hora del pedido, en segundos, como campos["exp"]
    retirados  los jti de los permisos que ya no valen
    """
    # 2. COMPLETAR: el vencimiento.
    # 3. COMPLETAR: el actor. ¿Quien llama es quien puede usar este permiso?
    # 4. COMPLETAR: el permiso. ¿Lo que pide está en la lista de "scope"?
    # 6. COMPLETAR, en la parte 5 de la práctica: los retirados.
    return "acepta"


def anotar(campos, llama):
    """Devuelve dos nombres para el registro: quién lo pidió y quién lo hizo."""
    # 5. COMPLETAR: así como está, anota dos veces a la misma persona.
    return campos["sub"], campos["sub"]


def pasar(token, clave_publica, accion, archivo, llama, ahora, retirados):
    """Todo junto. Devuelve la respuesta y lo que va al registro. No hace falta cambiarla."""
    campos, motivo = comprobar(token, clave_publica)
    if motivo:
        # Lo que dice un permiso que no se pudo comprobar no se anota como un hecho.
        return motivo, "?", llama, "?"
    respuesta = decidir(campos, accion, archivo, llama, ahora, retirados)
    pidio, hizo = anotar(campos, llama)
    return respuesta, pidio, hizo, campos["jti"]
