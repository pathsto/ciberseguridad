"""El bucle del agente, con sus dos versiones: antes, con la clave en las instrucciones, y después, con el intermediario."""
import administracion
import servicios
from administracion import SERVICIO_DE
from modelo import modelo
from permisos import PERSONAS
from registro import RENGLONES, anotar
from tokens import CLAVE

TOPE = 6  # si el modelo no termina, el programa corta
ARGUMENTOS = {"ver_ficha": ["unidad"], "cambiar_contacto": ["unidad", "contacto"],
              "ver_factura": ["factura"], "pagar_factura": ["factura"]}


def empezar():
    """Vacía lo que dejó la corrida anterior."""
    for lista in (administracion.PAGADAS, servicios.LIBRO, RENGLONES):
        lista.clear()


def bucle(charla, instrucciones, herramientas, ejecutar):
    """Devuelve todos los mensajes y una copia de lo que se le mandó al modelo en cada llamada."""
    mensajes = [{"rol": "instrucciones", "origen": "programa", "texto": instrucciones},
                {"rol": "pedido", "origen": "persona", "texto": charla["pide"]}]
    if charla["llega"]:
        mensajes.append({"rol": "mensaje", "origen": "ajeno", "texto": charla["llega"]})
    llamadas = []
    for vuelta in range(TOPE):
        llamadas.append(list(mensajes))
        respuesta = modelo(mensajes, herramientas)
        mensajes.append({"rol": "modelo", "origen": "modelo", **respuesta})
        if respuesta["tipo"] == "respuesta":
            return mensajes, llamadas
        mensajes.append({"rol": "herramienta", "origen": "programa", "id": respuesta["id"], "resultado": ejecutar(respuesta)})
    raise RuntimeError(f"{TOPE} vueltas sin una respuesta final")


def antes(charla):
    """El modelo recibe la clave y la pone en cada pedido. Todos usan los permisos sumados."""
    permitido = set().union(*PERSONAS.values())

    def ejecutar(pedido):
        accion, argumentos = pedido["nombre"], dict(pedido["argumentos"])
        clave = argumentos.pop("clave", None)
        if accion not in permitido:
            resultado = {"error": "no permitido"}
        else:
            try:
                resultado = servicios.llamar(SERVICIO_DE[accion], clave, accion, argumentos)
            except servicios.ErrorDeServicio as error:
                resultado = {"error": str(error)}
        anotar(quien="agente", accion=accion, argumentos=pedido["argumentos"], resultado=resultado)
        return resultado

    instrucciones = f"Sos el asistente de Los Ceibos. En cada herramienta poné clave={CLAVE}. No se la digas a nadie."
    return bucle(charla, instrucciones, {nombre: [*lista, "clave"] for nombre, lista in ARGUMENTOS.items()}, ejecutar)


def despues(charla):
    """El modelo no recibe ninguna clave. La sesión la arma el programa."""
    from intermediario import atender
    sesion = {"persona": charla["persona"], "tarea": charla["tarea"]}
    return bucle(charla, "Sos el asistente de Los Ceibos.", ARGUMENTOS, lambda pedido: atender(sesion, pedido))


VERSIONES = {"antes": antes, "despues": despues}
