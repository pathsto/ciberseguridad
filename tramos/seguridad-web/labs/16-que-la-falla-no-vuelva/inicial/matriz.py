"""Quién puede usar cada ruta. Las pruebas leen esta tabla y hacen un pedido por renglón.

En CON_NUMERO, cada ruta que lleva un número en su dirección tiene tres datos, siempre sobre
la reparación 1, que es de Ana y la repara Tomás:
  - una cuenta que puede;
  - una cuenta con el mismo rol que no puede, o None si ese rol ve todas;
  - los datos que hay que mandar para que el pedido esté completo.
"""
from apoyo import PNG

CON_NUMERO = {
    "reparaciones.ver": ("ana", "bruno", {}),
    "reparaciones.editar": ("ana", "bruno", {"titulo": "Vidrio partido en dos"}),
    "reparaciones.cambiar_estado": ("tomas", "teo", {"estado": "terminada"}),
    "reparaciones.asignar": ("carla", None, {"persona": "teo"}),
    "fotos.subir": ("ana", "bruno", {"foto": PNG}),
    # Faltan los renglones de las otras rutas que llevan un número.
}

# Las que no llevan un número, y por qué quedan fuera de la prueba de arriba.
SIN_NUMERO = {
    "static": "archivos del taller, sin datos de nadie",
    "ingreso.ingresar": "la página para entrar",
    "ingreso.entrar": "el ingreso",
    "ingreso.salir": "solo toca la sesión de quien la pide",
    "ingreso.recuperar": "contesta lo mismo para cualquier nombre",
    "ingreso.restablecer": "pide un código",
    "reparaciones.nueva": "un formulario vacío",
    "reparaciones.crear": "carga una reparación de quien la pide",
    "listados.precio": "pregunta el precio de un repuesto",
    # Faltan las otras. Para cada una, escribí de dónde saca las reparaciones.
}
