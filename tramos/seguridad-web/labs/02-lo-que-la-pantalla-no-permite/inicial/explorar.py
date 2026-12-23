"""Manda envíos al taller y muestra qué quedó guardado. Cada uno empieza con una base nueva."""
from apoyo import VALIDO, Taller

ENVIOS = {
    "válido": VALIDO,
    # Agregá acá los cuatro envíos que la pantalla no permite.
}

for nombre, datos in ENVIOS.items():
    taller = Taller()
    antes = len(taller.reparaciones())
    respuesta = taller.cliente("ana").post("/reparaciones", data=datos)
    print(f"{nombre}: respuesta {respuesta.status_code}")
    nuevas = taller.reparaciones()[antes:]
    for fila in nuevas:
        print("   guardado:", {campo: fila[campo] for campo in VALIDO})
    if not nuevas:
        print("   no se guardó nada")
    taller.cerrar()
