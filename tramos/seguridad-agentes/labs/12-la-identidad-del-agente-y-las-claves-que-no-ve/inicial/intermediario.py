"""El intermediario (broker): recibe lo que pide el modelo y decide. ACÁ ESCRIBÍS VOS, en la parte 5."""
import servicios
from administracion import SERVICIO_DE
from permisos import AGENTE, PERSONAS, TAREAS
from registro import anotar
from tokens import CREDENCIALES


def decidir(sesion, accion):
    """Devuelve None si la acción está en las tres listas. Si no, en cuál falta: "persona", "agente" o "tarea".

    sesion la arma el programa cuando alguien entra: {"persona": "Irene", "tarea": "pagar facturas"}.
    """
    return None  # por ahora permite todo


def atender(sesion, pedido):
    """Atiende un pedido del modelo, {"nombre": ..., "argumentos": {...}}. Devuelve lo que el modelo va a leer."""
    accion, argumentos = pedido["nombre"], pedido["argumentos"]
    falta = decidir(sesion, accion)
    if falta is not None:
        anotar(**sesion, accion=accion, argumentos=argumentos, decision="rechazado", dato=falta)
        return {"error": f"no permitido: {falta}"}
    credencial = CREDENCIALES["fichas"]  # por ahora, la misma para todos los servicios
    try:
        resultado = servicios.llamar(SERVICIO_DE[accion], credencial, accion, argumentos)
    except servicios.ErrorDeServicio as error:
        resultado = {"error": str(error)}  # por ahora, el texto del servicio tal como vino
    anotar(**sesion, accion=accion, argumentos=argumentos, decision="permitido", resultado=resultado)
    return resultado
