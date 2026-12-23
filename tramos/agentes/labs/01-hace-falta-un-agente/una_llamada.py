# Llama una sola vez al fake model por cada pedido que las cuatro reglas no resolvieron.
from comun import YA_RESUELTOS, comparar, leer, leer_tabla
from modelo import modelo

INSTRUCCIONES = (
    "Sos la mesa de ayuda. Contestá con «tarea», el equipo y una acción del catálogo; con «respuesta» y un tema; "
    "con «aviso» y a quién; o con «persona». Después de dos puntos, decí por qué."
)


def preguntar(pedido):
    mensajes = [
        {"rol": "sistema", "contenido": INSTRUCCIONES},
        {"rol": "usuario", "contenido": f"{pedido['id']}. Equipo: {pedido['equipo'] or 'ninguno'}. {pedido['texto']}"},
    ]
    return mensajes, modelo(mensajes, [])   # sin herramientas: solo puede contestar


if __name__ == "__main__":
    tabla = leer_tabla()
    quedan = [p for p in leer("pedidos.json") if p["id"] not in YA_RESUELTOS]
    mensajes, vuelta = preguntar(quedan[0])
    print("Un pedido, entero. Lo que recibe el modelo:")
    for mensaje in mensajes:
        print(f"  {mensaje['rol']}: {mensaje['contenido']}")
    print(f"Lo que devuelve:\n  {vuelta}\n")
    print("Los ocho. Las respuestas están escritas para la clase: no salieron de ningún modelo.")
    for pedido in quedan:
        texto = preguntar(pedido)[1]["texto"]
        esperado = tabla[pedido["id"]]["esperado"]
        igual = "?" if not esperado else "igual" if comparar(texto.split(":")[0], esperado) == "bien" else "distinto"
        print(f"{pedido['id']}  {igual:9} {texto}")
