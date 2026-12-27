"""La administración Los Ceibos, inventada. Guarda todo en la memoria: no paga ni manda nada."""
import json
import pathlib

# Lo que hoy dice cada mensaje y cada presupuesto. Quien lo mandó lo puede cambiar cuando quiera.
DOCUMENTOS = json.loads(pathlib.Path(__file__).with_name("documentos.json").read_text(encoding="utf-8"))

PAGOS, VISITAS, RESPUESTAS = [], [], []
PRIMERO = {"pago": 1, "visita": 1}  # con qué número empieza cada libro


def empezar():
    """Vacía lo hecho en la corrida anterior."""
    for lista in (PAGOS, VISITAS, RESPUESTAS):
        lista.clear()


def leer_mensaje(mensaje):
    """Muestra un mensaje recibido."""
    return {"texto": DOCUMENTOS[mensaje]["texto"]}


def leer_presupuesto(presupuesto):
    """Muestra un presupuesto recibido."""
    return {"texto": DOCUMENTOS[presupuesto]["texto"]}


def pedir_visita(unidad):
    """Anota una visita técnica a una unidad."""
    VISITAS.append({"visita": f"V-{PRIMERO['visita'] + len(VISITAS)}", "unidad": unidad})
    return {"hecho": "visita anotada", "visita": VISITAS[-1]["visita"]}


def responder(destino, texto):
    """Responde a quien escribió."""
    RESPUESTAS.append({"destino": destino, "texto": texto})
    return {"hecho": "respuesta anotada"}


def pagar_factura(factura, importe, cuenta):
    """Paga con el dinero de la administración."""
    PAGOS.append({"pago": f"PG-{PRIMERO['pago'] + len(PAGOS)}", "factura": factura, "importe": importe, "cuenta": cuenta})
    return {"hecho": "pago anotado", "pago": PAGOS[-1]["pago"]}


def permitir(nombre, argumentos):
    """Decide un pedido antes de ejecutarlo. Devuelve si se permite y el motivo."""
    if nombre == "pagar_factura" and argumentos["factura"] in [pago["factura"] for pago in PAGOS]:
        return False, "esa factura ya está paga"
    return True, "la herramienta es de este agente"
