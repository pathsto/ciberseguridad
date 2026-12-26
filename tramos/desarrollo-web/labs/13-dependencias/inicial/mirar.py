"""Hace siete pedidos a la aplicación y muestra el código de cada respuesta.
Makes seven requests to the application and shows the code of each response.

    python mirar.py

No levanta un servidor ni toca una base tuya. / It starts no server and touches no database of yours.
"""
import tempfile
from importlib.metadata import version
from pathlib import Path

from app import crear_base, create_app


def pedidos(cliente):
    def enviar(detalle):
        return cliente.post("/arreglos", data={"titulo": "Luz quemada", "detalle": detalle, "sector": "Escalera"})

    yield "POST /arreglos", enviar("La del pasillo.")
    yield "GET  /arreglos", cliente.get("/arreglos")
    yield "GET  /arreglos/1", cliente.get("/arreglos/1")
    yield "GET  /arreglos/99", cliente.get("/arreglos/99")
    yield "GET  /arreglos/999…  (30 cifras / digits)", cliente.get("/arreglos/" + "9" * 30)
    yield "GET  /arreglos/999…  (5000 cifras / digits)", cliente.get("/arreglos/" + "9" * 5000)
    yield "POST /arreglos  (600 kB)", enviar("a" * 600_000)


def main():
    print(f"Flask {version('flask')}, Werkzeug {version('werkzeug')}")
    with tempfile.TemporaryDirectory() as carpeta:
        base = Path(carpeta) / "mirar.db"
        crear_base(base)
        app = create_app({"BASE": base})
        app.logger.disabled = True  # sin esto, cada 500 muestra su error / otherwise each 500 shows its error
        for numero, (pedido, respuesta) in enumerate(pedidos(app.test_client()), 1):
            print(f"{numero}  {pedido:<44} {respuesta.status_code}")


if __name__ == "__main__":
    main()
