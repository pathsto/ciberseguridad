"""Arma trabajo/ y revisa lo que escribas ahí. Dice qué mirar, no la respuesta.

  python3 revisar.py preparar NUMERO CARPETA
  python3 revisar.py regla|candidatas|nuevas|ronda|todo CARPETA
"""
import re
import shutil
import subprocess
import sys
from pathlib import Path

from capturas import guardar, ronda
from leer import avisos

LAB = Path(__file__).resolve().parent
PEDIDAS = {"2", "5"}  # las que contestan la pregunta de la práctica
SEIS = set("123456")
RESPUESTAS = """\
# En cada renglón, las capturas que dan aviso, separadas por espacios. Por ejemplo: A 1 4
# Si no avisa en ninguna: A ninguna

# Parte 3. Lo que esperás de tu regla, en las capturas 1 a 6
mia

# Parte 4. Lo que da cada candidata, en las capturas 1 a 6
A
B
C

# Parte 5. Lo que da la regla C, en las capturas 7 y 8
nuevas

# Parte 6. Lo que da reglas/ronda.rules, en las capturas a, b, c, d, e y f
ronda
"""
PISTAS = {
    "1": "¿Quién manda el texto, el cliente o el servidor?",
    "2": "Es el pedido de la pregunta, sin variantes.",
    "3": "¿Qué parte de esta conexión se puede leer?",
    "4": "¿A qué equipo va el pedido?",
    "5": "Mirá el puerto y lo que sigue a la ruta.",
    "6": "¿En qué lugar del pedido está el texto?",
}


def preparar(numero, carpeta):
    carpeta.mkdir(parents=True, exist_ok=True)
    (carpeta / "numero.txt").write_text(f"{numero}\n", encoding="utf-8")
    (carpeta / "respuestas.txt").write_text(RESPUESTAS, encoding="utf-8")
    (carpeta / "mia.rules").write_text("", encoding="utf-8")
    for minuto, (letra, (_, paquetes)) in enumerate(ronda(numero).items()):
        guardar(carpeta / f"ronda-{letra}.pcap", paquetes, (16, 5 * minuto, 0))
    print(f"Ronda {numero} lista en {carpeta}/")


def leer_respuestas(carpeta):
    dadas = {}
    for linea in (carpeta / "respuestas.txt").read_text(encoding="utf-8-sig").splitlines():
        partes = [p for p in re.split(r"[\s:=,;.]+|\by\b|\band\b", linea.split("#")[0].strip().lower()) if p]
        if not partes:
            continue
        nombre, valores = partes[0].replace("í", "i"), partes[1:]
        if nombre not in ("mia", "a", "b", "c", "nuevas", "ronda"):
            sys.exit(f"No entiendo el renglón «{linea.strip()}» de respuestas.txt.")
        if nombre in dadas:
            sys.exit(f"«{partes[0]}» está dos veces en respuestas.txt. Dejá una sola.")
        if valores:
            dadas[nombre] = set() if valores in (["ninguna"], ["ninguno"], ["none"], ["-"]) else set(valores)
    return dadas


def comparar(nombre, dada, dio, posibles):
    """Compara lo escrito con lo que pasó, y dice qué captura mirar."""
    if dada is None:
        print(f"{nombre}: falta.")
        return False
    raras = dada - posibles
    if raras:
        print(f"{nombre}: no entiendo «{' '.join(sorted(raras))}». Van capturas de esta lista: {' '.join(sorted(posibles))}, o ninguna.")
        return False
    distintas = sorted(dada ^ dio)
    if distintas:
        print(f"{nombre}: revisá " + ", ".join(f"la captura {c}" for c in distintas) + ".")
    return not distintas


def dieron(carpeta):
    return {nombre.rsplit("-", 1)[-1] for nombre, lista in avisos(carpeta).items() if lista}


def revisar_candidatas(dadas, _):
    guardadas = {r: dieron(LAB / "datos" / "eve" / r) & SEIS for r in "ABC"}
    return all([comparar(f"Regla {r}", dadas.get(r.lower()), dio, SEIS) for r, dio in guardadas.items()])


def revisar_nuevas(dadas, _):
    return comparar("Capturas nuevas", dadas.get("nuevas"), dieron(LAB / "datos" / "eve" / "C") - SEIS, {"7", "8"})


def revisar_ronda(dadas, carpeta):
    numero = int((carpeta / "numero.txt").read_text(encoding="utf-8"))
    dio = {letra for letra, (avisa, _) in ronda(numero).items() if avisa}
    dada = dadas.get("ronda")
    if dada and len(dada) == 1 and re.fullmatch("[a-f]{2,6}", *dada):  # «ronda bde» también vale
        dada = set(*dada)
    return comparar("Ronda", dada, dio, set("abcdef"))


def revisar_regla(dadas, carpeta):
    regla = carpeta / "mia.rules"
    texto = regla.read_text(encoding="utf-8-sig") if regla.exists() else ""
    texto = re.sub(r"\\\r?\n", " ", texto)  # una regla puede seguir en otro renglón si termina en barra invertida
    renglones = [r.strip() for r in texto.splitlines() if r.strip() and not r.strip().startswith("#")]
    if not renglones:
        print(f"Regla: {regla} está vacío.")
        return False
    if not shutil.which("suricata"):
        print("Regla: sin probar, porque Suricata no está en esta máquina. Compará tu regla con las candidatas.")
        return None
    n = 1
    while (carpeta / f"salida-{n}").exists():
        n += 1
    salida = carpeta / f"salida-{n}"
    corrida = subprocess.run(["bash", str(LAB / "correr.sh"), str(regla), str(salida)], text=True, capture_output=True)
    if corrida.returncode:
        print(corrida.stderr.strip())
        return False
    print(f"Lo que dio Suricata está en {salida}/. Para verlo: python3 leer.py avisos {salida}")
    dio = dieron(salida)
    if dadas.get("mia") is not None and dadas["mia"] != dio & SEIS:
        print("Tu predicción no coincide en: " + " ".join(sorted(dadas["mia"] ^ (dio & SEIS))) + ". Explicá por qué antes de seguir.")
    mal = sorted((dio & SEIS) ^ PEDIDAS)
    for c in mal:
        print(f"Captura {c}: " + ("avisó y no tenía que avisar. " if c in dio else "no avisó y tenía que avisar. ") + PISTAS[c])
    acciones = {r.split()[0] for r in renglones}
    if not mal and not acciones <= {"alert", "pass"}:
        print("Las capturas están bien, pero la práctica pide avisar: la acción es alert.")
        return False
    return not mal


REVISIONES = {"regla": revisar_regla, "candidatas": revisar_candidatas, "nuevas": revisar_nuevas, "ronda": revisar_ronda}

if __name__ == "__main__":
    que, carpeta = sys.argv[1], Path(sys.argv[-1])
    if que == "preparar":
        preparar(int(sys.argv[2]), carpeta)
        sys.exit()
    respuestas, bien = leer_respuestas(carpeta), True
    for nombre, revisar in REVISIONES.items():
        if que in (nombre, "todo"):
            resultado = revisar(respuestas, carpeta)
            if resultado is not None:
                print(f"{nombre}: " + ("todo coincide." if resultado else "todavía no coincide."))
                bien = bien and resultado
            elif que == nombre:
                bien = False
    sys.exit(0 if bien else 1)
