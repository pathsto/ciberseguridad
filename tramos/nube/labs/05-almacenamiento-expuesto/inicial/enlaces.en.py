"""A signed URL, in small. For studying: the provider signs with its own format."""
import hmac

from piezas import CLAVE, ENTRA, FIRMA, VENCIDO, texto_a_firmar


def firmar(secreto, pedido):
    """Sign. Gap 4. The HMAC with SHA-256 of texto_a_firmar(pedido), the text to sign, in hexadecimal. secreto is the secret."""
    raise NotImplementedError("gap 4")


def revisar_enlace(pedido, claves, ahora):
    """Check a link. Gap 5. Returns ENTRA (gets in), or why it is rejected: CLAVE (key), FIRMA (signature) or VENCIDO (expired).

    pedido (request) carries "ruta" (path), "clave" (key), "vence" (expires) and "firma" (signature). claves (keys)
    is a dictionary: the name of each key in force and its secret. ahora (now) and pedido["vence"] are times like
    2027-03-15T10:15:00Z: in this form, < and >= compare them correctly.
    """
    raise NotImplementedError("gap 5")
