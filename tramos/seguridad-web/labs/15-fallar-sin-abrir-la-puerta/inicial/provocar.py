"""Provoca las tres fallas en un taller de prueba y muestra qué quedó. No cambia tus datos."""
import html
import re

from apoyo import CLAVE, Taller

taller = Taller()
ana, tomas = taller.cliente("ana"), taller.cliente("tomas")

print("== 1. El permiso")
respuesta = ana.get("/reparaciones/4")
titulo = re.search(r"<h1>(.*?)</h1>", respuesta.text, re.S)
print("Ana pide la reparación 4, que es de Bruno. Código:", respuesta.status_code)
print("Título de la página:", html.unescape(titulo[1]) if titulo else "(ninguno)")

print("== 2. La operación")
print("Antes:  ", *taller.como_quedo(3))
respuesta = tomas.post("/reparaciones/3/terminar")
print("Tomás termina la 3 y no quedan baterías. Código:", respuesta.status_code)
print("Después:", *taller.como_quedo(3))

print("== 3. La página de error de Tomás")
cuerpo = respuesta.text.partition("</form>")[2]
renglones = html.unescape(re.sub(r"<[^>]+>", "", cuerpo)).split("\n")
renglones = [r for r in renglones if r.strip(" ^~")]
if len(renglones) > 12:
    # Se muestran el comienzo, lo que nombra archivos del taller y el final.
    propios = [i for i, r in enumerate(renglones) if re.search(r"[\\/]taller[\\/]\w+\.py", r)]
    renglones = renglones[:2] + ["  (...)"] + [r for i in propios for r in renglones[i:i + 2]] + renglones[-1:]
print("\n".join(renglones))

print("== 4. El registro")
taller.visita().post("/ingresar", data={"nombre": "ana", "clave": CLAVE + "x"})
taller.visita().post("/ingresar", data={"nombre": "ana", "clave": CLAVE})
nombre = "ana\n10/03 09:00 carla salir cuenta:carla"  # un nombre con un salto de línea
taller.visita().post("/ingresar", data={"nombre": nombre, "clave": "x"})
ana.get("/resumen")
print(taller.registro(), end="")
taller.cerrar()
