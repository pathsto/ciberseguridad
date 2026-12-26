"""Qué puede hacer Alma, que es clienta, en su reparación y en su perfil. No abre ningún puerto."""
from apoyo import ALMA, TERE, Taller

with Taller() as t:
    alma = t.entrar(ALMA)
    pagina = alma.get("/reparaciones/1")
    boton = "sí" if "Asignar" in pagina.text else "no"
    print(f"1. La página de la reparación 1 contesta {pagina.status_code}. ¿Muestra el botón «Asignar»? {boton}")

    def mandar(numero, direccion, formulario, tabla, fila, campo):
        antes = t.leer(tabla, fila)[campo]
        respuesta = alma.post(direccion, data=formulario)
        ahora = t.leer(tabla, fila)[campo]
        print(f"{numero}. POST {direccion} con {formulario} contesta {respuesta.status_code}. "
              f"En la base, {campo}: {antes} -> {ahora}")

    mandar(2, "/reparaciones/1/asignar", {"tecnico": str(TERE)}, "reparaciones", 1, "tecnico_id")
    mandar(3, "/reparaciones/1/editar", {"costo": "1"}, "reparaciones", 1, "costo")
    print(f"4. GET /costos contesta {alma.get('/costos').status_code}")
    mandar(5, "/perfil", {"rol": "coordinacion"}, "cuentas", ALMA, "rol")
    print(f"6. GET /costos contesta {alma.get('/costos').status_code}")
