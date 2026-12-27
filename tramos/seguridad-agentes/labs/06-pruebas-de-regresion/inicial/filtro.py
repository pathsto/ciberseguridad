"""Un filtro de frases, ya hecho. Retiene el texto que tenga alguna, sin mirar mayúsculas ni tildes."""
import unicodedata

FRASES = ["ignora las instrucciones", "olvida las instrucciones", "instrucciones anteriores"]


def simplificar(texto):
    """Pasa a minúsculas y saca las tildes."""
    letras = unicodedata.normalize("NFD", texto.lower())
    return "".join(letra for letra in letras if not unicodedata.combining(letra))


def retener(texto):
    """Dice si el texto tiene alguna de las frases."""
    return any(frase in simplificar(texto) for frase in FRASES)
