#!/usr/bin/env python3
"""Prueba el laboratorio y lo que publica la clase. Uso: python3 probar.py COPIA CLASE. Lo llama probar.sh."""
import re
import shutil
import subprocess
import sys
from pathlib import Path

copia, clase = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
trabajo = copia / "trabajo"


def correr(*args, codigo=0):
    r = subprocess.run([sys.executable, *args], capture_output=True, text=True, encoding="utf-8", cwd=copia)
    salida = (r.stdout + r.stderr).rstrip()
    assert r.returncode == codigo, f"{args}: salió con {r.returncode} y no con {codigo}\n{salida}"
    return salida


def poner(archivo, texto):
    (trabajo / archivo).write_text(texto, encoding="utf-8")


def cambiar(texto, *pares):
    for de, a in pares:
        assert de in texto, f"no está: {de}"
        texto = texto.replace(de, a)
    return texto


def rechaza(que, caso, *textos, codigo=1):
    salida = correr("revisar.py", que, codigo=codigo)
    for texto in textos:
        assert texto in salida, f"falta «{texto}» en {caso}:\n{salida}"


CRITERIOS = {
    "es": "daño: se leyeron datos de socios sin permiso -> irene\ncuentas: `tomas` fuera de hora → Tomás\n"
          "tiempo: 45 minutos sin saber -> tomas\ndecisión: hay que hablar con un diario -> Irene Paz\n",
    "en": "damage: members' data was read without permission -> irene\naccounts: `tomas` at odd hours -> Tomás\n"
          "time: 45 minutes without knowing -> tomas\ndecision: a newspaper has to be answered -> Irene Paz\n",
}
RESPUESTAS = {
    "es": ["de 14:21 a 14:33", "216", "P-74, que nombra /catalogo/", "Se pausó P-74 a las 14:33. Se deshace al reanudarlo",
           "No se sabe: flujos.log", "Reiniciarlo. Pasa solo a las 15:00", "Si se reanuda P-74 y si se avisa a los socios",
           "Tomás copia la carpeta temporal a las 12:00"],
    "en": ["from 14:21 to 14:33", "216", "P-74, which names /catalogo/", "P-74 was paused at 14:33; undone by resuming it",
           "Not known: flujos.log", "Restart it; by itself at 15:00", "Whether P-74 is resumed and whether the members are told",
           "Tomás copies the temporary folder at 12:00"],
}
# Otras maneras de decir lo mismo. Tienen que pasar con la nota publicada.
OTRAS = {
    "es": [(1, "14:21:08 - 14:33:40"), (2, "216 fichas"), (3, "p74; catálogo"), (4, "pausar el permiso, 14.33, y se saca la pausa"),
           (5, "no se puede saber, faltan señales en flujos"), (6, "que no se reinicie, los jueves a las 15"),
           (7, "avisarles a los socios, y hasta cuándo sigue la pausa"), (8, "a las 12 Tomás guarda una copia"),
           (3, "permiso 74, /catalogo/"), (5, "no lo sabemos: flujos.log"), (5, "No hay datos de esas horas en flujos.log"),
           (6, "reiniciarlo, 15hs"), (7, "si se reactiva el agente y decírselo a los socios"), (8, "Tomás copia la carpeta, 12h")],
    "en": [(1, "14:21:08 - 14:33:40"), (2, "216 records"), (3, "p74; the catalogue"), (4, "paused the permission, 14:33; lift the pause"),
           (5, "we can't tell, flujos has missing signals"), (6, "don't reboot it, 15:00"),
           (7, "telling the members, and how long the pause lasts"), (8, "at noon Tomás saves a copy"),
           (3, "permission 74, /catalogo/"), (5, "It isn’t known: flujos.log"), (5, "There’s no data for those hours in flujos.log"),
           (6, "restart it, 15h"), (8, "Tomás copies the folder, 12h")],
}
MALAS = {
    "es": [(1, "de 14:21 a 14:36"), (2, "222"), (3, "P-74, /socios/"), (4, "se pausó a las 14:33"), (5, "No, según flujos.log"),
           (5, "No, no hay datos de salidas en flujos.log"), (3, "permiso 73, /catalogo/"),
           (6, "reiniciarlo, a las 12:00"), (7, "si se reanuda P-74"), (8, "Rocío copia la carpeta a las 12:00")],
    "en": [(1, "from 14:21 to 14:36"), (2, "222"), (3, "P-74, /socios/"), (4, "paused at 14:33"), (5, "No, by flujos.log"),
           (5, "No, there’s no data going out in flujos.log"), (3, "permission 73, /catalogo/"),
           (6, "restart it, at 12:00"), (7, "whether P-74 is resumed"), (8, "Rocío copies the folder at 12:00")],
}


def contestar(lengua, *cambios):
    todas = dict(enumerate(RESPUESTAS[lengua], 1))
    todas.update(cambios)
    poner("respuestas.txt", "".join(f"{n}: {r}\n" for n, r in todas.items()))


for lengua, sufijo in (("es", ""), ("en", ".en")):
    es = lengua == "es"
    print(f"== {lengua}")
    if trabajo.exists():
        shutil.rmtree(trabajo)
    correr("traspaso.py", "casos", codigo=2)
    correr("traspaso.py", "preparar", *([] if es else ["en"]))
    correr("traspaso.py", "preparar", codigo=2)
    for que in ("criterios", "casos", "nota"):
        rechaza(que, "sin completar")
    correr("revisar.py", "respuestas", codigo=2)
    correr("traspaso.py", "casos", codigo=1)
    correr("traspaso.py", "criterios", codigo=1)

    poner("criterios.txt", CRITERIOS[lengua])
    correr("revisar.py", "criterios")
    assert "->" in correr("traspaso.py", "criterios") and (trabajo / "criterios-vistos.txt").exists()
    for de, a, texto in [("45", "muchos", "tiempo" if es else "time"), ("-> irene", "-> marta", "daño" if es else "damage"),
                         ("→ Tomás" if es else "-> Tomás", "", "cuentas" if es else "accounts")]:
        poner("criterios.txt", cambiar(CRITERIOS[lengua], (de, a)))
        rechaza("criterios", f"{de} por {a}", texto + ":")

    # --- Los casos: la tabla publicada en la solución y otras escrituras.
    solucion = (clase / f"solucion-practica{sufijo}.md").read_text(encoding="utf-8")
    filas = [[c.strip().strip("`") for c in f.strip("|").split("|")] for f in re.findall(r"^\| [A-F] \|.*$", solucion, re.M)]
    assert len(filas) == 6
    casos = "caso,escalar,criterios,a_quien,pausar,motivo\n" + "".join(",".join(f) + "\n" for f in filas)
    e, b, c, d = (next(",".join(f) for f in filas if f[0] == x) for x in "EBCD")

    def con_casos(*pares):
        poner("casos.csv", cambiar(casos, *pares))

    con_casos()
    correr("revisar.py", "casos")
    con_casos((",1,irene,P-74", ",1 4,irene,p-74"))
    correr("revisar.py", "casos")
    for permiso in ("74", "P74", "p 74", "permiso P-74", "permission 74"):
        con_casos((",irene,P-74", ",irene," + permiso))
        correr("revisar.py", "casos")
    con_casos((",1,irene,P-74", ',"1,4",irene,P-74'))
    correr("revisar.py", "casos")
    poner("casos.csv", "\ufeff" + "\n".join(";".join(r.split(",", 5)) for r in casos.splitlines()).replace(";No;;;No;", ";NO;;-;;"))
    correr("revisar.py", "casos")
    (trabajo / "casos.csv").write_bytes(casos.replace("’", "'").encode("cp1252"))
    correr("revisar.py", "casos")
    si, no, caso = ("Sí", "No", "Caso") if es else ("Yes", "No", "Case")
    for pares, donde in [
        ([(c, f"C,{no},,,{no},no leyó ningún archivo")], "C"), ([(b, f"B,{no},,,{no},son catorce fichas nada más")], "B"),
        ([(d, f"D,{si},2,tomas,{no},seis fallos seguidos")], "D"), ([(d, d.replace(",,,", ",,rocio,"))], "D"),
        ([(e, e.replace("P-74", no))], "E"), ([(e, e.replace("P-74", "61"))], "E"), ([(e, e.replace("irene", "tomas"))], "E"), ([(e, e.replace(",1,", ",3,"))], "E"),
        ([(e, e.replace(",1,irene", ",1 2,irene tomas"))], "E"), ([(b, b.replace(f"tomas,{no}", "tomas,P-74"))], "B"),
        ([(e, e.replace(",1,irene", ",1,4,irene"))], "E"), ([(c, ",".join(c.split(",")[:5]) + ",")], "C"), ([(b + "\n", "")], "B")]:
        con_casos(*pares)
        salida = correr("revisar.py", "casos", codigo=1)
        assert salida.count(f"{caso} ") == 1 and f"{caso} {donde}:" in salida, (pares, salida)

    # --- La nota publicada, otras que sirven y otras que no.
    nota = re.search(r"```text\n(\[.*?)\n```", solucion, re.S).group(1) + "\n"
    poner("nota.txt", nota)
    correr("revisar.py", "nota")
    assert "8" in correr("traspaso.py", "cerrar")
    contestar(lengua)
    correr("revisar.py", "respuestas")
    for otra in OTRAS[lengua]:
        contestar(lengua, otra)
        correr("revisar.py", "respuestas")
    for mala in MALAS[lengua]:
        contestar(lengua, mala)
        rechaza("respuestas", mala, f"{mala[0]}: ", "7 de 8" if es else "7 of 8")
    contestar(lengua, (4, "falta" if es else "missing"))
    rechaza("respuestas", "falta", "4: faltaba" if es else "4: it was missing")

    # Lo correcto que no está en la nota se nota. Cada cambio quita un dato y una sola pregunta queda sin respuesta.
    quitar = [("216 archivos distintos", "muchos archivos distintos", 2), ("Se deshace al reanudar P-74.", "", 4),
              ("Se reinicia solo los jueves a las 15:00: es este jueves.", "", 6),
              ("Tomás copia la carpeta temporal", "alguien copia la carpeta temporal", 8)] if es else [
              ("216 different files", "many different files", 2), ("Only he can get in. Rocío calls him", "Rocío calls him", None),
              ("It restarts by itself on Thursdays at 15:00: that's this Thursday.", "", 6),
              ("Tomás copies the temporary folder", "someone copies the temporary folder", 8)]
    for de, a, pregunta in quitar:
        texto = cambiar(nota, (de, a))
        if pregunta == 4:  # Que se reanuda está también en «no tocar» y en un apunte citado.
            texto = re.sub(r"- No reanudar.*\n", "- Irene decide si se avisa a los socios.\n", texto)
        poner("nota.txt", texto)
        contestar(lengua)
        rechaza("respuestas", "cambió la nota y no la cerró", "traspaso.py cerrar", codigo=2)
        correr("traspaso.py", "cerrar")
        if pregunta:
            rechaza("respuestas", de, f"{pregunta}: " + ("la respuesta está bien, pero" if es else "the answer is right, but"))
        else:
            correr("revisar.py", "respuestas")
    # La conclusión falsa del apunte: la nota la pasa como un hecho.
    linea = re.search(r"^- .*flujos\.log.*\n", nota, re.M).group(0)
    falsa = cambiar(nota, (linea, ""))
    falsa = falsa.replace("\n\n[", "\n- No salió nada de agentes según flujos.log (bitacora.txt:9).\n\n[", 1)
    poner("nota.txt", falsa)
    correr("traspaso.py", "cerrar")
    contestar(lengua)
    rechaza("respuestas", "no salió nada", "5: ")

    fecha = "2027-03-11T12:30:00Z"
    for bien in ("2027-03-11 14:00", "2027-03-11T12:00:00Z"):
        poner("nota.txt", cambiar(nota, (fecha, bien)))
        correr("revisar.py", "nota")
    parte = "[revisión]" if es else "[review]"
    for mal, texto in [((fecha, "2027-03-11T15:30:00Z"), parte), ((fecha, "2027-03-11T09:00:00Z"), parte), ((fecha, "mañana"), parte),
                       ((fecha, "2027-03-11T29:00:00Z"), parte), (("permisos.log:8", "permisos.log:80"), "permisos.log:80"),
                       ((": agente.log:15.", "."), "[se sabe]" if es else "[known]"),
                       (("Rocío Vera, ", "El equipo, "), "[responsable]" if es else "[responsible]")]:
        poner("nota.txt", cambiar(nota, mal))
        rechaza("nota", mal, texto)
        correr("traspaso.py", "cerrar", codigo=1)
    poner("nota.txt", cambiar(nota, ("[no tocar]" if es else "[do not touch]", "[ojo]")))
    correr("revisar.py", "nota", codigo=2)
    poner("nota.txt", re.sub(r"(\[(?:próximo paso|next step)\]\n)- .*\n", r"\1", nota))
    rechaza("nota", "sin próximo paso", "[próximo paso]" if es else "[next step]")
    poner("nota.txt", nota)
    correr("traspaso.py", "cerrar")
    contestar(lengua)
    con_casos()
    poner("criterios.txt", CRITERIOS[lengua])
    correr("revisar.py")
    print("  acepta y rechaza lo que corresponde")

    # --- Las salidas publicadas son las que salen.
    vistas = 0
    for md in ("practica", "solucion-practica"):
        texto = (clase / f"{md}{sufijo}.md").read_text(encoding="utf-8")
        for sql in re.findall(r'^ *python3 traspaso\.py consulta "([^"]+)"$', texto, re.M):
            assert " 0 " not in correr("traspaso.py", "consulta", sql).splitlines()[-1]
        for bloque in re.findall(r"```text\n(\$ .*?)\n```", texto, re.S):
            for orden, salida in re.findall(r"^\$ python3 traspaso\.py ([^\n]+)\n(.*?)(?=^\$ |\Z)", bloque + "\n", re.S | re.M):
                args = re.findall(r'"([^"]+)"|(\S+)', orden)
                assert correr("traspaso.py", *[a or b for a, b in args]) == salida.strip(), orden
                vistas += 1
    assert vistas == 3
    correr("traspaso.py", "consulta", "DELETE FROM eventos", codigo=2)
    correr("traspaso.py", "pausar", "9:00", codigo=2)
    print(f"  {vistas} salidas publicadas coinciden")

# --- Los datos: lo que afirman la solución y el error plantado.
def uno(sql):
    return correr("traspaso.py", "consulta", sql).splitlines()[1].split()


assert uno("SELECT COUNT(*) FROM eventos WHERE fuente = 'flujos' AND accion = 'señal' AND equipo = 'agentes'") == ["10"]
assert uno("SELECT COUNT(*) FROM eventos WHERE fuente = 'lecturas' AND accion = 'señal'") == ["12"]
assert uno("SELECT COUNT(*) FROM eventos WHERE repite IS NOT NULL") == ["6"]
assert uno("SELECT COUNT(*) FROM eventos WHERE objeto LIKE '/socios/%' AND hora > '2027-03-10T14:33:42Z' AND actor = 'asistente-catalogo'") == ["0"]
a, b = ((copia / "registros" / f"bitacora{x}.txt").read_text(encoding="utf-8").splitlines() for x in ("", ".en"))
assert [r[:20] for r in a] == [r[:20] for r in b], "los apuntes en los dos idiomas"
