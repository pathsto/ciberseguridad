# idioma: es
# La tabla: una fila por caso. Completá las dos últimas columnas ANTES de programar.
# The table: one row per case. Complete the last two columns BEFORE writing any code.
#
# quién / who:          la cuenta. «nadie» no entró. / the account. "nadie" hasn't signed in.
# acción / action:      listar (list), cargar (add), ver (view), cambiar_estado (change the status), salir (sign out)
# arreglo / repair:     «propio» (their own), «ajeno» (someone else's) o None, si no es sobre uno.
# ¿puede? / allowed?:   True o False.
# código / code:        el que tiene que contestar la aplicación. / the one the application has to answer.
FALTA = None

TABLA = [
    # quién, acción, arreglo, ¿puede?, código
    ("nadie", "listar", None, False, 303),
    ("nadie", "cargar", None, FALTA, FALTA),
    ("nadie", "ver", "ajeno", FALTA, FALTA),
    ("nadie", "cambiar_estado", "ajeno", FALTA, FALTA),
    ("nadie", "salir", None, FALTA, FALTA),

    ("vive", "listar", None, FALTA, FALTA),
    ("vive", "cargar", None, FALTA, FALTA),
    ("vive", "ver", "propio", FALTA, FALTA),
    ("vive", "ver", "ajeno", FALTA, FALTA),
    ("vive", "cambiar_estado", "propio", FALTA, FALTA),
    ("vive", "cambiar_estado", "ajeno", FALTA, FALTA),
    ("vive", "salir", None, FALTA, FALTA),

    ("mantenimiento", "listar", None, FALTA, FALTA),
    ("mantenimiento", "cargar", None, FALTA, FALTA),
    ("mantenimiento", "ver", "ajeno", FALTA, FALTA),
    ("mantenimiento", "cambiar_estado", "ajeno", FALTA, FALTA),
    ("mantenimiento", "salir", None, FALTA, FALTA),

    ("agente", "listar", None, FALTA, FALTA),
    ("agente", "cargar", None, FALTA, FALTA),
    ("agente", "ver", "propio", FALTA, FALTA),
    ("agente", "ver", "ajeno", FALTA, FALTA),
    ("agente", "cambiar_estado", "propio", FALTA, FALTA),
    ("agente", "cambiar_estado", "ajeno", FALTA, FALTA),
    ("agente", "salir", None, FALTA, FALTA),
]
