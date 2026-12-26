"""Muestra qué HTML sale del servidor con cada variante. No ejecuta nada: eso lo hace el navegador."""
from apoyo import Taller
from variantes import VARIANTES

MARCAS = {"titulo": "<h1", "apellido": 'name="apellido"', "foto": "<a href", "equipo": "const REPARACION"}


def mostrar(nombre, texto, marca):
    print(nombre)
    renglones = [r.strip() for r in texto.splitlines() if marca in r]
    for renglon in renglones or ["(no aparece)"]:
        print("  ", renglon)


taller = Taller()
carla = taller.cliente("carla")
for campo, marca in MARCAS.items():
    numero = taller.cargar(**{campo: VARIANTES[campo]})
    mostrar(campo, carla.get(f"/reparaciones/{numero}").text, marca)
taller.cerrar()

taller = Taller()
numero = taller.cargar(comentario=VARIANTES["comentario"])
respuesta = taller.cliente("carla").get(f"/reparaciones/{numero}/comentarios")
print("comentario, que llega aparte como", respuesta.mimetype)
print("  ", respuesta.get_json()[0]["texto"])
taller.cerrar()

taller = Taller()
taller.cargar(titulo=VARIANTES["titulo"])
mostrar("resumen del agente, con la variante del título", taller.cliente("carla").get("/resumen").text, "cambiado")
taller.cerrar()
