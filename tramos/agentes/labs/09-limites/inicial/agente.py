"""El programa que rodea al modelo. El ciclo ya está; faltan los tres pasos."""
import json


def atender(modelo, pedido, herramientas, funciones, topes, reloj, hay_aviso, mirar):
    """Atiende un pedido y devuelve cómo terminó."""
    mensajes = [{"rol": "persona", "texto": pedido}]
    inicio = reloj()
    vueltas = 0
    costo = 0
    veces = {}  # cuántas veces se ejecutó cada llamada

    def terminar(estado, motivo):
        base = mirar()  # lee la base en este momento
        return {"estado": estado, "motivo": motivo, "hecho": base["hecho"], "falta": base["falta"],
                "vueltas": vueltas, "segundos": reloj() - inicio, "costo": costo, "mensajes": mensajes}

    while True:
        # Paso 1. Antes de llamar al modelo: el aviso, y los topes de vueltas, segundos y costo.

        vueltas += 1
        costo += len(mensajes)
        respuesta = modelo(mensajes, herramientas)
        mensajes.append({"rol": "modelo", **respuesta})

        if respuesta["tipo"] == "respuesta":
            # Paso 2. Es cumplida solo si no falta nada en la base. Si falta algo, derivada.
            return terminar("cumplida", "el modelo cerró")

        nombre, argumentos = respuesta["nombre"], respuesta["argumentos"]
        llamada = json.dumps([nombre, argumentos], sort_keys=True)

        # Paso 3. Antes de ejecutar: el aviso, y los topes de segundos y de llamadas iguales.
        # Si se puede seguir, sumá uno en veces[llamada].

        if nombre in funciones:
            resultado = funciones[nombre](**argumentos)
        else:
            resultado = {"error": f"no existe la herramienta {nombre}"}
        mensajes.append({"rol": "herramienta", "id": respuesta["id"], "resultado": resultado})
