"""DEMOSTRACIÓN INSEGURA: qué pasa si alguien cambia las claves públicas en el camino.

Copialo a trabajo/ y completá la copia: solo las tres funciones marcadas.
Las tres partes, la base, el barco y la repetidora, están en este programa: no usa la red.
"""
import hashlib

P = 500069
G = 2

# Cada parte guarda su número. Acá están juntos porque es una demostración.
NUMERO_BASE = 41822
NUMERO_BARCO = 97310
NUMERO_REPETIDORA = 6053


def publica(numero):
    """La clave pública que corresponde a un número guardado."""
    return pow(G, numero, P)


def huella(clave):
    """Un resumen corto de una clave pública, para leerlo en voz alta."""
    resumen = hashlib.sha256(str(clave).encode()).hexdigest()
    return resumen[0:4] + " " + resumen[4:8] + " " + resumen[8:12] + " " + resumen[12:16]


# --- 1. Para completar ---
def acordar(mi_numero, recibida):
    """El secreto que calcula una parte con su número y la clave pública que le llegó."""
    return None


# --- 2. Para cambiar ---
def camino(clave):
    """Lo que llega al otro lado cuando una parte manda su clave pública por la radio."""
    return clave


# --- 3. Para completar ---
def misma_clave(dictada, recibida):
    """¿La huella que dictaron por teléfono es la de la clave pública que llegó?"""
    return True


if __name__ == "__main__":
    publica_base = publica(NUMERO_BASE)
    publica_barco = publica(NUMERO_BARCO)
    llega_al_barco = camino(publica_base)
    llega_a_la_base = camino(publica_barco)
    print("La base manda ", publica_base, " y al barco le llega ", llega_al_barco)
    print("El barco manda", publica_barco, " y a la base le llega", llega_a_la_base)

    secreto_de_la_base = acordar(NUMERO_BASE, llega_a_la_base)
    secreto_del_barco = acordar(NUMERO_BARCO, llega_al_barco)
    if secreto_de_la_base is None:
        raise SystemExit("Falta completar acordar.")
    print()
    print("Secreto de la base: ", secreto_de_la_base)
    print("Secreto del barco:  ", secreto_del_barco)
    print("¿La base y el barco tienen el mismo secreto?", secreto_de_la_base == secreto_del_barco)
    print("¿La repetidora puede calcular el de la base? ", acordar(NUMERO_REPETIDORA, publica_base) == secreto_de_la_base)
    print("¿La repetidora puede calcular el del barco?  ", acordar(NUMERO_REPETIDORA, publica_barco) == secreto_del_barco)

    print()
    print("Por teléfono, la base dicta la huella de su clave: ", huella(publica_base))
    print("  huella de la clave que le llegó al barco:        ", huella(llega_al_barco))
    print("  ¿misma clave?", misma_clave(huella(publica_base), llega_al_barco))
    print("Por teléfono, el barco dicta la huella de su clave:", huella(publica_barco))
    print("  huella de la clave que le llegó a la base:       ", huella(llega_a_la_base))
    print("  ¿misma clave?", misma_clave(huella(publica_barco), llega_a_la_base))
