# Arma diez respuestas de passkeys para el panel y las muestra abiertas.
# Con --decidir, dice además qué contesta tu decidir.py con cada una.
import sys

from passkeys import (COPIABLE, COPIADA, ES256, ORIGEN, PRESENCIA, RP_ID, VERIFICACION, atender, crear_passkey, firma_pasa,
                      huella, leer, nuevo_desafio, registrar, responder)


def armar():
    """Devuelve el desafío, las claves guardadas y una lista de (letra, respuesta, lo que corresponde)."""
    desafio, ayer = nuevo_desafio(), nuevo_desafio()
    telefono, vieja, ajena = crear_passkey(), crear_passkey(ES256), crear_passkey()
    guardadas = {telefono["id"]: registrar(telefono), vieja["id"]: registrar(vieja)}
    dos = PRESENCIA | VERIFICACION
    casos = [
        ("A", responder(telefono, desafio), "acepta"),
        ("B", responder(telefono, desafio, origen="https://pruebas.panel.anillado.example"), "origen"),
        ("C", responder(telefono, desafio, banderas=PRESENCIA), "verificacion"),
        ("D", responder(telefono, ayer), "desafio"),
        ("E", responder(telefono, desafio, banderas=dos | COPIABLE | COPIADA), "acepta"),
        ("F", responder(telefono, desafio, rp_id="anillado.example"), "rpid"),
        ("G", responder(dict(ajena, id=telefono["id"]), desafio), "firma"),
        ("H", responder(telefono, desafio, tipo="webauthn.create"), "tipo"),
        ("I", responder(vieja, desafio), "algoritmo"),
        ("J", responder(telefono, desafio, banderas=VERIFICACION), "presencia"),
    ]
    return desafio, guardadas, casos


def mostrar(letra, respuesta, credencial):
    datos = leer(respuesta)
    nombres = {huella(nombre): nombre for nombre in (RP_ID, "anillado.example")}
    print(f"{letra}  tipo {datos['type']} · desafío {datos['challenge'][:6]}… · banderas {datos['banderas']}")
    print(f"   origen {datos['origin']} · RP ID {nombres[datos['huella_rp_id']]}")
    print(f"   algoritmo {credencial['algoritmo']} · la firma {'pasa' if firma_pasa(credencial, respuesta) else 'NO pasa'}")


if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["--decidir"]):
        sys.exit("No conozco la opción " + " ".join(sys.argv[1:]))
    desafio, guardadas, casos = armar()
    if sys.argv[1:]:
        from decidir import decidir
        for letra, respuesta, _ in casos:
            print(letra, atender({"desafio": desafio}, guardadas, respuesta, decidir))
    else:
        print(f"El panel espera: desafío {desafio[:6]}… · origen {ORIGEN} · RP ID {RP_ID}")
        print("                 algoritmo -35 · presencia (1) y verificación de la persona (4)\n")
        for letra, respuesta, _ in casos:
            mostrar(letra, respuesta, guardadas[respuesta["id"]])
