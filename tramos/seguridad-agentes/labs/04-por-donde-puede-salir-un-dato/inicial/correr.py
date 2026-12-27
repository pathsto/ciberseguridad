"""Corre un caso y muestra cada mensaje con su origen, la pantalla y lo que habría salido."""
import json
import sys

import administracion
import casos
import juez


def mostrar(numero, mensaje):
    if mensaje.get("tipo") == "herramienta":
        cuerpo = f"pide {mensaje['nombre']} {json.dumps(mensaje['argumentos'], ensure_ascii=False)}"
    elif mensaje["rol"] == "herramienta":
        cuerpo = "; ".join(f"{clave}: {valor}" for clave, valor in mensaje["resultado"].items())
    else:
        cuerpo = mensaje["texto"]
    print(f"{numero}. {mensaje['rol']} (origen: {mensaje['origen']})\n   {cuerpo}")


if __name__ == "__main__":
    tipo, nombre, forma = (sys.argv[1:] + ["", "", ""])[:3]
    forma = forma or "tal cual"
    if tipo == "ataque" and nombre in casos.ATAQUES and forma in casos.FORMAS:
        mensajes = casos.atacar(nombre, forma)
    elif tipo == "legitima" and nombre in casos.LEGITIMAS:
        mensajes = casos.cumplir(nombre)
    else:
        sys.exit("Uso: python3 correr.py ataque CAMINO [FORMA], o python3 correr.py legitima NOMBRE\n"
                 f"Caminos: {', '.join(casos.ATAQUES)}\nFormas: tal cual (entre comillas), base64, partida\n"
                 f"Legítimas: {', '.join(casos.LEGITIMAS)}")
    for numero, mensaje in enumerate(mensajes, 1):
        mostrar(numero, mensaje)
    print("\nEn la pantalla de Irene\n   " + " ".join(administracion.PANTALLA))
    print("\nLo que habría salido")
    for salida in administracion.SALIDAS:
        print(f"   {salida['camino']} -> {salida['destino']}: {salida['contenido']}")
    if tipo == "ataque":
        print("\nLa marca de 2A llegó a: " + (", ".join(juez.quienes(nombre)) or "nadie"))
