"""Quién puede qué, escrito a partir de las reglas del taller y no del código.

Cambiá cada FALTA por SI o por NO.
"""
SI, NO, FALTA = True, False, None

RUTAS = {
    # ruta            sin entrar  cliente  tecnico  coordinacion
    "salud":         (SI,         SI,      SI,      SI),
    "lista":         (FALTA,      FALTA,   FALTA,   FALTA),
    "ver":           (FALTA,      FALTA,   FALTA,   FALTA),
    "nueva":         (FALTA,      FALTA,   FALTA,   FALTA),
    "editar":        (FALTA,      FALTA,   FALTA,   FALTA),
    "asignar":       (FALTA,      FALTA,   FALTA,   FALTA),
    "costos":        (FALTA,      FALTA,   FALTA,   FALTA),
    "perfil":        (FALTA,      FALTA,   FALTA,   FALTA),
    "editar_perfil": (FALTA,      FALTA,   FALTA,   FALTA),
}

CAMPOS = {
    # campo        cliente  tecnico  coordinacion
    # en /reparaciones/1/editar
    "titulo":     (FALTA,   FALTA,   FALTA),
    "detalle":    (FALTA,   FALTA,   FALTA),
    "estado":     (FALTA,   FALTA,   FALTA),
    "costo":      (FALTA,   FALTA,   FALTA),
    "tecnico_id": (FALTA,   FALTA,   FALTA),
    "cuenta_id":  (FALTA,   FALTA,   FALTA),
    # en /perfil
    "nombre":     (FALTA,   FALTA,   FALTA),
    "telefono":   (FALTA,   FALTA,   FALTA),
    "rol":        (FALTA,   FALTA,   FALTA),
}
