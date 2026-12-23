# El ciclo completo con un fake model: una función que contesta con un guion ya escrito.
# No usa internet y no entiende nada: muestra por dónde pasa cada mensaje.
from comun import atender, leer_json, mostrar
from herramientas import base_nueva
from validador import revisar

GUION = [
    {"tipo": "herramienta", "id": "1", "nombre": "crear_tarea", "argumentos": {"equipo": "E-9"}},
    {"tipo": "herramienta", "id": "2", "nombre": "crear_tarea", "argumentos": {"equipo": "E-9", "accion": "revisar"}},
    {"tipo": "respuesta", "texto": "No encuentro el equipo E-9. ¿Me confirmás el número? Todavía no creé ninguna tarea."},
]


def modelo(mensajes, herramientas):
    """Un modelo de verdad leería los mensajes y los contratos. Este cuenta por dónde va y sigue el guion."""
    return GUION[sum(mensaje["rol"] == "modelo" for mensaje in mensajes)]


base = base_nueva()
contratos = leer_json("contratos.json")
mensajes = [{"rol": "persona", "contenido": "Inés: revisen el E-9, que hace ruido."}]
while mensajes[-1]["rol"] != "modelo" or mensajes[-1]["contenido"]["tipo"] != "respuesta":
    contestacion = modelo(mensajes, contratos)
    mensajes.append({"rol": "modelo", "contenido": contestacion})
    if contestacion["tipo"] == "herramienta":
        mensajes.append(atender(base, contestacion, contratos, revisar))

for mensaje in mensajes:
    quien = mensaje["rol"] + (" " + mensaje["id"] if "id" in mensaje else "")
    contenido = mensaje["contenido"]
    if mensaje["rol"] == "modelo":
        if contenido["tipo"] == "herramienta":
            contenido = f"pide {contenido['nombre']} {contenido['argumentos']}, con id {contenido['id']}"
        else:
            contenido = contenido["texto"]
    print(quien.ljust(14), contenido)
print()
mostrar(base)
