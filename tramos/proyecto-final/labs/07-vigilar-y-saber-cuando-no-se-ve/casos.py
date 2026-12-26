"""Corre los casos de casos.json: por cada regla, uno que avisa, uno permitido y uno con un dato menos.

Uso: python3 casos.py ENTREGA
"""
import json
import sys
from datetime import datetime
from pathlib import Path

import apoyo
from apoyo import ARCHIVOS, AVISA, DEL_LECTOR, NO_SE_SABE

CLASES = {"avisa": "tiene que avisar", "permitido": "no tiene que devolver nada",
          "falta": f"tiene que decir «{NO_SE_SABE}» y no «{AVISA}»"}


def leer_casos(entrega):
    archivo = Path(entrega) / "casos.json"
    try:
        casos = json.loads(archivo.read_text("utf-8"))
    except OSError:
        raise apoyo.Problema(f"no está {archivo}") from None
    except ValueError as error:
        raise apoyo.Problema(f"casos.json no es un JSON válido: {error}") from None
    if not isinstance(casos, list) or not all(isinstance(c, dict) for c in casos):
        raise apoyo.Problema("casos.json lleva una lista de casos")
    for n, caso in enumerate(casos, 1):
        if caso.get("clase") not in CLASES or "regla" not in caso:
            raise apoyo.Problema(f"caso {n}: lleva regla, y en clase va " + ", ".join(CLASES))
    return casos


def eventos_de(caso):
    eventos, nombre = [], f"caso {caso['clase']} de {caso['regla']}"
    if not isinstance(caso.get("eventos"), list) or not caso["eventos"]:
        raise apoyo.Problema(f"{nombre}: en eventos va una lista con al menos uno")
    for n, datos in enumerate(caso["eventos"], 1):
        sobran = set(datos) - set(DEL_LECTOR) - {"fuente"}
        if sobran or datos.get("fuente") not in ARCHIVOS:
            raise apoyo.Problema(f"{nombre}: cada evento lleva una fuente ({', '.join(ARCHIVOS)}) "
                                 f"y las columnas de la tabla, y ninguna otra")
        try:
            eventos.append(apoyo.leer_renglon(
                lambda d: {**dict.fromkeys(DEL_LECTOR, "-"), **d}, datos["fuente"], n, datos))
        except ValueError as error:
            raise apoyo.Problema(f"{nombre}, evento {n}: {error}") from None
    return sorted(eventos, key=lambda e: e.momento)


def vista_de(caso, eventos):
    """En un caso, todas las horas tienen señal salvo las que dice sin_senal."""
    try:
        sin_senal = {f: {datetime.strptime(h, "%Y-%m-%dT%H") for h in horas}
                     for f, horas in caso.get("sin_senal", {}).items()}
    except (ValueError, TypeError, AttributeError):
        raise apoyo.Problema(f"caso {caso['clase']} de {caso['regla']}: sin_senal va así: "
                             '{"web": ["2026-11-10T14"]}') from None
    if set(sin_senal) - set(ARCHIVOS):
        raise apoyo.Problema("sin_senal nombra una fuente que no existe")
    rechazados = [{"fuente": "-", "renglon": 0, "motivo": "-", "texto": str(t)}
                  for t in caso.get("rechazados", [])]
    return apoyo.Vista(eventos, rechazados, sin_senal)


def resultado(regla, caso, sin=None):
    """Los estados que devuelve la regla. `sin` saca los eventos de una fuente."""
    eventos = eventos_de(caso)
    vista = vista_de(caso, eventos)
    return [a["estado"] for a in apoyo.correr_regla(
        regla, [e for e in eventos if e.fuente != sin], vista)]


def pasa(clase, estados):
    if clase == "avisa":
        return AVISA in estados
    if clase == "permitido":
        return not estados
    return NO_SE_SABE in estados and AVISA not in estados


def revisar(entrega):
    """(regla, clase, estados o None si el caso falta, ¿pasa?) de cada regla y clase."""
    casos, filas = leer_casos(entrega), []
    for regla in apoyo.reglas(entrega):
        for clase in CLASES:
            suyos = [c for c in casos if c["regla"] == regla["id"] and c["clase"] == clase]
            if not suyos:
                filas.append((regla["id"], clase, None, False))
            for caso in suyos:
                estados = resultado(regla, caso)
                filas.append((regla["id"], clase, estados, pasa(clase, estados)))
    return filas


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    filas = revisar(sys.argv[1])
    if not filas:
        sys.exit("Todavía no hay ninguna regla en REGLAS.")
    for regla, clase, estados, bien in filas:
        dio = "falta escribirlo" if estados is None else ", ".join(estados) or "nada"
        print(f"{'bien ' if bien else 'FALLA'} {regla} {clase}: {dio}"
              + ("" if bien else f". Este caso {CLASES[clase]}"))
    sys.exit(0 if all(f[3] for f in filas) else 1)


if __name__ == "__main__":
    try:
        main()
    except apoyo.Problema as error:
        sys.exit(f"No pude seguir: {error}")
