# Lo que hace el servidor cuando le llega la respuesta de una passkey.
from passkeys import PRESENCIA, VERIFICACION, firma_pasa, huella, leer


def decidir(respuesta, credencial, esperado):
    """Devuelve "acepta" o el nombre de lo primero que no está bien."""
    datos = leer(respuesta)

    # 1. El tipo: tiene que ser una respuesta de ingreso, no de registro.
    if datos["type"] != "webauthn.get":
        return "tipo"

    # 2. El desafío. Completá la condición y sacá el numeral de los dos renglones.
    # if datos["challenge"] != ... :
    #     return "desafio"

    # 3. El origen: tiene que ser uno de la lista esperado["origenes"].     "origen"
    # 4. El RP ID: llega su huella. huella("texto") calcula la que esperás.  "rpid"
    # 5. La presencia, en las banderas.                                      "presencia"
    # 6. La verificación de la persona, en las banderas.                     "verificacion"
    # 7. El algoritmo guardado: esperado["algoritmos"] dice cuáles valen.    "algoritmo"
    # 8. La firma: firma_pasa(credencial, respuesta) dice True o False.      "firma"

    return "acepta"
