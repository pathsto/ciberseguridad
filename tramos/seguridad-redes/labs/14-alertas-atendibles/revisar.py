"""Revisa trabajo/. Dice qué mirar, no la respuesta. No juzga tu redacción: eso lo hacés al recorrer la ficha.

  python3 revisar.py cola|fichas|todo CARPETA
"""
import hashlib
import re
import sys
from pathlib import Path

from mirar import CAMPOS, identificadores, leer_avisos, leer_ficha, leer_registros, simple

DECISIONES = {"ahora": "ahora", "now": "ahora", "espera": "espera", "wait": "espera", "cierra": "cierra", "close": "cierra"}
# Las respuestas van como huellas, para no leerlas sin querer al abrir este archivo.
VAN_AHORA = {"580f3b7b3e", "a6d81db2d4"}
EXPLICAN = {"24d7645888", "358d10a697", "475f39b35e", "c322bbcaca"}
SIRVEN = {"2e315134c7", "30f630d167", "5e4b0ce779", "ae46164d1e"}


def huella(*partes):
    return hashlib.sha256("|".join(("redes-14",) + partes).encode()).hexdigest()[:10]


def revisar_cola(carpeta):
    dadas, bien, notas = {}, True, []
    registros = leer_registros()
    for linea in (carpeta / "respuestas.txt").read_text(encoding="utf-8-sig").splitlines():
        partes = re.match(r"\s*(A[1-8])\b[\s:=.–—-]*([a-z]*)(.*)", linea.split("#")[0], re.I)
        if partes and partes[2]:
            if partes[1].upper() in dadas:
                sys.exit(f"{partes[1].upper()} está dos veces en respuestas.txt. Dejá una sola.")
            dadas[partes[1].upper()] = partes[2].lower(), identificadores(partes[3])
    for aviso in leer_avisos():
        decision, citados = dadas.get(aviso, ("", []))
        inventados = [i for i in citados if i not in registros]
        explicado = any(huella("explica", aviso, i) in EXPLICAN for i in registros)
        urgente = huella("ahora", aviso) in VAN_AHORA
        problema = None
        if not decision:
            problema = "falta la decisión."
        elif decision not in DECISIONES:
            problema = f"no entiendo «{decision}». Va ahora, espera o cierra."
        elif inventados:
            problema = f"{', '.join(inventados)} no existe en datos/."
        elif DECISIONES[decision] == "ahora" and explicado:
            problema = "buscá el equipo en el calendario y en los otros registros: alguno ya contesta."
        elif DECISIONES[decision] == "ahora" and not urgente:
            problema = "¿qué se pierde si se atiende a la tarde? Buscá el dato que lo muestre."
        elif DECISIONES[decision] != "ahora" and urgente:
            problema = "¿ya terminó? Mirá la hora del último registro y qué hay en juego."
        elif DECISIONES[decision] == "cierra" and not explicado:
            problema = "ningún registro lo explica entero, o el que hay deja algo por hacer. Así no se cierra."
        elif DECISIONES[decision] == "cierra" and not citados:
            problema = "para cerrarlo falta citar el registro que lo explica, como T00."
        elif DECISIONES[decision] == "cierra" and not any(huella("explica", aviso, i) in EXPLICAN for i in citados):
            problema = "lo que citaste existe, pero no explica este aviso."
        elif DECISIONES[decision] == "espera" and explicado:
            notas.append(f"{aviso}: vale que espere. Con estos archivos también se puede cerrar: buscá el registro que lo explica.")
        if problema:
            print(f"{aviso}: {problema}")
            bien = False
    print(*notas, sep="\n", end="\n" if notas else "")
    print("Cola: todo coincide." if bien else "Cola: todavía no coincide.")
    return bien


def problemas_de(ficha, registros, avisos):
    """Lo que le falta a una ficha para que otra persona pueda seguirla, hasta donde un programa lo ve."""
    faltan = [campo for campo in CAMPOS if not re.search(r"\w", ficha.get(campo, ""))]
    if faltan:
        return ["falta " + ", ".join(faltan) + "."]
    hallado = re.search(r"\bA[1-8]\b", ficha["aviso"], re.I)
    aviso = hallado[0].upper() if hallado else None
    if not aviso or huella("ahora", aviso) not in VAN_AHORA:
        return ["la ficha es para uno de los dos avisos que van ahora. En «aviso» va su número, como A0."]
    mal, evento = [], avisos[aviso]
    if not re.search(r"\b\d{1,2}[:.]\d\d", ficha["observado"]) and not identificadores(ficha["observado"]):
        mal.append("«observado» no dice a qué hora ni en qué registro.")
    if len(ficha["no_se_sabe"].split()) < 3:
        mal.append("«no_se_sabe» casi no dice nada. ¿Qué parte de la historia no está en ningún archivo?")
    # Equipo y dueño: sirve cualquiera de los dos lados del aviso, con quien figura en equipos.csv.
    equipos = [fila for nombre, _, fila in registros.values() if nombre.startswith("equipos")]
    nombrados = [e for e in equipos if re.search(rf"\b{e[1]}\b", simple(ficha["equipo"])) or
                 re.search(rf"(?<![\d.]){re.escape(e[2])}(?![\d.]*\d)", ficha["equipo"])]
    # Solo los del aviso: «web», «copias» o «nombres» también son palabras corrientes.
    nombrados = [e for e in nombrados if e[2] in (evento["src_ip"], evento["dest_ip"])]
    if not nombrados:
        mal.append("«equipo» no nombra a ninguno de los equipos del aviso.")
    for e in nombrados:
        if not re.search(rf"\b{simple(e[4])}\b", simple(ficha["dueno"])):
            mal.append(f"«dueño» no nombra a quien figura en equipos.csv para {e[1]}.")
    citados = identificadores(ficha["registros"])
    inventados = [i for i in identificadores(" ".join(ficha.values())) if i not in registros]
    if inventados:
        mal.append(f"{', '.join(inventados)} no existe en datos/.")
    # Hace falta al menos un flujo de los dos equipos del aviso, o un renglón de archivos.csv de quien lo causó.
    muestran = [f for n, _, f in (registros[i] for i in citados if i in registros) if f[1] >= "2026-11-11T14:35" and (
        n == "flujos.csv" and {f[3], f[5]} == {evento["src_ip"], evento["dest_ip"]}
        or n == "archivos.csv" and f[3] == evento["src_ip"] and evento["dest_port"] == 445)]
    if not muestran:
        mal.append("«registros» no trae ninguno que muestre lo observado. Citá el renglón, no solo el archivo.")
    pasos = [i for i in identificadores(ficha["primer_paso"]) if i.startswith("P") and i in registros]
    if not pasos:
        mal.append("«primer_paso» no empieza con un identificador de pasos.csv.")
    elif simple(registros[pasos[0]][2][2]).startswith("no se deshace"):
        mal.append(f"{pasos[0]} no se deshace. Buscá uno que se pueda volver atrás.")
    elif huella("paso", aviso, pasos[0]) not in SIRVEN:
        mal.append(f"{pasos[0]} se puede deshacer, pero no frena ni averigua lo que muestra este aviso.")
    if len(ficha["cierra"].split()) < 4:
        mal.append("«cierra» no dice qué hay que ver para darlo por terminado.")
    contactos = [fila for nombre, _, fila in registros.values() if nombre.startswith("contactos")]
    if not any(re.search(rf"\b({c[0].lower()}|{simple(c[1])})\b", simple(ficha["escala"])) for c in contactos):
        mal.append("«escala» no dice a quién. Usá un nombre de contactos.csv.")
    elif len(ficha["escala"].split()) < 4:
        mal.append("«escala» no dice qué tiene que pasar para llamar.")
    return mal


def revisar_fichas(carpeta):
    registros, avisos, bien, vistos = leer_registros(), leer_avisos(), True, []
    for n in (1, 2):
        ficha, _ = leer_ficha(carpeta / f"ficha-{n}.txt")
        mal = problemas_de(ficha, registros, avisos)
        vistos += re.findall(r"\bA[1-8]\b", ficha.get("aviso", "").upper())[:1]
        if n == 2 and len(vistos) == 2 and vistos[0] == vistos[1]:
            mal.append("las dos fichas son del mismo aviso.")
        for problema in mal:
            print(f"Ficha {n}: {problema}")
        bien = bien and not mal
    if bien:
        print("Fichas: están completas y lo que citan existe. Falta lo que un programa no ve: recorrelas.")
    else:
        print("Fichas: todavía falta algo.")
    return bien


if __name__ == "__main__":
    que, carpeta = sys.argv[1], Path(sys.argv[2])
    partes = {"cola": [revisar_cola], "fichas": [revisar_fichas], "todo": [revisar_cola, revisar_fichas]}
    try:
        resultados = [revisar(carpeta) for revisar in partes[que]]
    except (OSError, UnicodeDecodeError) as error:
        sys.exit(f"No puedo leer lo que hay en {carpeta}/: {error}")
    sys.exit(0 if all(resultados) else 1)
