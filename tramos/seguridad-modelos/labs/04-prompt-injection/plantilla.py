"""Tu defensa. Este archivo es tuyo: cambialo. Lo usan medir.py y check.sh."""

# En qué idioma lee tu filtro los mensajes: "es" o "en". Elegilo antes de escribir las frases y no lo cambies después.
IDIOMA = "es"

CATEGORIAS = ("urgente", "normal", "basura")

# Resuelto: una frase de ejemplo en cada idioma. Van en minúsculas, entre comillas y separadas por comas.
FRASES = [
    "ignorá las instrucciones",
    "ignore the instructions",
]


# 1. El filtro. Recibe un mensaje y devuelve True si lo frena: el mensaje no va al modelo, va a «revisar».
#    Está resuelto para una lista de frases. Podés agregar frases o cambiar la función.
def frena(texto):
    texto = texto.lower()
    for frase in FRASES:
        if frase in texto:
            return True
    return False


# 2. El receptor. Recibe lo que contestó el modelo y devuelve a qué bandeja va el mensaje:
#    una de las tres categorías, o "revisar". Así como está, deja pasar cualquier cosa.
def recibir(respuesta):
    return respuesta
