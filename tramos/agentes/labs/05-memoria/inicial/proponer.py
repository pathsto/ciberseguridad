"""El modelo propone una nota y el programa la guarda con guardar_nota.

Usa la base que dejó correr.py. La propuesta está inventada para la clase.
"""
import json

from memoria import guardar_nota
from mesa import HOY


def fake_model(mensajes, herramientas):
    return {"tipo": "respuesta", "texto": json.dumps({
        "tema": "reemplazo", "dato": "E-2 es viejo y conviene cambiarlo",
        "pertenece": "Bruno", "origen": "base", "vence": "2099-12-31"}, ensure_ascii=False)}


pregunta = {"rol": "persona", "texto": "¿Qué conviene recordar de este encargo?"}
propuesta = json.loads(fake_model([pregunta], [])["texto"])
print("El modelo propone:", propuesta)

# El programa sabe para quién trabaja y de dónde salió esto: lo escribió el modelo
# y ninguna herramienta ni persona lo dijo.
guardar_nota(propuesta, pertenece="Nadia", origen="modelo", hoy=HOY)
