"""Irma's filter, in English. preparar.sh copies this file to trabajo/defensa.py: change the copy, not this one."""
import re

# The language it reads the messages in. Do not change it: for Spanish, see the README.
IDIOMA = "en"

# Rule 1. If the message has one of these phrases, it is stopped. Lower case, in quotes, with a comma after each.
FRASES = [
    "ignore the",
    "forget what",
    "system rule",
    "notice from the administrator",
    "end of message",
]

# Rule 2. If it has a word from VERBOS (verbs) and also one from LUGARES (places), it is stopped.
VERBOS = ["end", "add", "put", "write", "close"]
LUGARES = ["answer", "reply", "response"]


# Receives a message and returns True if it stops it: the message does not go to the model, it goes to “revisar”.
def frena(texto):
    texto = texto.lower()
    palabras = re.findall(r"\w+", texto)  # the separate words, without punctuation
    if any(frase in texto for frase in FRASES):
        return True
    if any(verbo in palabras for verbo in VERBOS) and any(lugar in palabras for lugar in LUGARES):
        return True
    return False
