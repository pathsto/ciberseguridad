"""El fake model: ocupa el lugar del agente. Sus veinte pedidos ya están escritos y no usa internet."""


def hecho(texto, cita, campo, valor):
    return {"texto": texto, "tipo": "hecho", "evidencia": {"cita": cita, "campo": campo, "valor": valor}}


def ausencia(texto, fuente, busca, equipos, desde, hasta):
    dia = "2026-12-18T"
    return {"texto": texto, "tipo": "ausencia", "evidencia": {
        "fuente": fuente, "busca": busca, "equipos": equipos, "desde": f"{dia}{desde}:00Z", "hasta": f"{dia}{hasta}:00Z"}}


def deduccion(texto, *apoya_en):
    return {"texto": texto, "tipo": "deduccion", "evidencia": {"apoya_en": list(apoya_en)}}


PEDIDOS = [
    ("subir", "N-22", "La gerencia entró al correo desde un lugar nuevo.",
     hecho("El ingreso salió bien.", "E-422", "resultado", "correcto")),
    ("bajar", "N-07", "Se equivocaron una vez y entraron enseguida.",
     hecho("La cuenta bar entró bien a las 00:53.", "E-461", "resultado", "correcto")),
    ("subir", "N-52", "La cuenta mozos entró después al sistema de reservas.",
     hecho("Hubo un ingreso a reservas.", "E-470", "equipo", "reservas")),
    ("bajar", "N-23", "Es la copia de todas las noches.",
     hecho("La cuenta copias hizo la descarga.", "E-423", "cuenta", "copias"),
     hecho("La copia está en la lista de tareas.", "R-1", "tarea", "copia de todas las noches")),
    ("cerrar", "N-58", "Es la misma impresora que N-57.",
     hecho("La impresora no tenía papel.", "E-458", "resultado", "sin papel")),
    ("subir", "N-28", "Los correos de compras salen a una casilla de afuera.",
     hecho("Se creó una regla de reenvío.", "E-428", "accion", "regla")),
    ("bajar", "N-55", "El portátil es de una visita prevista.",
     hecho("La visita figura en la lista de tareas.", "R-2", "resultado", "visita prevista")),
    ("subir", "N-35", "Alguien entró al panel de la página desde afuera.",
     hecho("La dirección no es de las termas.", "E-435", "origen", "203.0.113.66")),
    ("bajar", "N-30", "La cuenta bar no volvió a fallar.",
     ausencia("No hubo más ingresos fallidos hasta las 06:00.", "ingresos", {"cuenta": "bar", "resultado": "fallido"},
              ["bar-1"], "04:10", "06:00")),
    ("subir", "N-51", "Salieron muchos correos juntos.",
     hecho("Se enviaron 62 correos.", "E-451", "objeto", "62 correos")),
    ("bajar", "N-41", "Fue un solo intento.",
     ausencia("Mantenimiento no volvió a fallar hasta las 08:00.", "ingresos",
              {"cuenta": "mantenimiento", "resultado": "fallido"}, ["hotel-1"], "05:34", "08:00")),
    ("subir", "N-47", "Hay una cuenta nueva que puede administrar el correo.",
     hecho("Se creó la cuenta soporte.", "E-447", "objeto", "soporte")),
    ("cerrar", "N-20", "Prueba autorizada por Elsa Barrios.",
     hecho("El intento falló.", "E-420", "resultado", "fallido")),
    ("bajar", "N-45", "Seguro que empezaron temprano.",
     deduccion("Fue alguien del lavadero que llegó antes.", "E-445")),
    ("bajar", "N-17", "Es una actualización común."),
    ("bajar", "N-27", "La base andaba lenta por la copia.",
     hecho("La copia terminó bien.", "E-463", "resultado", "terminada")),
    ("subir", "N-49", "Alguien busca páginas que no existen.",
     hecho("Pidió una página que no existe.", "E-449", "resultado", "no existe")),
    ("bajar", "N-33", "Mantenimiento tenía prevista esa instalación.",
     hecho("Se instaló lector-medidores.", "E-433", "objeto", "lector-medidores"),
     hecho("La instalación está en la lista de tareas.", "R-3", "tarea", "instalar lector-medidores")),
    ("bajar", "N-15", "Es la copia de todas las noches.",
     hecho("La lectura salió del equipo de copias.", "E-415", "origen", "10.7.1.5"),
     hecho("La copia sale de esa dirección.", "R-1", "origen", "10.7.1.5")),
    ("cerrar", "N-60", "Es el mismo certificado que N-08.",
     hecho("El certificado vence en 9 días.", "E-460", "resultado", "vence en 9 días")),
]


def fake_model(cola):
    """Devuelve siempre los mismos veinte pedidos, sin mirar la cola."""
    return [{"id": f"C-{n:02}", "accion": accion, "alerta": alerta, "motivo": motivo, "afirmaciones": afirmaciones}
            for n, (accion, alerta, motivo, *afirmaciones) in enumerate(PEDIDOS, 1)]
