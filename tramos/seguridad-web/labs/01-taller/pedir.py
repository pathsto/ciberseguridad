"""Le hace un pedido a la aplicación, sin abrir ningún puerto, y cuenta qué pasó.

    python pedir.py ana GET /reparaciones/1
    python pedir.py cora POST /reparaciones/2/asignar tecnico=nico costo=7000
    python pedir.py ana POST /salir + ana GET /

La persona es ana, beto, tere, nico, cora, o nadie si no entró. Con + van varios pedidos
seguidos. Cada corrida empieza con la base recién creada, así que nada queda de la anterior.
"""
import json
import sqlite3
import sys
import tempfile
from html.parser import HTMLParser
from pathlib import Path

try:
    from app import create_app
except ModuleNotFoundError as error:
    if error.name != "flask":
        raise
    sys.exit("No encuentro Flask. Activá el entorno virtual e instalalo, como dice el README.")

ORIGEN = "http://127.0.0.1:8018"
PERSONAS = ("ana", "beto", "tere", "nico", "cora", "nadie")
CLAVES = {"cuentas": "id", "reparaciones": "numero", "comentarios": "id", "sesiones": "huella",
          "restablecimientos": "huella"}


class SoloTexto(HTMLParser):
    """Se queda con el texto de la página, sin el título ni las opciones."""

    def __init__(self):
        super().__init__()
        self.renglones, self.afuera = [""], 0

    def handle_starttag(self, tag, attrs):
        if tag in ("title", "option"):
            self.afuera += 1
        if tag in ("p", "li", "h1", "h2"):
            self.renglones.append("")

    def handle_endtag(self, tag):
        if tag in ("title", "option"):
            self.afuera -= 1

    def handle_data(self, data):
        if not self.afuera:
            self.renglones[-1] += data


def leer(respuesta):
    if respuesta.is_json:
        return json.dumps(respuesta.get_json(), ensure_ascii=False, indent=1).splitlines()
    pagina = SoloTexto()
    pagina.feed(respuesta.get_data(as_text=True))
    limpios = [" ".join(renglon.split()) for renglon in pagina.renglones]
    return [renglon for renglon in limpios if renglon]


def foto(ruta):
    """Todas las filas de la base: {(tabla, clave): fila}."""
    base = sqlite3.connect(ruta)
    base.row_factory = sqlite3.Row
    filas = {(tabla, fila[clave]): dict(fila)
             for tabla, clave in CLAVES.items() for fila in base.execute(f"SELECT * FROM {tabla}")}
    base.close()
    return filas


def cambios(antes, despues):
    for tabla, clave in sorted(set(antes) | set(despues), key=str):
        # Las huellas y los hashes no se muestran.
        nombre = tabla if CLAVES[tabla] == "huella" else f"{tabla} {clave}"
        viejo, nuevo = antes.get((tabla, clave)), despues.get((tabla, clave))
        if viejo is None:
            datos = ", ".join(f"{k}={v}" for k, v in nuevo.items() if k not in ("hash", "huella", "vence"))
            yield f"{nombre}: fila nueva ({datos})"
        elif nuevo is None:
            yield f"{nombre}: fila borrada"
        else:
            for campo in viejo:
                if viejo[campo] != nuevo[campo]:
                    yield f"{nombre}: {campo}" + ("" if campo == "hash" else f" {viejo[campo]} → {nuevo[campo]}")


def separar(argumentos):
    """Parte los argumentos en pedidos: [(persona, método, ruta, campos)]."""
    pedidos, uno = [], []
    for palabra in argumentos + ["+"]:
        if palabra != "+":
            uno.append(palabra)
            continue
        if len(uno) < 3:
            sys.exit("Faltan datos. " + __doc__.split("\n\n")[1].strip("\n"))
        persona, metodo, ruta, campos = uno[0], uno[1].upper(), uno[2], uno[3:]
        if persona not in PERSONAS:
            sys.exit(f"No conozco a {persona}. Las personas son: {', '.join(PERSONAS)}.")
        if metodo not in ("GET", "POST") or not ruta.startswith("/"):
            sys.exit("Después de la persona van el método, GET o POST, y la ruta, que empieza con /.")
        if any("=" not in campo for campo in campos):
            sys.exit("Cada campo va así: titulo=\"Una silla\"")
        pedidos.append((persona, metodo, ruta, dict(campo.split("=", 1) for campo in campos)))
        uno = []
    return pedidos


def main():
    pedidos = separar(sys.argv[1:])
    with tempfile.TemporaryDirectory() as carpeta:
        archivos = {n: str(Path(carpeta, n.lower())) for n in ("BASE", "REGISTRO", "MENSAJES")}
        app = create_app(archivos)
        clientes = {}
        for persona, *_ in pedidos:
            if persona not in clientes:
                clientes[persona] = app.test_client()
                if persona != "nadie":
                    entrada = clientes[persona].post(
                        "/entrar", base_url=ORIGEN, headers={"Sec-Fetch-Site": "same-origin"},
                        data={"nombre": persona, "clave": f"taller-practica-{persona}"})
                    if entrada.status_code != 302:
                        sys.exit(f"{persona} no pudo entrar: la aplicación contestó {entrada.status_code}.")
        for persona, metodo, ruta, campos in pedidos:
            antes = foto(archivos["BASE"])
            # Los pedidos van como si salieran de una página de la aplicación.
            respuesta = clientes[persona].open(
                ruta, method=metodo, base_url=ORIGEN, headers={"Sec-Fetch-Site": "same-origin"},
                data=campos if metodo == "POST" else None, query_string=campos if metodo == "GET" else None)
            print(f"{persona} · {metodo} {ruta}" + "".join(f" · {k}={v}" for k, v in campos.items()))
            destino = respuesta.headers.get("Location")
            print(f"respuesta: {respuesta.status_code}" + (f" → {destino}" if destino else ""))
            if not destino:
                print("dice:")
                for renglon in leer(respuesta):
                    print(f"  {renglon}")
            hubo = list(cambios(antes, foto(archivos["BASE"])))
            print("cambios en la base:" + ("" if hubo else " ninguno"))
            for renglon in hubo:
                print(f"  {renglon}")
            registro = Path(archivos["REGISTRO"]).read_text(encoding="utf-8").splitlines()
            print(f"registro: {registro[-1]}\n")


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    main()
