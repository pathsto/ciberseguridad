"""Prueba tu corrector con la referencia y la equivocada de cada caso. Uso: python3 referencias.py"""
from agente import correr
from casos import CASOS
from corrector import corregir


def principal():
    para_revisar = 0
    for numero, caso in CASOS.items():
        faltan = [campo for campo in ("pedido", "final", "puede_tocar", "referencia", "equivocada") if caso[campo] is None]
        if faltan:
            print(f"caso {numero}  falta completar: {', '.join(faltan)}")
            para_revisar += 1
            continue
        for cual, tiene_que in (("referencia", "pasa"), ("equivocada", "falla")):
            problemas = corregir(caso, correr(caso, caso[cual]))
            salio = "falla" if problemas else "pasa"
            marca = "" if salio == tiene_que else f"   <- tenía que dar {tiene_que}"
            para_revisar += salio != tiene_que
            print(f"caso {numero}  {cual}  {salio}{marca}")
            for problema in problemas or []:
                print("          ", problema)
    print(f"\nPara revisar: {para_revisar}")


principal()
