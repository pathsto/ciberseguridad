"""Para quien mantiene la clase: pruebas del verificador y de las salidas publicadas. Lo llama probar.sh.

Corre en una copia temporal del laboratorio. Trae las respuestas.
"""
import os
import re
import subprocess
import sys
from pathlib import Path

import avisar
from leer import alertas, conexiones
from ronda import ronda, texto

T = Path("trabajo")
A = T / "arreglo"


def check(que, carpeta=T):
    r = subprocess.run(["bash", "check.sh", que], capture_output=True, text=True, env={**os.environ, "TRABAJO": str(carpeta)})
    return r.returncode, r.stdout + r.stderr


def acepta(que, caso, carpeta=T):
    codigo, salida = check(que, carpeta)
    assert codigo == 0, f"no aceptó {caso}:\n{salida}"
    return salida


def rechaza(que, caso, frase, carpeta=T):
    codigo, salida = check(que, carpeta)
    assert codigo == 1 and "Traceback" not in salida, f"aceptó {caso}, o se cortó:\n{salida}"
    assert frase in salida, f"{caso}: falta «{frase}» en\n{salida}"


def escribir(respuestas, carpeta=T):
    (carpeta / "respuestas.txt").write_text("".join(f"{k} {v}\n" for k, v in respuestas.items()), encoding="utf-8")


# --- Los pasos
PASOS = dict(E1="bien", E2="bien", E3="bien", E4="aviso", E5="sensor", E6="filtro", E7="bien", E8="bien", E9="bien")
rechaza("pasos", "sin responder", "E1: falta.")
escribir(PASOS)
acepta("pasos", "la solución")
escribir({"e1:": "OK", "e2": "Bien.", "E3": "fine", "E4": "alerta", "E5": "SENSOR", "E6": "filter", "E7": "bien", "E8": "ok", "E9": "bien  # sin más"})
acepta("pasos", "otras palabras")
for id_, paso in PASOS.items():
    for otro in ("filtro", "sensor", "regla", "registro", "aviso", "bien"):
        if otro != paso:
            escribir({**PASOS, id_: otro})
            rechaza("pasos", f"{id_} {otro}", f"{id_}: revisalo.")
escribir({**PASOS, "E4": "script"})
rechaza("pasos", "una palabra que no va", "no entiendo «script»")
escribir(PASOS)

# --- El arreglo
ORIGINAL = {n: Path("hojalata", n).read_text(encoding="utf-8") for n in ("filtro.nft", "sensor.txt", "avisar.txt")}
F, S, V = ORIGINAL["filtro.nft"], ORIGINAL["sensor.txt"], ORIGINAL["avisar.txt"]
extra = next(r for r in F.splitlines(True) if "instalar el asistente" in r)
c4 = next(r for r in F.splitlines(True) if "C4" in r)
F_OK, S_OK = F.replace(extra, ""), S + "tcpdump -i agente0 -U -w captura/agente.pcap\n"
V_OK = V.replace("1001621", "1001612") + "zona agente 10.16.3.31\n"


def poner(filtro=F_OK, sensor=S_OK, aviso=V_OK):
    for nombre, contenido in (("filtro.nft", filtro), ("sensor.txt", sensor), ("avisar.txt", aviso)):
        (A / nombre).write_text(contenido, encoding="utf-8")


def cambiar(regla):
    return F.replace(extra, regla + "\n")


poner(F, S, V)
rechaza("arreglo", "los archivos sin tocar", "El filtro deja pasar algo")
poner()
solucion = acepta("arreglo", "la solución")
una = "\ttcpdump -i serv0 -U -w captura/servidores.pcap\n"
buenos = {
    "un solo sensor en serv0": dict(sensor=una),
    "serv0 además de los otros": dict(sensor=S_OK + una),
    "sudo, -n y otra manera de escribir -i": dict(sensor=una + "sudo tcpdump -nn --interface=taller0 -Z ana -w ./captura/t.pcap # taller\n"),
    "la regla de más, comentada": dict(filtro=F.replace(extra, "# " + extra)),
    "la regla de más, achicada": dict(filtro=cambiar('iifname "agente0" ip saddr 10.16.3.31 ip daddr 10.16.4.10 tcp dport { 80 } accept')),
    "sin C4, con la otra achicada": dict(filtro=F_OK.replace(c4, 'iifname "agente0" oifname "serv0" ip saddr 10.16.3.31/32 ip daddr 10.16.4.10 tcp dport http counter packets 3 bytes 180 accept comment "motivo: C4 # catálogo; revisar: 2027-03-01"\n')),
    "un rechazo antes de aceptar": dict(filtro=F.replace(extra, "").replace(c4, 'iifname "agente0" ip daddr != 10.16.4.10 counter reject with icmp type admin-prohibited\niifname "agente0" tcp dport != 80 drop\n' + c4)),
    "policy en otro renglón y ct en conjunto": dict(filtro=F_OK.replace("priority filter; policy drop;", "priority 0;\npolicy drop;").replace("established,related", "{ established, related }")),
    "con ip protocol y log": dict(filtro=F_OK.replace(c4, 'iifname "agente0" meta l4proto tcp ip saddr 10.16.3.31 ip daddr 10.16.4.10 tcp dport 80 ct state new log prefix "agente " accept\n')),
    "meta iifname": dict(filtro=F_OK.replace(c4, c4.replace('iifname "agente0"', 'meta iifname "agente0"'))),
    "tcpdump con -v y -s0": dict(sensor=S + "tcpdump -v -s0 -i agente0 -U -w captura/agente.pcap\n"),
    "queda el número viejo": dict(aviso=V + "alerta 1001612\nzona agente 10.16.3.31\n"),
    "otro nombre de zona": dict(aviso=V_OK.replace("zona agente", "zona asistente")),
}
for caso, archivos in buenos.items():
    poner(**archivos)
    acepta("arreglo", caso)
malos = {
    "sin la regla del asistente": (dict(filtro=F_OK.replace(c4, "")), "El filtro corta algo que hace falta"),
    "solo el puerto 8080 afuera": (dict(filtro=cambiar('iifname "agente0" ip daddr 10.16.4.0/24 tcp dport 80 accept')), "deja pasar algo"),
    "todo el agente al catálogo": (dict(filtro=cambiar('iifname "agente0" ip daddr 10.16.4.10 tcp dport 80 accept')), "deja pasar algo"),
    "un drop después de la regla de más": (dict(filtro=F.replace(extra, extra + 'iifname "agente0" tcp dport 8080 drop\n')), "deja pasar algo"),
    "policy accept": (dict(filtro=F_OK.replace("policy drop", "policy accept")), "deja pasar algo"),
    "un filtro que corta todo": (dict(filtro="table inet x {\nchain y {\ntype filter hook forward priority 0; policy drop;\n}\n}\n"), "corta algo que hace falta"),
    "el sensor sin tocar": (dict(sensor=S), "GET /clientes?letra=b desde 10.16.3.31 no llega"),
    "solo el sensor del agente": (dict(sensor="tcpdump -i agente0 -w captura/a.pcap\n"), "no llega a los avisos"),
    "sin sensores": (dict(sensor="# ninguno\n"), "no llega a los avisos"),
    "dos sensores en un archivo": (dict(sensor=S + "tcpdump -i agente0 -w captura/taller.pcap\n"), "uno pisa al otro"),
    "un archivo afuera": (dict(sensor=S + "tcpdump -i agente0 -w agente.pcap\n"), "donde lee Suricata"),
    "any": (dict(sensor="tcpdump -i any -w captura/todo.pcap\n"), "una de red.txt"),
    "una expresión": (dict(sensor=S_OK.replace("agente.pcap", "agente.pcap tcp")), "sin expresiones"),
    "el número sin arreglar": (dict(aviso=V + "zona agente 10.16.3.31\n"), "DELETE /planos/9 desde 10.16.1.11 no llega"),
    "sin la zona del agente": (dict(aviso=V.replace("1001621", "1001612")), "no se entera nadie"),
    "la zona con otra dirección": (dict(aviso=V_OK.replace("10.16.3.31", "10.16.3.1")), "la prueba sale de torno, mostrador o asistente"),
    "un renglón mal escrito": (dict(aviso=V_OK + "avisos 3\n"), "no entiendo «avisos 3»"),
    "un nombre en lugar de una dirección": (dict(filtro=F_OK.replace(c4, c4.replace("10.16.4.10", "catalogo"))), "No entiendo el renglón"),
    "un puerto mal escrito": (dict(filtro=F_OK.replace(c4, c4.replace("dport 80", "dport web"))), "No entiendo el renglón"),
    "direcciones de a pares": (dict(filtro=F_OK.replace(c4, 'ip saddr . ip daddr { 10.16.3.31 . 10.16.4.10 } tcp dport 80 accept\n')), "no quiere decir que esté mal"),
    "algo de nft que no conoce": (dict(filtro=F_OK.replace(c4, c4 + "jump otra\n")), "no quiere decir que esté mal"),
}
for caso, (archivos, frase) in malos.items():
    poner(**archivos)
    rechaza("arreglo", caso, frase)
poner()
print(f"verificador: {len(buenos) + 1} arreglos válidos aceptados y {len(malos) + 1} inválidos rechazados")


# --- Las rondas, resueltas solo con lo que se lee
def resolver(caso):
    r = {linea[:13].strip(): linea[13:] for linea in caso.splitlines()[1:]}
    pasa, avisa = r["se espera"].startswith("que conteste"), "que salga un aviso" in r["se espera"]
    if r["cliente"].endswith("200") != pasa:
        return "filtro"
    if "nada de ese origen" in r["captura"]:
        return "sensor"
    if not avisa:
        return "bien"
    if "ninguna alerta" in r["a mano"]:
        return "regla"
    if "con la alerta" not in r["eve.json"]:
        return "registro"
    return "aviso" if "nada" in r["avisos.txt"] else "bien"


vistos = set()
for n in [5, *range(100, 1000)]:
    dadas = dict(zip("abcdef", map(resolver, texto(n).split("\n\n"))))
    assert dadas == {k: paso for k, (paso, _) in ronda(n).items()}, n
    vistos |= set(dadas.values())
assert len(vistos) == 6
dadas = dict(zip("abcdef", map(resolver, (T / "casos.txt").read_text(encoding="utf-8").split("\n\n"))))
escribir({**PASOS, **dadas})
acepta("todo", "todo resuelto")
for letra, paso in dadas.items():
    escribir({**dadas, letra: "regla" if paso != "regla" else "sensor"})
    rechaza("ronda", f"{letra} cambiada", f"{letra}: revisalo.")
print("rondas: 901 resueltas; la 5 es", " ".join(f"{k} {v}" for k, v in dadas.items()))


# --- El script de avisos
def pasar(config, numero, captura, eve):
    return list(avisar.renglones(avisar.leer_config(config), numero, captura, eve))


publicados = Path("hojalata/avisos.txt").read_text(encoding="utf-8").splitlines()
assert pasar("hojalata/avisar.txt", "7", "hojalata/captura", "hojalata/eve.jsonl") == publicados[1:]
poner()
con_arreglo = pasar(A / "avisar.txt", "7", "hojalata/captura", "hojalata/eve.jsonl")
assert any("1001612" in r for r in con_arreglo) and con_arreglo[-1] == "FALLA   agente: la prueba no está en la captura"
G = Path("propia/guardado")
casos = {("1", "r1", "s1"): "bien bien", ("2", "r2", "s2"): "no está en no está en", ("2", "r1", "s1"): "no está en no está en",
         ("3", "r3", "s3"): "bien no está en", ("1", "r1", "no-hay"): "no hay no hay"}
for (n, captura, eve), esperado in casos.items():
    dio = [r for r in pasar("propia/avisar.txt", n, G / f"{captura}.pcap", G / f"{eve}.jsonl") if r[:6] != "ALERTA"]
    resumen = " ".join("bien" if "bien" in r else "no hay" if "no hay" in r else "no está en" for r in dio)
    assert resumen == esperado, (n, captura, eve, dio)
assert len(conexiones(G / "r1.pcap")) == 3 and len(alertas(G / "s1.jsonl")) == 3
print("avisar.py: con las capturas guardadas da lo publicado")


# --- Lo que publica la clase es lo que sale
def sale(*orden):
    return subprocess.run(orden, capture_output=True, text=True).stdout


clase = Path(sys.argv[1]) / "clases/15-monitoreo-que-avisa"
for lengua in ("", ".en"):
    archivo = clase / f"practica{lengua}.md"
    if not archivo.exists():
        continue
    practica = archivo.read_text(encoding="utf-8")
    bloques = {"captura r1": sale("python3", "leer.py", "captura", "propia/guardado/r1.pcap"),
               "eve s1": sale("python3", "leer.py", "eve", "propia/guardado/s1.jsonl"),
               "captura r3": sale("python3", "leer.py", "captura", "propia/guardado/r3.pcap"),
               "captura hojalata": sale("python3", "leer.py", "captura", "hojalata/captura"),
               "eve hojalata": sale("python3", "leer.py", "eve", "hojalata/eve.jsonl"),
               "ronda 5": texto(5)}
    for ruta in ("propia/vigilancia.rules", "propia/avisar.txt", "propia/guardado/avisos.txt", "propia/guardado/r1.txt",
                 "propia/guardado/servidor.txt",
                 *(f"hojalata/{n}" for n in ("red.txt", "permisos.txt", "filtro.nft", "sensor.txt", "vigilancia.rules",
                                              "avisar.txt", "pedidos.txt", "clientes.txt", "servidores.txt", "avisos.txt"))):
        bloques[ruta] = Path(ruta).read_text(encoding="utf-8")
    for nombre, bloque in bloques.items():
        limpio = "\n".join(linea.strip() for linea in bloque.strip().splitlines())
        assert limpio in re.sub(r"(?m)^[ \t]+|[ \t]+$", "", practica), f"{archivo.name}: {nombre} no coincide"
    resuelta = (clase / f"solucion-practica{lengua}.md").read_text(encoding="utf-8")
    assert solucion.strip() in resuelta, f"la salida de check.sh arreglo no coincide en {lengua or 'es'}"
    print(f"{archivo.name}: las salidas publicadas son las que salen")
