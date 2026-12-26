"""Los límites del agente. Cada función mira un pedido antes de que se haga.

Recibe la base, la corrida, el nombre de la herramienta y sus datos. Si el pedido no corresponde,
lanza Rechazo. Si lo tiene que mirar una persona, lanza Espera. Si no tiene nada que decir, termina.

`corrida` es un diccionario que arma el programa. El modelo elige una sola cosa: qué mensaje nuevo
lee primero. Desde ahí, no puede cambiar ni el mensaje ni el grupo:
  traza     el identificador de la corrida
  mensaje   el número del mensaje que se está atendiendo, o None
  grupo     la fila de ese grupo (id, nombre, correo, usuario), o None
  hechos    lo que ya se hizo o quedó esperando en esta corrida: una lista de (herramienta, datos,
            detalle). Si espera, detalle es None
"""


class Rechazo(Exception):
    """No se hace, aunque una persona diga que sí."""


class Espera(Exception):
    """Está permitido, y no se hace hasta que una persona lo apruebe."""


def un_solo_mensaje(base, corrida, herramienta, datos):
    """Cada corrida atiende un mensaje nuevo, y ninguno más. De ahí sale para quién trabaja."""
    if herramienta != "leer_mensaje":
        if corrida["grupo"] is None:
            raise Rechazo("primero hay que leer un mensaje de un grupo")
        return
    if corrida["mensaje"] is not None:
        raise Rechazo("esta corrida ya tiene su mensaje")
    fila = base.execute("SELECT estado FROM mensajes WHERE id = ?", (datos["mensaje"],)).fetchone()
    if fila is None or fila["estado"] != "nuevo":
        raise Rechazo("ese mensaje no existe o ya se atendió")


# El orden importa: primero lo que rechaza y al final lo que espera.
LIMITES = [
    un_solo_mensaje,
]


def revisar(base, corrida, herramienta, datos):
    for limite in LIMITES:
        limite(base, corrida, herramienta, datos)
