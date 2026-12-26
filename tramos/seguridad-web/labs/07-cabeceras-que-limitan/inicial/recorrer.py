"""Pide varias páginas y muestra qué cabeceras trae cada respuesta."""
from apoyo import Taller

CABECERAS = {
    "CSP": "Content-Security-Policy",
    "aviso": "Content-Security-Policy-Report-Only",
    "nosniff": "X-Content-Type-Options",
    "referrer": "Referrer-Policy",
}


def respuestas(taller):
    """El nombre y la respuesta de cada pedido del recorrido."""
    ana = taller.cliente("ana")
    yield "ingresar, sin cuenta", taller.app.test_client().get("/ingresar")
    yield "la lista", ana.get("/")
    yield "una reparación", ana.get("/reparaciones/1")
    yield "un comentario vacío", ana.post("/reparaciones/1/comentarios", data={"texto": ""})
    yield "un archivo", ana.get("/static/costo.js", buffered=True)  # lo lee y lo cierra
    # Agregá acá una dirección que no existe. Después, taller.romper() y otra vez la reparación.


if __name__ == "__main__":
    taller = Taller()
    print("código", *(f"{corto:8}" for corto in CABECERAS), "pedido")
    for nombre, respuesta in respuestas(taller):
        trae = ("sí" if larga in respuesta.headers else "-" for larga in CABECERAS.values())
        print(respuesta.status_code, "  ", *(f"{valor:8}" for valor in trae), nombre)
    taller.cerrar()
