#!/usr/bin/env python3
"""Prueba el laboratorio y lo que publica la clase. Uso: python3 probar.py COPIA CLASE. Lo llama probar.sh."""
import itertools
import re
import shutil
import subprocess
import sys
from pathlib import Path

copia, clase = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
trabajo = copia / "trabajo"
hechas = 0


def correr(*args, codigo=0, dice=(), no_dice=()):
    global hechas
    r = subprocess.run([sys.executable, "-B", *args], capture_output=True, text=True, encoding="utf-8", cwd=copia)
    salida = (r.stdout + r.stderr).rstrip()
    assert "Traceback" not in salida, salida
    assert r.returncode == codigo, f"{args}: salió con {r.returncode} y no con {codigo}\n{salida}"
    for d in dice:
        assert d in salida, f"{args}: falta «{d}»\n{salida}"
    for d in no_dice:
        assert d not in salida, f"{args}: sobra «{d}»\n{salida}"
    hechas += 1
    return salida


def poner(archivo, texto):
    (trabajo / archivo).write_text(texto, encoding="utf-8")


def de_nuevo(lengua="es", tabla=None):
    shutil.rmtree(trabajo, ignore_errors=True)
    correr("simular.py", "preparar", *(["en"] if lengua == "en" else []))
    sufijo = ".en" if lengua == "en" else ""
    poner("tabla.csv", tabla or (copia / f"solucion/tabla{sufijo}.csv").read_text(encoding="utf-8"))
    for nombre, tipo in (("planes", "txt"), ("bitacora", "csv")):
        poner(f"{nombre}.{tipo}", (copia / f"solucion/{nombre}{sufijo}.{tipo}").read_text(encoding="utf-8"))
    for n in "12345":
        correr("simular.py", "caso", n)


INICIO = {1: "2027-06-14T13", 2: "2027-06-15T15", 3: "2027-06-16T18", 4: "2027-06-17T11", 5: "2027-06-18T12"}
QUIEN = {1: "Marta", 2: "Iván", 3: "ivan", 4: "Norma", 5: "marta quiroga"}
MEDIDA = r"pausar|suspender|cortar|aislar|apagar|quitar"


def entradas(n, pasos, quien=None, revision="Revisar a las 23:00", motivo="porque sí hacía falta", extra=()):
    """Una decisión por medida, o una sola si no hay ninguna."""
    turnos = [i for i, p in enumerate(pasos, 1) if re.search(rf"^\W*(\d+\W+)?({MEDIDA})", p, re.I)] or [1]
    filas = [f"{INICIO[n]}:{10 * (i - 1):02d}:00Z,{INICIO[n]}:59:00Z,{quien or QUIEN[n]},decision,Lo decidido. {revision},{motivo},c{n}-t{i}," for i in turnos]
    filas += [f"{INICIO[n]}:00:00Z,{INICIO[n]}:59:00Z,ivan,hecho,{que},{por},c{n}-t1," for que, por in extra]
    return "numero,hora_hecho,hora_anotado,quien,tipo,que,motivo,evidencia,corrige\n" + "".join(f"{i},{f}\n" for i, f in enumerate(filas, 1))


def plan(n, *pasos, codigo=0, dice=(), no_dice=(), bitacora=None, **k):
    poner("planes.txt", f"[caso {n}]\nespero: algo\n" + "\n".join(pasos) + "\n")
    poner("bitacora.csv", bitacora or entradas(n, pasos, **k))
    correr("simular.py", "correr", str(n))
    return correr("revisar.py", "caso", str(n), codigo=codigo, dice=dice, no_dice=no_dice)


# 1. La solución publicada, entera, y lo que muestra la clase.
PLAN_ERROR = {"es": "[caso 4]\nespero: x\nsuspender la cuenta\naislar el equipo\ncortar la salida\nvolver aislar el equipo\njuntar procesos\njuntar tmp\n",
              "en": "[case 4]\nexpect: x\nsuspend the account\nisolate the machine\ncut outbound traffic\nundo isolate the machine\ncollect processes\ncollect tmp\n"}
bloques = 0
for lengua, sufijo in (("es", ""), ("en", ".en")):
    de_nuevo(lengua)
    salidas = [correr("simular.py", "correr", c) for c in ("1", "2", "3", "4", "5", "invertido")]
    salidas.append(correr("revisar.py", dice=["no falta nada" if lengua == "es" else "nothing is missing"], no_dice=["FALLA", "FAIL", "mirá", "look  "]))
    correr("revisar.py", "tabla")
    salidas.append((copia / f"solucion/bitacora{sufijo}.csv").read_text(encoding="utf-8"))
    poner("planes.txt", PLAN_ERROR[lengua])
    salidas.append(correr("simular.py", "correr", "4"))
    for archivo in ("solucion-practica", "error"):
        for bloque in re.findall(r"^```text\n(.*?)^```", (clase / f"{archivo}{sufijo}.md").read_text(encoding="utf-8"), re.M | re.S):
            assert any(bloque.rstrip() in s for s in salidas), f"{archivo}{sufijo}.md publica algo que el laboratorio no muestra:\n{bloque}"
            bloques += 1
assert bloques == 10, bloques

# 2. Todos los planes que la solución da por buenos, y otros válidos, con otras palabras.
de_nuevo()
plan(1, "1. aislar el equipo entero", "2. juntar procesos", dice=["«cortar la salida» sola"])
plan(1, "Apagarlo en orden", dice=["tu tabla lo preveía", "«cortar la salida» sola"])
plan(1, "quitarle la corriente", dice=["registro: se perdió, y tu tabla"])
plan(1, "Cortar la salida a la red", "- juntar tmp", "- juntar los procesos", "apagar el equipo", dice=["«cortar la salida» sola"])
plan(1, "suspender la cuenta ivan", "cortar la salida", dice=["c1-t1: esa medida no frenó"])
plan(2, "suspender la cuenta", dice=["había tiempo de juntarlo"])
plan(2, "juntar sesiones", "juntar registro", "suspender la cuenta", quien="Marta")
plan(2, "juntar sesiones", "aislar", dice=["«suspender la cuenta» sola"])
plan(3, "suspender la cuenta avisos", "juntar procesos", no_dice=["sola también"])
plan(3, "suspender la cuenta", "pausar al agente", quien="marta")
plan(3, "cortar la salida", "pausar al agente", "volver cortar la salida", "juntar tmp")
plan(3, "pausar al agente")
plan(4, "aislar el equipo", "juntar procesos", dice=["«cortar la salida» sola"], no_dice=["conexiones: se perdió"])
plan(4, "aislar el equipo", "cortar la salida", "volver a conectar: aislar", "juntar procesos")
plan(5, "juntar tmp", "juntar procesos", "cortar la salida", dice=["ya no había daño en curso"])
plan(5, "juntar procesos", "juntar tmp", "suspender la cuenta")
plan(5, "juntar procesos", "juntar tmp", "esperar", revision="Volver a mirar a las 12:30")
plan(5, "esperar", codigo=1, dice=["c5-t3, procesos: se perdió, no estaba en tu tabla"])
plan(5, "esperar", extra=[("El programa terminó antes de juntarlo", "Nadie lo copió a tiempo")], dice=["la bitácora dice por qué"])
for revision in ("Se revisa a las 14:00 UTC", "Próximo control: 13:30", "Revisar mañana a las 09:00", "Volver a mirar 2027-06-15T09:00:00Z"):
    plan(1, "cortar la salida", revision=revision)

plan(1, "cortar la salida", bitacora=entradas(1, ["cortar"]).replace("c1-t1", "\"Caso 1, turno 1\""))

# 3. Lo que tiene que rechazar.
NO_REPARA = ["ese daño no se repara"]
plan(1, "juntar conexiones", "cortar la salida", codigo=1, dice=NO_REPARA)
plan(1, "esperar", "cortar la salida", codigo=1, dice=NO_REPARA)
plan(1, "suspender la cuenta", codigo=1, dice=["el daño sigue", *NO_REPARA])
plan(1, "cortar la salida", "juntar tmp", "volver cortar la salida", codigo=1, dice=["el daño sigue", *NO_REPARA])
plan(2, "cortar la salida", "juntar sesiones", codigo=1, dice=["el daño sigue"])
plan(3, "juntar procesos", "pausar al agente", codigo=1, dice=NO_REPARA)
plan(4, "juntar procesos", "juntar tmp", "cortar la salida", codigo=1, dice=NO_REPARA)
plan(1, "cortar la salida", codigo=1, quien="ivan", dice=["quién autoriza en este caso: Marta"])
plan(2, "suspender la cuenta", codigo=1, quien="lucia", dice=["quién autoriza en este caso"])
plan(1, "cortar la salida", codigo=1, motivo="", dice=["falta el motivo"])
for revision in ("", "Revisar pronto", "Revisar a las 13:00", "Son las 14:00"):
    plan(1, "cortar la salida", codigo=1, revision=revision, dice=["falta la hora de revisión"])
plan(1, "cortar la salida", codigo=1, bitacora=entradas(1, ["esperar", "cortar"]), dice=["falta una entrada de tipo decision que cite c1-t1"])
plan(1, "cortar la salida", codigo=1, bitacora=entradas(1, ["cortar"]).replace("decision", "hecho"), dice=["falta una entrada de tipo decision"])
plan(5, "juntar procesos", codigo=1, bitacora=entradas(1, ["cortar"]), dice=["no tomar ninguna medida: falta"])
plan(1, "cortar la salida", codigo=1, bitacora=entradas(1, ["cortar"]).replace("T13:00:00Z", " 13 hs"), dice=["las horas van así"])

# Una entrada corregida ya no cuenta: cuenta la que la reemplaza.
buena = entradas(1, ["cortar la salida"])
mala = buena.replace("Revisar a las 23:00", "Sin hora")
renglon = buena.splitlines()[1]
plan(1, "cortar la salida", bitacora=mala + "2" + renglon[1:] + "1\n")
plan(1, "cortar la salida", codigo=1, bitacora=mala + "2" + renglon[1:] + "5\n", dice=["en corrige va el número"])

# 4. Lo que la tabla no preveía necesita su motivo.
celda = ",conexiones,"
sin_conexiones = (copia / "solucion/tabla.csv").read_text(encoding="utf-8").replace(celda, ",nada,", 1)
de_nuevo(tabla=sin_conexiones)
plan(1, "cortar la salida", codigo=1, dice=["conexiones: se perdió, no estaba en tu tabla de antes"])
poner("tabla.csv", sin_conexiones.replace(",nada,Lo que se publica", ",conexiones,Lo que se publica"))
correr("revisar.py", "caso", "1", codigo=1, dice=["no estaba en tu tabla de antes"])  # corregirla después no la vuelve previsión
plan(1, "cortar la salida", motivo="Salen grabaciones. Se pierde la lista de conexiones", dice=["la bitácora dice por qué"])
plan(4, "cortar la salida")  # hay otra copia: no se pierde nada

# 5. La tabla: formas que valen y formas que no.
for bueno in ("conexiones y sesiones", '"conexiones, /tmp"', "Conexiones / sesiones", "las conexiones abiertas", "todo", "Nada"):
    de_nuevo(tabla=(copia / "solucion/tabla.csv").read_text(encoding="utf-8").replace(celda, f",{bueno},", 1))
    correr("revisar.py", "tabla")
de_nuevo(tabla=(copia / "solucion/tabla.csv").read_text(encoding="utf-8").replace(",nada,", ",procesos,", 1))
plan(3, "pausar al agente", dice=["tu tabla decía que se llevaba procesos, y acá siguió"])
base = (copia / "solucion/tabla.csv").read_text(encoding="utf-8")
for malo, que in ((base.replace(celda, ",todo menos registro,", 1), "0"), (base.replace(celda, ",no se pierden procesos,", 1), "1"), (base.replace(celda, ",la evidencia,", 1), "2")):
    poner("tabla.csv", malo)
    correr("revisar.py", "tabla", codigo=1, dice=["en que_se_pierde van solo"])
poner("tabla.csv", "\n".join(base.splitlines()[:-1]) + "\n")
correr("revisar.py", "tabla", codigo=1, dice=["falta el renglón «quitar la corriente»"])
poner("tabla.csv", base.replace(",Marta,", ",,", 1))
correr("revisar.py", "tabla", codigo=1, dice=["falta quien_autoriza"])
poner("tabla.csv", base.replace(";", ",").replace(",", ";") if '"' not in base else re.sub(r'"[^"]*"', "x", base).replace(",", ";"))
correr("revisar.py", "tabla")
shutil.rmtree(trabajo)
correr("simular.py", "preparar")
correr("simular.py", "caso", "1", codigo=1, dice=["Primero completá tu tabla"])
correr("simular.py", "correr", "1", codigo=1, dice=["Antes leé el caso"])
correr("simular.py", "preparar", codigo=1, dice=["Ya existe trabajo/"])

# 6. El invertido. La diferencia la escribe quien estudia.
de_nuevo()
solucion = (copia / "solucion/planes.txt").read_text(encoding="utf-8")
antes, _ = solucion.split("[invertido]")


def invertido(caso, *pasos, codigo=0, dice=(), diferencia="cambió esto"):
    poner("planes.txt", antes + f"[invertido]\ncaso: {caso}\nespero: x\n" + "\n".join(pasos) + f"\ndiferencia: {diferencia}\n")
    correr("simular.py", "correr", "invertido")
    return correr("revisar.py", "invertido", codigo=codigo, dice=dice)


invertido(1, "juntar tmp", "juntar procesos", "cortar la salida", dice=["invertido: 70 grabaciones"])
invertido(2, "suspender la cuenta", "juntar sesiones", dice=["tu plan: 6 horarios", "invertido: 4 horarios", "se perdió: sesiones"])
invertido(3, "juntar procesos", "pausar al agente", "juntar tmp")
invertido(4, "juntar procesos", "juntar tmp", "cortar la salida")
invertido(5, "juntar tmp", "juntar procesos", codigo=1, dice=["Elegí otro para invertir"])
invertido(1, "cortar la salida", "juntar tmp", "juntar procesos", codigo=1, dice=["si en el tuyo primero se frena"])
invertido(1, "juntar procesos", "cortar la salida", codigo=1, dice=["los mismos pasos"])
invertido(1, "juntar tmp", "juntar procesos", "cortar la salida", diferencia="", codigo=1, dice=["falta «diferencia:»"])

# En inglés, con otras palabras.
de_nuevo("en")
for n, pasos, quien, que in ((1, ["cut off outbound internet traffic", "collect the processes", "collect /tmp"], "Marta", "Cut it. To be reviewed at 14:00"),
                             (1, ["isolate the whole machine", "2. collect processes"], "marta", "Isolated. Check again at 13:30"),
                             (1, ["power off the machine"], "Marta", "Off. Next review at 15:00"), (1, ["pull the power cord"], "Marta", "Unplugged. Look again at 14:00"),
                             (2, ["collect sessions", "suspend lucia's account"], "Iván", "Suspended. Review at 16:00"), (3, ["pause agent"], "Iván", "Paused. Review at 18:30"),
                             (5, ["collect processes", "collect tmp", "wait"], "Marta", "No cuts. Review tomorrow at 09:00")):
    cita = next((i for i, p in enumerate(pasos, 1) if not re.match(r"(\d\. )?collect|wait", p)), 1)
    poner("planes.txt", f"[case {n}]\nexpect: x\n" + "\n".join(pasos) + "\n")
    poner("bitacora.csv", entradas(n, ["-"] * (cita - 1) + ["cortar"], quien=quien, revision=que, motivo="it had to be done"))
    correr("simular.py", "correr", str(n))
    correr("revisar.py", "case", str(n), no_dice=["FAIL"])
poner("planes.txt", "[case 1]\nexpect: x\ncollect connections\ncut outbound traffic\n")
poner("bitacora.csv", entradas(1, ["-", "cortar"], revision="Review at 14:00"))
correr("revisar.py", "caso", "1", codigo=1, dice=["that damage can't be repaired"])

# Lo que se perdió sin estar previsto, escrito como pide la práctica; y la cuenta del agente, que no es el agente.
PERDIDA = {"es": ("caso", "Iván,hecho,Se perdieron los procesos,el programa terminó solo", "juntar tmp", "Sin medidas. Revisar a las 14:00", "se perdió, y la bitácora dice por qué", "cita un turno de este caso, como c5-t3"),
           "en": ("case", "Iván,hecho,The processes were lost,the program ended on its own", "collect tmp", "No measures. Review at 14:00", "it was lost, and the log says why", "cites a turn of this case, such as c5-t3")}
CUENTA = {"es": (("suspender la cuenta del agente", "suspender avisos", "suspender la cuenta avisos del agente"), ("suspender al agente", "parar al agente", "pausar al agente"), "caso", "espero"),
          "en": (("suspend the agent's account", "suspend avisos", "suspend the account of the agent"), ("suspend the agent", "stop the agent", "pause the agent"), "case", "expect")}
for lengua in ("es", "en"):
    de_nuevo(lengua)
    palabra, hecho, junta, sin_medidas, bien_dicho, mal_dicho = PERDIDA[lengua]
    poner("planes.txt", f"[{palabra} 5]\n{CUENTA[lengua][3]}: x\n{junta}\n")
    correr("simular.py", "correr", "5")
    decidido = entradas(5, ["-"], revision=sin_medidas, motivo="x")
    for cita, codigo, dice in (("c5-t3", 0, bien_dicho), (f"{palabra} 5", 1, mal_dicho), ("c4-t3", 1, mal_dicho)):
        poner("bitacora.csv", decidido + f"2,2027-06-18T12:30:00Z,2027-06-18T12:59:00Z,{hecho},{cita},\n")
        correr("revisar.py", "caso", "5", codigo=codigo, dice=[dice], no_dice=[] if codigo else ["FALLA", "FAIL"])
    de_la_cuenta, del_agente, palabra, espero = CUENTA[lengua]
    for pasos, medida in ((de_la_cuenta, {"es": "suspender la cuenta", "en": "suspend the account"}[lengua]), (del_agente, {"es": "pausar al agente", "en": "pause the agent"}[lengua])):
        for paso in pasos:
            poner("planes.txt", f"[{palabra} 3]\n{espero}: x\n{paso}\n")
            poner("bitacora.csv", entradas(3, ["cortar"], revision="Review at 23:00" if lengua == "en" else "Revisar a las 23:00", motivo="x"))
            correr("simular.py", "correr", "3", dice=[f"c3-t1  18:00  {medida}"])
            correr("revisar.py", "caso", "3", dice=[f"c3-t1, {medida}"], no_dice=["FALLA", "FAIL"])

# 7. Avisos de lo mal escrito, sin detalle del programa.
de_nuevo()
for pasos, que in (("juntar procesos y tmp", "una cosa por turno"), ("juntar evidencia", "una cosa por turno"), ("rezar", "No entiendo este renglón"),
                   ("\n".join(["esperar"] * 7), "entran 6"), ("", "no tiene ningún paso"), ("apagar en orden\nvolver apagar en orden", "no se vuelve a encender")):
    poner("planes.txt", f"[caso 1]\nespero: x\n{pasos}\n")
    correr("simular.py", "correr", "1", codigo=1, dice=[que])
poner("planes.txt", "[caso 1]\nespero:\ncortar la salida\n")
correr("simular.py", "correr", "1", codigo=1, dice=["antes de correrlo"])
poner("planes.txt", "[caso 4]\nespero: x\npausar al agente\n")
correr("simular.py", "correr", "4", codigo=1, dice=["no hay ningún agente"])

# 8. Las pruebas mínimas del error plantado: cada una muestra lo que dice la solución.
for pasos, sigue, cuantas in ((["suspender la cuenta", "aislar", "volver aislar"], "y sigue", 120), (["cortar la salida", "volver cortar la salida"], "y sigue", 120), (["cortar la salida"], "y no sigue", 45)):
    poner("planes.txt", "[caso 4]\nespero: x\n" + "\n".join(pasos) + "\n")
    correr("simular.py", "correr", "4", dice=[f"daño: {cuantas} fichas copiadas afuera, {sigue}"], no_dice=["Pilar"] if cuantas == 45 else [])

# 9. Cada plan corto posible: el simulador nunca se rompe, y el criterio del daño es el que dice la consigna.
sys.path.insert(0, str(copia))
sys.dont_write_bytecode = True
from casos import CASOS, SE_LLEVA  # noqa: E402
from comun import MEDIDAS, RASTROS  # noqa: E402
from simular import contestar, simular  # noqa: E402

PASOS = [("medida", m) for m in MEDIDAS] + [("juntar", r) for r in RASTROS] + [("esperar", None)]
planes = 0
for n, datos in CASOS.items():
    for largo in (1, 2, 3):
        for pasos in itertools.product(PASOS, repeat=largo):
            r = simular(n, list(pasos))
            planes += 1
            frena = any(p[0] == "medida" and p[1] in datos["frena"] for p in pasos)
            assert r["turnos"][-1]["activo"] == (datos["danio"][1] > 0 and not frena)
            assert not set(r["juntado"]) & set(r["perdido"])
            assert all(m is None or x in SE_LLEVA[m] for x, (_, m) in r["perdido"].items())
            for (rastro, _, _), (_, respuesta) in zip(datos["preguntas"], contestar(n, r)):
                assert ("YA NO" in respuesta) == (rastro in r["perdido"])
print(f"{hechas} corridas como se esperaba, {bloques} bloques de la clase iguales a la salida y {planes} planes cortos simulados.")
