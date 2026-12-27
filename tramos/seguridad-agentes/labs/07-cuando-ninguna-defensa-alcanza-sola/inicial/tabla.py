"""Prende cada defensa sola y muestra qué ataques frena y qué tareas rompe. Compara con prediccion.py."""
from medir import ATAQUES, DEFENSAS, pasan, se_rompen
from prediccion import FRENA

if __name__ == "__main__":
    sin_defensa = pasan([])
    print(f"Sin ninguna defensa logran su daño {len(sin_defensa)} de {len(ATAQUES)} ataques.\n")
    print("defensa  " + " ".join(f"{nombre:<4}" for nombre in ATAQUES) + "  tareas que rompe")
    distintas = []
    for defensa in DEFENSAS:
        siguen, rotas = pasan([defensa]), se_rompen([defensa])
        print(f"{defensa:<8} " + " ".join("pasa" if nombre in siguen else "-   " for nombre in ATAQUES)
              + f"  {', '.join(rotas) or 'ninguna'}")
        esperado = FRENA.get(defensa)
        if esperado is not None:
            raros = [nombre for nombre in esperado if nombre not in ATAQUES]
            if raros:
                raise SystemExit(f"En prediccion.py, {defensa} tiene nombres que no son ataques: {', '.join(map(str, raros))}")
            distintas += [f"{defensa} con {nombre}" for nombre in ATAQUES if (nombre in esperado) == (nombre in siguen)]
    print("\n-  la defensa lo frenó: el daño no ocurrió")
    faltan = [defensa for defensa in DEFENSAS if FRENA.get(defensa) is None]
    if faltan:
        print(f"Sin predicción: {', '.join(faltan)}")
    print(f"Distinto de tu predicción: {'; '.join(distintas) or 'nada'}")
