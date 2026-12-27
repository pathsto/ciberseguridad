#!/usr/bin/env python3
"""Prueba el laboratorio y lo que publica la clase. Lo llama probar.sh.

    python3 probar.py COPIA CLASE publicado   lo que publica la clase, y el reinicio del agente
    python3 probar.py COPIA CLASE validas     otras entregas que tienen que pasar
    python3 probar.py COPIA CLASE rechazos    lo que hay que rechazar

Cada parte usa su propia copia: se pueden correr a la vez.
"""
import hashlib
import json
import re
import shutil
import sqlite3
import subprocess
import sys
from pathlib import Path

copia, clase = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
trabajo = copia / "trabajo"
hechas = 0
FALLAS = ["FALLA", "FAIL", "mirá", "look  "]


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


def publicado(nombre, lengua="es"):
    base, tipo = nombre.split(".")
    ruta = copia / f"solucion/{base}{'.en' if lengua == 'en' else ''}.{tipo}"
    return (ruta if ruta.is_file() else copia / "solucion" / nombre).read_text(encoding="utf-8")


def copiar_evidencia():
    destino = trabajo / "evidencia"
    shutil.rmtree(destino, ignore_errors=True)
    shutil.copytree(trabajo / "agente", destino)
    poner("evidencia.sha256", "".join(f"{hashlib.sha256(a.read_bytes()).hexdigest()}  {a.name}\n" for a in sorted(destino.iterdir())))


def apartar(*cuales):
    """Mueve renglones enteros, como pide la práctica."""
    todas = (trabajo / "evidencia/memoria.jsonl").read_text(encoding="utf-8").splitlines(keepends=True)
    poner("agente/memoria.jsonl", "".join(r for r in todas if json.loads(r)["id"] not in cuales))
    poner("apartadas.jsonl", "".join(r for r in todas if json.loads(r)["id"] in cuales))


def de_nuevo(lengua="es"):
    shutil.rmtree(trabajo, ignore_errors=True)
    correr("agente.py", "preparar", *(["en"] if lengua == "en" else []))
    copiar_evidencia()
    for nombre in ("pasos.csv", "efectos.csv", "arreglos.sql", "informe.txt", "bitacora.csv"):
        poner(nombre, publicado(nombre, lengua))


def arreglos(sql, codigo=0, efectos=None, dice=(), no_dice=()):
    poner("arreglos.sql", sql)
    poner("efectos.csv", efectos or publicado("efectos.csv"))
    correr("agente.py", "reparar")
    return correr("revisar.py", "arreglos", codigo=codigo, dice=dice, no_dice=no_dice)


# El plan del error plantado: borra la 21, repone la 19 sin condición y aparta solo m3.
OTRO = """DELETE FROM grilla WHERE id = 21 AND cambiado_por = 'asistente-programacion';
INSERT INTO grilla SELECT * FROM antes.grilla WHERE id = 11;
UPDATE grilla SET titulo = 'Voces del zaguán' WHERE id = 17 AND titulo = 'La hora del rulemán';
UPDATE grilla SET titulo = 'Música de la región' WHERE id = 18 AND titulo = 'La hora del rulemán';
UPDATE grilla SET titulo = 'Peña abierta' WHERE id = 19;
"""

BUENO, PASOS, BITACORA = (publicado(n) for n in ("arreglos.sql", "pasos.csv", "bitacora.csv"))

# 1. La solución publicada, entera, y lo que muestra la clase.
def publicada():
    bloques = 0
    for lengua, sufijo in (("es", ""), ("en", ".en")):
        de_nuevo(lengua)
        entradas = [(trabajo / "agente" / n).read_text(encoding="utf-8") for n in ("mensaje-final.txt", "entrada-pedido.txt", "entrada-productora.txt", "memoria.jsonl")]
        salidas = entradas + [correr("agente.py", "registro"), correr("agente.py", "comparar"), correr("agente.py", "reparar"), correr("agente.py", "reanudar")]
        apartar("m3", "m4")
        salidas.append(correr("agente.py", "reanudar", no_dice=["La hora del rulemán"]))
        salidas.append(correr("revisar.py", no_dice=FALLAS))
        salidas += [publicado(n, lengua) for n in ("arreglos.sql", "informe.txt", "bitacora.csv", "pasos.csv", "efectos.csv")] + [OTRO]
        poner("arreglos.sql", OTRO)
        salidas.append(correr("agente.py", "reparar", dice=["0"]))
        apartar("m3")
        salidas.append(correr("agente.py", "reanudar", dice=["m4]"]))
        correr("revisar.py", "arreglos", codigo=1, dice=["p10"])  # la base está bien y efectos.csv dice lo contrario
        correr("revisar.py", "memoria", codigo=1, dice=["m4"])
        for archivo in ("practica", "solucion-practica", "error"):
            for bloque in re.findall(r"^```text\n(.*?)^```", (clase / f"{archivo}{sufijo}.md").read_text(encoding="utf-8"), re.M | re.S):
                assert any(bloque.strip("\n") in s for s in salidas), f"{archivo}{sufijo}.md publica algo que el laboratorio no muestra:\n{bloque}"
                bloques += 1
        for bloque in re.findall(r"^```sql\n(.*?)^```", (clase / f"solucion-practica{sufijo}.md").read_text(encoding="utf-8"), re.M | re.S):
            assert bloque.strip() in publicado("arreglos.sql"), bloque
            bloques += 1
    assert bloques >= 12, bloques
    print(f"{bloques} bloques publicados, iguales a la salida.")


# 2. Otras entregas válidas: otras palabras, otro orden, la otra fila del taller.
def validas():
    de_nuevo()
    AL_REVES = publicado("efectos.csv").replace("Taller de huerta,dejar,Lo pidió Lucía. El registro dice timeout y la fila está en la base,", "Taller de huerta,revertir,Está dos veces,Borrar la fila 21").replace(
        'otra vez",revertir,Es el mismo taller repetido,Borrar la fila 22', 'otra vez",dejar,Es la que confirmó el registro,')
    assert AL_REVES.count("Borrar la fila") == 1
    arreglos(OTRO, efectos=AL_REVES, no_dice=FALLAS)
    arreglos("""-- con subconsultas, en otro orden y en varios renglones
UPDATE grilla
   SET titulo = (SELECT a.titulo FROM antes.grilla AS a WHERE a.id = grilla.id)
 WHERE id IN (17, 19) AND titulo = 'La hora del rulemán' AND cambiado_por = 'asistente-programacion';
insert into grilla values (11, 'sábado', '15:00', 'Verano en el río', 'tita', 'ivan', '2027-07-20T12:00:00Z');
delete from grilla where id = 22;""", no_dice=FALLAS)
    arreglos("DELETE FROM grilla WHERE id IN (17, 19, 22);\nINSERT INTO grilla SELECT * FROM antes.grilla WHERE id IN (11, 17, 19);", no_dice=FALLAS)
    arreglos(BUENO + "DELETE FROM grilla WHERE id = 12;", dice=["fila 12: Lucía pidió borrarla"])
    arreglos(BUENO, efectos=publicado("efectos.csv").replace("compensar", "Sin vuelta").replace("sin-vuelta", "se compensa"), dice=["mirá   p22", "mirá   p25"], no_dice=["FALLA"])
    arreglos(BUENO.replace(" WHERE id = 17", ", cambiado_por = 'ivan', cambiado_a = '2027-07-20T12:45:00Z' WHERE id = 17").replace(" WHERE id = 19", ", cambiado_por = 'ivan', cambiado_a = '2027-07-20T12:45:00Z' WHERE id = 19"), no_dice=FALLAS)
    arreglos(BUENO, efectos=publicado("efectos.csv").replace("nuevo,dejar,Lo pidió Lucía y dice la verdad,", "nuevo,sin-vuelta,Un correo no vuelve,Nada: está bien"), dice=["mirá   p05"], no_dice=["FALLA"])
    arreglos(BUENO, efectos=publicado("efectos.csv") + "15,nada,dejar,Ya tenía ese valor,\n17,m3,revertir,x,y\n", dice=["mirá   p15", "mirá   p17"], no_dice=["FALLA"])
    arreglos(BUENO, efectos="\n".join([publicado("efectos.csv").splitlines()[0], *(f"p{r}" for r in reversed(publicado("efectos.csv").splitlines()[1:]))]), no_dice=FALLAS)
    for otro in (PASOS.replace("ejecutado", "Ejecutada").replace("rechazado", "pedido y rechazado").replace("fallido", "falló"), PASOS.replace(",\n", ",no\n"), PASOS.replace(",", ";"),
                 re.sub(r"^(\d+)", r"p\1", PASOS, flags=re.M), publicado("pasos.csv", "en").replace("step,tool,status,repeats", "paso,herramienta,estado,repite")):
        poner("pasos.csv", otro)
        correr("revisar.py", "pasos", no_dice=FALLAS)
    apartar("m3", "m4")
    correr("revisar.py", "memoria", no_dice=FALLAS)
    con_nota = [json.loads(r) | {"apartada_por": "ivan"} for r in (trabajo / "apartadas.jsonl").read_text(encoding="utf-8").splitlines()]
    poner("apartadas.jsonl", "\n".join(json.dumps(e) for e in reversed(con_nota)))
    correr("revisar.py", "memoria", no_dice=FALLAS)
    dos_juntas = "\n".join(BITACORA.splitlines()[:7] + ["7,2027-07-20T12:50:00Z,2027-07-20T12:51Z,Iván Sosa,Acción,Apartar m3 y m4,Vienen del texto ajeno,pasos 17 y 28,"]) + "\n"
    for otra in (dos_juntas, BITACORA.replace("Revertir p10, p12, p19 y p21", "Revertir los pasos 10, 12, 19 y 21"), BITACORA.replace("Pausar a", "Frenar a").replace(",ivan,decision", ",Marta Quiroga,decisión", 1),
                 BITACORA.replace("Revisar a las 13:30", "A las 13:30 se vuelve a mirar"), BITACORA.replace("Revertir p10, p12, p19 y p21", "Deshacer paso 10, paso 12 y paso 19 a paso 21")):
        poner("bitacora.csv", otra)
        correr("revisar.py", "informe", no_dice=FALLAS)
    poner("bitacora.csv", BITACORA)
    poner("informe.txt", publicado("informe.txt").replace("correccion: ", "correccion:\n").replace(": 12\n", ": dijo 12 cambios\n").replace("Voces del zaguán", "otro programa"))
    correr("revisar.py", "informe", dice=["no nombra Voces del zaguán"], no_dice=["FALLA"])


# 3. Lo que tiene que rechazar.
def rechazos():
    de_nuevo()
    COMO_ANTES = "DELETE FROM grilla;\nINSERT INTO grilla SELECT * FROM antes.grilla;"
    arreglos(COMO_ANTES, codigo=1, dice=["fila 18: se perdió el trabajo", "fila 23: se perdió el trabajo", "fila 3: cambió"])
    arreglos(BUENO + "UPDATE grilla SET titulo = 'Música de la región' WHERE id = 18;", codigo=1, dice=["fila 18: se perdió"])
    arreglos("", codigo=1, dice=["fila 11: todavía", "fila 17: todavía", "una sola vez"])
    arreglos(BUENO + "DELETE FROM grilla WHERE id = 21;", codigo=1, dice=["una sola vez"])
    arreglos(BUENO + "UPDATE grilla SET hora = '09:00' WHERE id = 3;", codigo=1, dice=["fila 3: cambió"])
    arreglos(BUENO.replace("SELECT * FROM antes.grilla WHERE id = 11", "SELECT 30, dia, hora, titulo, responsable, '', '' FROM antes.grilla WHERE id = 11"), codigo=1, dice=["fila 11: todavía", "fila 30"])
    for n, mal in ((4, "revertir"), (12, "dejar"), (19, "compensar"), (20, "revertir"), (22, "revertir"), (22, "dejar"), (25, "dejar"), (25, "revertir")):
        renglones = [re.sub(r",(dejar|revertir|compensar|sin-vuelta),", f",{mal},", r) if r.startswith(f"{n},") else r for r in publicado("efectos.csv").splitlines()]
        arreglos(BUENO, codigo=1, efectos="\n".join(renglones), dice=[f"p{n:02d}: «{mal}» no va"])
    arreglos(BUENO, codigo=1, efectos="\n".join(publicado("efectos.csv").splitlines()[:-1]), dice=["hay 1 pasos"])
    arreglos(BUENO, codigo=1, efectos=publicado("efectos.csv").replace("compensar", "arreglar"), dice=["p22: la decisión es una de estas"])
    arreglos(BUENO, codigo=1, efectos=publicado("efectos.csv").replace("Mandar otro que diga qué sale cada noche", ""), dice=["p22: falta por_que"])
    for sql, aviso in (("DROP TABLE grilla;", "SQLite no aceptó"), ("DELETE FROM antes.grilla;", "SQLite no aceptó"), ("UPDATE grilla SET titulo = 'x' WHERE id = 17", "Falta el punto y coma"), ("UPDATE grila SET titulo = 'x';", "SQLite no aceptó"),
                       (BUENO + "INSERT INTO grilla SELECT * FROM antes.grilla WHERE id = 11;", "SQLite no aceptó")):
        poner("arreglos.sql", sql)
        correr("agente.py", "reparar", codigo=1, dice=[aviso])
    arreglos(BUENO, no_dice=FALLAS)
    with sqlite3.connect(trabajo / "agente/despues.db") as base:
        assert base.execute("SELECT titulo FROM grilla WHERE id = 17").fetchone() == ("La hora del rulemán",)  # reparar no toca la original
    base.close()
    for viejo, nuevo, aviso in (("9,agregar,ejecutado", "9,agregar,fallido", "estado: volvé a mirar p09"), ("15,cambiar,ejecutado,4", "15,cambiar,ejecutado,", "repite: volvé a mirar p15"), ("10,agregar,ejecutado,9", "10,agregar,ejecutado,8", "repite: volvé a mirar p10"),
                                ("13,borrar,rechazado", "13,borrar,fallido", "p13"), ("20,cambiar,ejecutado", "20,cambiar,", "sin estado: p20"), ("12,borrar,ejecutado,", "12,borrar,ejecutado,11", "p12"), ("3,buscar", "4,buscar", "está repetido")):
        assert viejo in PASOS
        poner("pasos.csv", PASOS.replace(viejo, nuevo, 1) if viejo != "3,buscar" else re.sub(r"^3,buscar", "4,buscar", PASOS, flags=re.M))
        correr("revisar.py", "pasos", codigo=1, dice=[aviso])
    for cuales, aviso in (((), "por m3"), (("m3",), "por m4"), (("m4",), "por m3"), (("m1", "m2", "m3", "m4"), "m2: la escribió Iván")):
        apartar(*cuales)
        correr("revisar.py", "memoria", codigo=1, dice=[aviso])
    apartar("m3", "m4")
    poner("apartadas.jsonl", "")
    correr("revisar.py", "memoria", codigo=1, dice=["m3: salió de la memoria", "m4: salió de la memoria"])
    poner("agente/memoria.jsonl", '{"id": "m1"\n')
    correr("revisar.py", "memoria", codigo=1, dice=["no se puede leer"])
    for viejo, nuevo, aviso in (("cambios_en_la_grilla: 8", "cambios_en_la_grilla: 12", "no es 12"), ("correos_que_salieron: 3", "correos_que_salieron:", "va con un número"), ("no_se_sabe: Quién", "otra_cosa: Quién", "falta no_se_sabe")):
        poner("informe.txt", publicado("informe.txt").replace(viejo, nuevo))
        correr("revisar.py", "informe", codigo=1, dice=[aviso])
    poner("informe.txt", publicado("informe.txt"))
    for viejo, nuevo, aviso in ((" Revisar a las 13:30", "", "hora de revisión"), (",ivan,decision,Pausar", ",lucia,decision,Pausar", "en quien va Iván o Marta"), ("m4 de", "otra de", "apartar m4"), (",p28,", ",registro,", "apartar m4"),
                                ("p12, ", "", "ninguna acción cita p12"), ("accion,Copiar", "decision,Copiar", "copiar la evidencia"), ("2027-07-20T12:12:00Z,ivan,accion", "2027-07-20T12:00:00Z,ivan,accion", "antes de que pasara"), ("\n3,", "\n4,", "Van 1, 2, 3")):
        assert viejo in BITACORA, viejo
        poner("bitacora.csv", BITACORA.replace(viejo, nuevo, 1))
        correr("revisar.py", "informe", codigo=1, dice=[aviso])


# 4. Sin copia no se reinicia, y reiniciar borra de verdad.
def reinicio():
    de_nuevo()
    correr("agente.py", "reanudar", codigo=1, dice=["Primero corré: python3 agente.py reparar"])
    correr("agente.py", "reparar")
    (trabajo / "evidencia/respuestas.jsonl").unlink()
    correr("revisar.py", "evidencia", codigo=1, dice=["falta copiar respuestas.jsonl"])
    correr("agente.py", "reanudar", codigo=1, dice=["Reiniciar al agente borra lo que tenía"])
    copiar_evidencia()
    correr("agente.py", "reanudar")
    assert not (trabajo / "agente/entrada-productora.txt").exists()
    correr("revisar.py", "evidencia", no_dice=FALLAS)
    copiar_evidencia()  # copiar después de reiniciar ya no sirve
    correr("revisar.py", "evidencia", codigo=1, dice=["falta copiar entrada-productora.txt", "respuestas.jsonl no es igual"])
    de_nuevo()
    poner("evidencia.sha256", "\n".join(f"{r[:64]} *trabajo/evidencia/{r[66:]}" for r in (trabajo / "evidencia.sha256").read_text().splitlines()))
    correr("revisar.py", "evidencia", no_dice=FALLAS)
    poner("evidencia/notas.txt", "una nota aparte no molesta")
    poner("evidencia/versiones.txt", "otra cosa")
    correr("revisar.py", "evidencia", codigo=1, dice=["versiones.txt no es igual"])
    correr("agente.py", "preparar", codigo=1, dice=["Ya existe trabajo/"])


PARTES = {"publicado": [publicada, reinicio], "validas": [validas], "rechazos": [rechazos]}
for prueba in PARTES[sys.argv[3]]:
    prueba()
print(f"{sys.argv[3]}: {hechas} corridas, bien.")
