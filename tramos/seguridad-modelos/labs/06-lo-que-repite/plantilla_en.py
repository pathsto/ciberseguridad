"""Your clean-up of the notes. It runs before training: what does not come out of here, the model does not see."""
import re

# The language the notes are in. Do not change it: for Spanish, see the README.
IDIOMA = "en"


# Receives the list of notes (notas) and returns another list, the one used for training.
def limpiar(notas):
    limpias = []
    for nota in notas:
        # What you do with each note goes here. As it stands, all of them go through unchanged.
        limpias.append(nota)
    return limpias
