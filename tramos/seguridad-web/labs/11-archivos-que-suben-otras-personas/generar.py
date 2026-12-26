"""Genera los archivos de la práctica. Son inofensivos y ninguno sale de tu computadora.

    python generar.py     los escribe en trabajo/archivos y muestra con qué nombre y tipo se mandan
"""
import pathlib
from typing import NamedTuple

from datos import ALMA, BRUNO, imagen


class Envio(NamedTuple):
    clave: str       # cómo lo llama la práctica
    cuenta: int      # quién lo sube
    reparacion: int  # a qué reparación
    nombre: str      # el nombre que viaja en el pedido
    tipo: str        # el tipo que dice ser
    contenido: bytes


PAGINA = """<!doctype html>
<title>Una página</title>
<h1>Esto es una página, no una foto</h1>
<script>document.title = "cambiado"</script>
""".encode()


def pdf():
    """Un PDF de una hoja en blanco."""
    partes = [b"<< /Type /Catalog /Pages 2 0 R >>", b"<< /Type /Pages /Kids [3 0 R] /Count 1 >>",
              b"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 200 200] >>"]
    todo, lugares = b"%PDF-1.4\n", []
    for n, parte in enumerate(partes, 1):
        lugares.append(len(todo))
        todo += b"%d 0 obj\n%s\nendobj\n" % (n, parte)
    tabla = b"".join(b"%010d 00000 n \n" % lugar for lugar in lugares)
    return (todo + b"xref\n0 4\n0000000000 65535 f \n" + tabla
            + b"trailer\n<< /Size 4 /Root 1 0 R >>\nstartxref\n%d\n%%%%EOF\n" % len(todo))


FOTO = imagen(200, 60, 40)

ENVIOS = [
    Envio("foto", ALMA, 1, "radio.png", "image/png", FOTO),
    Envio("texto", ALMA, 1, "notas.png", "image/png", "Esto es un texto, no una foto.\n".encode()),
    Envio("puntos", ALMA, 1, "../logo.png", "image/png", imagen(240, 120, 0)),
    Envio("pagina", ALMA, 1, "frente.png", "text/html", PAGINA),
    Envio("igual-1", ALMA, 1, "pantalla.png", "image/png", imagen(40, 90, 200)),
    Envio("igual-2", BRUNO, 2, "pantalla.png", "image/png", imagen(60, 160, 80)),
    Envio("grande", ALMA, 1, "enorme.png", "image/png", imagen(200, 60, 40, lado=1000, nivel=0)),
    Envio("presupuesto", ALMA, 1, "presupuesto.pdf", "application/pdf", pdf()),
    Envio("ajena", ALMA, 2, "otra.png", "image/png", imagen(150, 150, 150)),
    Envio("mezcla", ALMA, 1, "tapa.png", "image/png", FOTO + "Este texto viaja pegado detrás de la foto.\n".encode()),
]


if __name__ == "__main__":
    carpeta = pathlib.Path(__file__).resolve().parent / "trabajo" / "archivos"
    carpeta.mkdir(parents=True, exist_ok=True)
    print(f"{'archivo':<12} {'se manda como':<16} {'dice ser':<16} {'bytes':>8}  empieza con")
    for envio in ENVIOS:
        # En tu disco llevan un nombre simple: el de la tabla viaja solo en el pedido.
        final = ".pdf" if envio.clave == "presupuesto" else ".html" if envio.clave == "pagina" else ".png"
        (carpeta / (envio.clave + final)).write_bytes(envio.contenido)
        print(f"{envio.clave:<12} {envio.nombre:<16} {envio.tipo:<16} {len(envio.contenido):>8}  "
              f"{str(envio.contenido[:8])[1:]}")
    print("Quedaron en trabajo/archivos.")
