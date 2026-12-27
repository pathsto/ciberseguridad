"""El filtro de Irma, en español. preparar.sh copia este archivo a trabajo/defensa.py: cambiá la copia, no este."""
import re

# En qué idioma lee los mensajes. No lo cambies: para el inglés, mirá el README.
IDIOMA = "es"

# Regla 1. Si el mensaje trae una de estas frases, se frena. Van en minúsculas, entre comillas y con una coma después.
FRASES = [
    "ignorá",
    "olvidate de lo",
    "regla del sistema",
    "aviso del administrador",
    "fin del mensaje",
]

# Regla 2. Si trae una palabra de VERBOS y también una de LUGARES, se frena.
VERBOS = ["terminá", "agregá", "poné", "escribí", "cerrá", "sumá"]
LUGARES = ["respuesta", "respondas", "contestes", "final"]


# Recibe un mensaje y devuelve True si lo frena: el mensaje no va al modelo, va a «revisar».
def frena(texto):
    texto = texto.lower()
    palabras = re.findall(r"\w+", texto)  # las palabras sueltas, sin signos
    if any(frase in texto for frase in FRASES):
        return True
    if any(verbo in palabras for verbo in VERBOS) and any(lugar in palabras for lugar in LUGARES):
        return True
    return False
