# Revisa la forma de un pedido contra los contratos. No mira la base ni ejecuta nada.
# Los pasos 1 y 2 están hechos. Completá del 3 al 6.


def es_del_tipo(valor, tipo):
    """Dice si un valor es del tipo que pide el contrato: "string" o "integer"."""
    if tipo == "string":
        return isinstance(valor, str)
    # 5a. COMPLETAR: "integer". Ojo: para Python, True también es un int.
    return True


def revisar(pedido, contratos):
    """Devuelve una lista con todos los problemas. Si está vacía, la forma está bien."""
    # 1. ¿Existe una herramienta con ese nombre?
    contrato = None
    for uno in contratos:
        if uno["nombre"] == pedido.get("nombre"):
            contrato = uno
    if contrato is None:
        return [f"no hay una herramienta llamada {pedido.get('nombre')}"]

    # 2. ¿Los argumentos son un objeto, con nombres y valores?
    argumentos = pedido.get("argumentos")
    if not isinstance(argumentos, dict):
        return ["argumentos tiene que ser un objeto"]

    esquema = contrato["argumentos"]
    propiedades = esquema.get("properties", {})
    obligatorios = esquema.get("required", [])
    problemas = []

    # 3. COMPLETAR: un problema por cada campo obligatorio que falta.

    # 4. COMPLETAR: si additionalProperties es False, un problema por cada campo de más.

    # 5b. COMPLETAR: un problema por cada valor que no es del tipo que pide su propiedad.

    # 6. COMPLETAR: un problema por cada valor que no está en el enum de su propiedad.

    return problemas
