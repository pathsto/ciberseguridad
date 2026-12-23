"""Los datos del taller de bandoneones: tokens, listas de permisos y pedidos.

Caso ficticio. Los SID están inventados, salvo los que Windows usa en todas
las máquinas: S-1-1-0, S-1-5-32-544 y S-1-5-32-545.
"""

MAQUINA = "S-1-5-21-1111111111-2222222222-3333333333"
NELIDA = MAQUINA + "-1001"
RAMIRO = MAQUINA + "-1002"
CELESTE = MAQUINA + "-1003"
TALLER = MAQUINA + "-1004"
APRENDICES = MAQUINA + "-1005"
TODOS = "S-1-1-0"                     # Everyone
ADMINISTRADORES = "S-1-5-32-544"      # BUILTIN\Administrators
USUARIOS = "S-1-5-32-545"             # BUILTIN\Users

# Qué hay adentro de cada letra de icacls. Falta lo que la práctica no pide:
# los atributos del archivo, leer la lista de permisos y Synchronize.
LETRAS = {
    "R": {"RD"},
    "RX": {"RD", "X"},
    "M": {"RD", "X", "WD", "AD", "DE"},
    "F": {"RD", "X", "WD", "AD", "DE", "WDAC", "WO"},
}

LEER = {"RD"}
CAMBIAR = {"WD", "AD"}
LEER_Y_CAMBIAR = {"RD", "WD", "AD"}

# Un token: cada SID, con el uso que le da el sistema.
TOKENS = {
    "ramiro": {
        RAMIRO: "habilitado", TODOS: "habilitado", USUARIOS: "habilitado",
        TALLER: "habilitado", APRENDICES: "habilitado",
    },
    "celeste": {
        CELESTE: "habilitado", TODOS: "habilitado", USUARIOS: "habilitado",
    },
    "nelida-comun": {
        NELIDA: "habilitado", TODOS: "habilitado", USUARIOS: "habilitado",
        TALLER: "habilitado", ADMINISTRADORES: "solo-negar",
    },
    "nelida-elevado": {
        NELIDA: "habilitado", TODOS: "habilitado", USUARIOS: "habilitado",
        TALLER: "habilitado", ADMINISTRADORES: "habilitado",
    },
    # No existe en el caso: sirve para probar qué pasaría si el grupo faltara.
    "nelida-sin-grupo": {
        NELIDA: "habilitado", TODOS: "habilitado", USUARIOS: "habilitado",
        TALLER: "habilitado",
    },
}


def permite(sid, permisos):
    return {"tipo": "permite", "sid": sid, "permisos": set(permisos)}


def niega(sid, permisos):
    return {"tipo": "niega", "sid": sid, "permisos": set(permisos)}


# Una lista por archivo, en el orden en que la muestra icacls.
LISTAS = {
    "encargos.txt": [
        niega(APRENDICES, {"WD", "AD"}),
        permite(USUARIOS, LETRAS["R"]),
        permite(TALLER, LETRAS["M"]),
    ],
    "caja.txt": [
        permite(CELESTE, LETRAS["M"]),
        permite(ADMINISTRADORES, LETRAS["F"]),
    ],
    "planos.txt": [
        permite(RAMIRO, LETRAS["R"]),
        niega(APRENDICES, {"RD"}),
        permite(TALLER, LETRAS["M"]),
    ],
    "agenda.txt": [
        niega(ADMINISTRADORES, {"WD", "AD"}),
        permite(TALLER, LETRAS["M"]),
    ],
}

# Los seis pedidos de la parte 2: token, archivo y permisos que pide el programa.
PEDIDOS = {
    1: ("ramiro", "encargos.txt", LEER),
    2: ("ramiro", "encargos.txt", CAMBIAR),
    3: ("celeste", "encargos.txt", LEER_Y_CAMBIAR),
    4: ("nelida-comun", "encargos.txt", LEER_Y_CAMBIAR),
    5: ("ramiro", "planos.txt", LEER_Y_CAMBIAR),
    6: ("nelida-elevado", "caja.txt", LEER),
}
