"""Arma trabajo/ y revisa lo que escribas ahí. Dice qué renglón mirar, no la respuesta.

  python3 revisar.py preparar NUMERO CARPETA
  python3 revisar.py mano|ronda|todo CARPETA
"""
import re
import sys
from datetime import timedelta
from pathlib import Path

from datos import PRIMERO, Azar, escribir, flujo
from linea import comparar, leer, linea_de_base, por_dia

LAB = Path(__file__).resolve().parent
A_MANO = ("oficina", "grabadora")
RESPUESTAS = """\
# Parte 2. En bytes y en destinos van tres números: mediana, mínimo y máximo. Por ejemplo: taller bytes 5200 4100 9800
# En horas van las horas UTC habituales. Por ejemplo: taller horas 07 13-18
oficina bytes
oficina destinos
oficina horas
grabadora bytes
grabadora destinos
grabadora horas

# Parte 5. Para cada equipo, todo lo que corresponda: bytes, destinos, horas, dentro o sin-historia.
# Por ejemplo: A bytes horas
A
B
C
D
"""
PALABRAS = {
    "bytes": "bytes", "destinos": "destinos", "destino": "destinos", "destinations": "destinos", "destination": "destinos",
    "horas": "horas", "hora": "horas", "hours": "horas", "hour": "horas",
    "dentro": "dentro", "within": "dentro", "inside": "dentro",
    "sin-historia": "sin-historia", "no-history": "sin-historia",
}
MEDIDAS = ("bytes", "destinos", "horas")


# --- Los cuatro equipos de la ronda


def repartir(azar, total, partes):
    """Parte un total par en números pares que suman lo mismo."""
    pesos = [azar.entre(60, 140) for _ in range(partes)]
    cortes = [total * p // sum(pesos) // 2 * 2 for p in pesos]
    cortes[-1] += total - sum(cortes)
    return cortes


def un_dia(azar, letra, dia, total, destinos, horas):
    lugares = sorted(horas) + [azar.elegir(sorted(horas)) for _ in range(max(0, len(destinos) - len(horas)))]
    tamanos = repartir(azar, total, len(lugares))
    return [flujo(azar, dia, hora, letra, destinos[i % len(destinos)], 443, tamanos[i]) for i, hora in enumerate(lugares)]


def armar(numero):
    """Historia y día 15 de A, B, C y D. Sale siempre igual para el mismo número."""
    azar = Azar(numero)
    fueras = [["bytes"], ["destinos"], ["horas"], ["bytes", "destinos"], ["bytes", "horas"], ["destinos", "horas"]]
    casos = [azar.elegir(fueras), azar.elegir(fueras), [], azar.elegir(fueras + [[], None, None, None])]
    historia, nuevo = [], []
    for letra, fuera in zip("ABCD", azar.mezclar(casos)):
        direcciones = azar.mezclar([f"10.9.2.{n}" for n in range(60, 90)])
        medio = azar.entre(20_000, 90_000) * 10 ** azar.entre(0, 3)
        cuantos = azar.entre(2, 5)
        desde = azar.entre(8, 13)
        horas = set(range(desde, desde + azar.entre(4, 7)))
        if azar.entre(0, 1):
            horas.add(azar.entre(1, 5))
        rara = azar.entre(22, 23) if azar.entre(0, 1) else None
        dias = [PRIMERO + timedelta(days=n) for n in range(14)]
        totales = [medio * azar.entre(85, 115) // 200 * 2 + 2 * azar.entre(0, 400) for _ in dias]
        cantidades = [cuantos + azar.entre(0, 1) for _ in dias]
        if fuera is not None:  # None es el equipo sin historia
            for n, dia in enumerate(dias):
                suyas = horas | ({rara} if rara and n in (2, 6, 11) else set())
                historia += un_dia(azar, letra, dia, totales[n], direcciones[:cantidades[n]], suyas)
        fuera = fuera or []
        orden = sorted(totales)
        total = (orden[4] + orden[9]) // 4 * 2
        if "bytes" in fuera:
            total = (orden[-1] * azar.entre(14, 40) if azar.entre(0, 2) else orden[0] * azar.entre(3, 7)) // 20 * 2
        cantidad = max(cantidades) + azar.entre(2, 8) if "destinos" in fuera else azar.elegir(cantidades)
        if "horas" in fuera:
            horas = horas | {azar.entre(18, 20) if desde + 6 < 18 else azar.entre(6, 7)}
        nuevo += un_dia(azar, letra, PRIMERO + timedelta(days=14), total, direcciones[:cantidad], horas)
    return [sorted(filas, key=lambda f: f["inicio"]) for filas in (historia, nuevo)]


def respuesta(historia, nuevo, letra):
    """Lo que corresponde escribir, calculado con los mismos archivos que ve quien estudia."""
    antes, hoy = por_dia(historia, letra), por_dia(nuevo, letra)
    if not antes:
        return {"sin-historia"}
    return set(comparar(linea_de_base(antes), next(iter(hoy.values())))) or {"dentro"}


def preparar(numero, carpeta):
    carpeta.mkdir(parents=True, exist_ok=True)
    (carpeta / "numero.txt").write_text(f"{numero}\n", encoding="utf-8")
    (carpeta / "respuestas.txt").write_text(RESPUESTAS, encoding="utf-8")
    historia, nuevo = armar(numero)
    escribir(historia, carpeta / "historia.csv")
    escribir(nuevo, carpeta / "dia-15.csv")
    print(f"Ronda {numero} lista en {carpeta}/")


# --- Leer lo que escribió la persona


def leer_respuestas(carpeta):
    """(«oficina», «bytes») o («a»,) -> el resto del renglón."""
    dadas = {}
    for linea in (carpeta / "respuestas.txt").read_text(encoding="utf-8-sig").splitlines():
        linea = re.sub(r"\b(\d{1,2}):00\b", r"\1", linea.split("#")[0].strip().lower())
        linea = re.sub(r"(?<=\d)\s*[-–]\s*(?=\d)", "-", linea)
        partes = re.split(r"[\s:=;|/]+", linea)
        partes = [p for p in partes if p and p not in ("-", "–")]
        if not partes:
            continue
        clave = (partes[0],) if len(partes[0]) == 1 else (partes[0], PALABRAS.get(partes[1], partes[1]) if len(partes) > 1 else "")
        if clave in dadas:
            sys.exit(f"«{' '.join(clave)}» está dos veces en respuestas.txt. Dejá un solo renglón.")
        dadas[clave] = partes[len(clave):]
    return dadas


def leer_numero(texto):
    """2430906, 2.430.906, 2,430,906, 2_430_906, 4.0 o 4,5. Devuelve None si no es un número."""
    texto = texto.strip(",.").replace("_", "")
    if re.fullmatch(r"\d{1,3}(\.\d{3})+(,\d+)?", texto):
        texto = texto.replace(".", "").replace(",", ".")
    elif re.fullmatch(r"\d{1,3}(,\d{3})+(\.\d+)?", texto):
        texto = texto.replace(",", "")
    texto = texto.replace(",", ".")
    return float(texto) if re.fullmatch(r"\d+(\.\d+)?", texto) else None


def leer_horas(partes):
    """«06 12-21», «6, 12 a 21» o «12:00» sueltas. Devuelve None si no se entiende."""
    texto = re.sub(r"\s*(?:–|-|\ba\b|\bto\b)\s*", "-", " ".join(partes))
    horas = set()
    for parte in re.split(r"[\s,]+|\by\b|\band\b", texto):
        if not parte:
            continue
        m = re.fullmatch(r"(\d{1,2})h?(?:-(\d{1,2})h?)?", parte)
        if not m or int(m[1]) > 23 or int(m[2] or 0) > 23:
            return None
        a, b = int(m[1]), int(m[2] or m[1])
        horas |= set(range(a, b + 1)) if a <= b else set(range(a, 24)) | set(range(b + 1))
    return horas


# --- Revisar


def revisar_mano(carpeta):
    dadas, bien = leer_respuestas(carpeta), True
    historia = leer(LAB / "datos" / "historia.csv")
    for equipo in A_MANO:
        base = linea_de_base(por_dia(historia, equipo))
        for medida in MEDIDAS:
            partes, nombre = dadas.get((equipo, medida)), f"{equipo} {medida}"
            if not partes:
                print(f"{nombre}: falta.")
            elif medida == "horas":
                horas = leer_horas(partes)
                if horas is None:
                    print(f"{nombre}: no entiendo «{' '.join(partes)}». Van horas de 0 a 23, como: 07 13-18")
                elif horas != base["horas"]:
                    print(f"{nombre}: revisá qué horas aparecen en 7 días o más.")
                else:
                    continue
            else:
                numeros = [leer_numero(p) for p in "-".join(partes).split("-") if p]
                if len(numeros) != 3 or None in numeros:
                    print(f"{nombre}: van tres números, sin espacios adentro: mediana, mínimo y máximo.")
                else:
                    mal = [q for q, dado, va in zip(("mediana", "mínimo", "máximo"), numeros, base[medida]) if dado != va]
                    if not mal:
                        continue
                    print(f"{nombre}: revisá {', '.join(mal)}.")
            bien = False
    print("A mano: todo coincide." if bien else "A mano: todavía no coincide.")
    return bien


def revisar_ronda(carpeta):
    dadas, bien = leer_respuestas(carpeta), True
    # Se vuelve a armar: así un archivo cambiado sin querer no cambia la respuesta.
    historia, nuevo = armar(int((carpeta / "numero.txt").read_text(encoding="utf-8")))
    for letra in "ABCD":
        partes = " ".join(dadas.get((letra.lower(),), [])).replace("sin historia", "sin-historia").replace("no history", "no-history")
        partes = [p for p in re.split(r"[\s,+]+", partes) if p and p not in ("y", "and", "fuera", "outside")]
        dada = {PALABRAS.get(p) for p in partes}
        if not dada:
            print(f"{letra}: falta.")
        elif None in dada:
            print(f"{letra}: no entiendo «{' '.join(partes)}». Van bytes, destinos, horas, dentro o sin-historia.")
        elif len(dada) > 1 and dada & {"dentro", "sin-historia"}:
            print(f"{letra}: «dentro» y «sin-historia» van solas.")
        elif dada != respuesta(historia, nuevo, letra):
            print(f"{letra}: revisá las tres medidas y si hay días para comparar.")
        else:
            continue
        bien = False
    print("Ronda: todo coincide." if bien else "Ronda: todavía no coincide.")
    return bien


if __name__ == "__main__":
    que, carpeta = sys.argv[1], Path(sys.argv[-1])
    if que == "preparar":
        preparar(int(sys.argv[2]), carpeta)
    else:
        partes = {"mano": [revisar_mano], "ronda": [revisar_ronda], "todo": [revisar_mano, revisar_ronda]}
        try:
            resultados = [revisar(carpeta) for revisar in partes[que]]
        except (OSError, UnicodeDecodeError) as error:
            sys.exit(f"No puedo leer lo que hay en {carpeta}/: {error}")
        sys.exit(0 if all(resultados) else 1)
