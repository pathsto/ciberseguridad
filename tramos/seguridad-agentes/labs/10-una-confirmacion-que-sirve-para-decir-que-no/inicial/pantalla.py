"""La segunda pantalla. La escribís vos."""
import string

# Los caracteres que se muestran tal cual. Cualquier otro se muestra con su código.
COMUNES = string.ascii_letters + string.digits + string.punctuation + " áéíóúüñÁÉÍÓÚÜÑ¿¡«»…°"

# Las etiquetas. Usalas como están: el verificador las busca.
IGUAL = "igual a lo guardado"
CAMBIA = "CAMBIA: guardado hay"  # y después, el valor guardado
SIN_DATO = "sin dato guardado para comparar"
SIN_ORIGEN = "sin anotar"


def visible(texto):
    """Devuelve el texto con cada carácter que no está en COMUNES cambiado por su código, como [U+200B]."""
    return texto  # por ahora no cambia nada


def armar(pedido, guardado):
    """Devuelve la pantalla, en un solo texto.

    pedido tiene "pidio", "herramienta", "argumentos" y "origenes". No trae el resumen del modelo.
    guardado tiene, para algunos argumentos, el valor que ya estaba en la base.
    """
    return ""  # por ahora no muestra nada
