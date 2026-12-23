"""La función ya resuelta. Abrila después de intentar la tuya."""


def decidir(token, lista, pedido):
    if lista is None:
        return "permitido", None
    faltan = set(pedido)
    for numero, entrada in enumerate(lista, start=1):
        uso = token.get(entrada["sid"])
        if uso is None:
            continue
        if entrada["tipo"] == "niega":
            if faltan & entrada["permisos"]:
                return "negado", numero
        elif uso == "habilitado":
            faltan = faltan - entrada["permisos"]
            if not faltan:
                return "permitido", numero
    return "negado", None
