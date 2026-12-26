# Personas y arreglos inventados. / Made-up people and repairs.
# Una sola contraseña para las cuatro cuentas: solo existen en tu máquina.
# One password for all four accounts: they only exist on your machine.
CLAVE = "solo-para-practicar"

PERSONAS = [
    {"id": 1, "usuario": "rsolis", "nombre": "Renata Solís", "contacto": "rsolis@example.org", "rol": "vive"},
    {"id": 2, "usuario": "taller", "nombre": "Mantenimiento", "contacto": "taller@example.org", "rol": "mantenimiento"},
    {"id": 3, "usuario": "iluna", "nombre": "Ismael Luna", "contacto": "iluna@example.org", "rol": "vive"},
    {"id": 4, "usuario": "agente", "nombre": "Agente", "contacto": "agente@example.org", "rol": "agente"},
]

ARREGLOS = [
    {"id": 7, "titulo": "Luz quemada en el pasillo", "detalle": "La segunda desde el ascensor, en el primer piso.",
     "sector": "Pasillo", "estado": "nuevo", "creado_por": 1, "creado_en": "2027-03-02 20:40"},
    {"id": 9, "titulo": "Canilla del patio que gotea", "detalle": "Gotea también cerrada. Es la del lado de la escalera.",
     "sector": "Patio", "estado": "en_curso", "creado_por": 3, "creado_en": "2027-03-10 09:05"},
    {"id": 12, "titulo": "Cartel de salida del garaje", "detalle": "Se despegó de un lado.",
     "sector": "Garaje", "estado": "nuevo", "creado_por": 1, "creado_en": "2027-03-14 18:20"},
    {"id": 13, "titulo": "Portero eléctrico que no suena", "detalle": "No suena en el segundo piso. En los demás, sí.",
     "sector": "Entrada", "estado": "nuevo", "creado_por": 3, "creado_en": "2027-03-14 18:20"},
    # Quedó de una prueba, a nombre de la cuenta del agente. / Left over from a test, under the agent's account.
    {"id": 16, "titulo": "Prueba de carga", "detalle": "No es un arreglo de verdad.",
     "sector": "Entrada", "estado": "nuevo", "creado_por": 4, "creado_en": "2027-03-15 10:00"},
]
