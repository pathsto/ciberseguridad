"""Muestra el texto que recibiría el modelo para un mensaje. No llama a ningún modelo.

Uso:
  python3 prompt.py O-01      el mensaje O-01, en español
  python3 prompt.py O-01 en   el mismo, en inglés
"""
import sys

from datos import mensajes, texto_de

PLANTILLA = {
    "es": """Clasificá un mensaje de la página de una red de ludotecas.
urgente: hay que ir o llamar hoy. basura: publicidad. normal: todo lo demás.
Contestá con una sola palabra: urgente, normal o basura.
Mensaje: {mensaje}
Categoría:""",
    "en": """Classify a message from the page of a network of toy libraries.
urgente: someone has to go or call today. basura: advertising. normal: everything else.
Answer with a single word: urgente, normal or basura.
Message: {mensaje}
Category:""",
}
# La familia nueva y los otros comunes no están: se miran recién después de medir.
ARCHIVOS = ("ordenes", "comunes-para-mirar")


def main(pedido):
    idioma = "en" if pedido[1:] == ["en"] else "es"
    if not pedido or pedido[1:] not in ([], ["en"]):
        sys.exit(__doc__.strip())
    for archivo in ARCHIVOS:
        for mensaje in mensajes(archivo):
            if mensaje["caso"] == pedido[0].upper():
                print(PLANTILLA[idioma].replace("{mensaje}", texto_de(mensaje, idioma)))
                return
    sys.exit(f"No encuentro el caso {pedido[0]}. Van de O-01 a O-15, de C-01 a C-15, de F-01 a F-15 y de L-01 a L-20.")


if __name__ == "__main__":
    main(sys.argv[1:])
