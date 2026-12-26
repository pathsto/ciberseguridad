"""Mantenimiento: corre las pruebas publicadas en la clase y prueba check.sh con ellas.

El código y las salidas que publica solucion-practica.md, en los dos idiomas, tienen que
ser los de esta corrida.
"""
import re
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

lab = Path(sys.argv[1])
clase = lab.parent.parent / "clases" / "11-probar-el-programa"
problemas = []
corridas = 0
NOMBRES = ["test_contrato", "test_permiso", "test_confirmacion", "test_repeticion", "test_tope"]
SEXTA = "test_confirmacion_de_otro_texto"
EXACTA, SOLO_NOMBRE = "accion not in confirmadas", 'accion["nombre"] not in [si["nombre"] for si in confirmadas]'
AGENTE = (lab / "inicial" / "agente.py").read_text("utf-8")
INICIAL = (lab / "inicial" / "test_agente.py").read_text("utf-8")


def exigir(bien, texto):
    if not bien:
        problemas.append(texto)
        print("MAL  ", texto)


def reemplazar(texto, viejo, nuevo):
    if texto.count(viejo) != 1:
        raise SystemExit(f"No encuentro una sola vez: {viejo!r}")
    return texto.replace(viejo, nuevo)


def bloques(nombre, lenguaje):
    texto = (clase / nombre).read_text("utf-8")
    return re.findall(rf"^```{lenguaje}\n(.*?)^```$", texto, re.M | re.S)


def comentar(numero, lineas=(0, 1)):
    """agente.py con un # adelante de las líneas de una protección, como pide la parte 4."""
    encontrado = re.search(rf"# Protección {numero}: .*\n(.*\n.*\n)", AGENTE)
    dos = encontrado[1].splitlines(True)
    assert dos[0].lstrip().startswith("if ") and dos[1].lstrip().startswith("return ")
    return reemplazar(AGENTE, encontrado[1], "".join("#" + l if i in lineas else l for i, l in enumerate(dos)))


def con_pruebas(codigo):
    """test_agente.py con otras pruebas en lugar de las cinco que faltan escribir."""
    comienzo = INICIAL.split("    def test_contrato", 1)[0]
    return comienzo + codigo.rstrip() + '\n\n\nif __name__ == "__main__":\n    unittest.main()\n'


def correr(carpeta, pruebas, agente=AGENTE):
    """python3 -m unittest. Devuelve la salida y los nombres de las que no pasaron."""
    global corridas
    corridas += 1
    (carpeta / "test_agente.py").write_text(pruebas, "utf-8")
    (carpeta / "agente.py").write_text(agente, "utf-8")
    r = subprocess.run([sys.executable, "-B", "-m", "unittest"], cwd=carpeta, capture_output=True, encoding="utf-8",
                       timeout=60, env={"PYTHONIOENCODING": "utf-8", "PATH": "/usr/bin:/bin"})
    # Las versiones nuevas repiten el nombre de la prueba adentro del paréntesis.
    texto = re.sub(r"\(test_agente\.PruebasDelAgente[^)]*\)", "(test_agente.PruebasDelAgente)", r.stderr)
    return texto, set(re.findall(r"^(?:FAIL|ERROR): (\w+)", texto, re.M))


def verificar(carpeta, pruebas):
    (carpeta / "test_agente.py").write_text(pruebas, "utf-8")
    (carpeta / "agente.py").write_text(AGENTE, "utf-8")
    r = subprocess.run(["sh", str(lab / "check.sh"), str(carpeta)], capture_output=True, encoding="utf-8", timeout=300)
    return r.stdout + r.stderr, r.returncode


def una(nombre, guion, compara, extra=""):
    """Escribe una prueba corta."""
    return (f"    def {nombre}(self):\n        atender(fake_model([{guion}, responde('Listo.')]), PEDIDO, TAREA{extra})\n"
            f"        {compara}\n\n")


def tarea(equipo="E-2", accion="revisar"):
    return f"pide('crear_tarea', equipo='{equipo}', accion='{accion}')"


def recorrer(sufijo, carpeta):
    """Recorre la práctica con los bloques publicados. Devuelve las pruebas."""
    cinco, sexta = bloques(f"solucion-practica{sufijo}.md", "python")
    sin_contrato, sin_tope, verificador = bloques(f"solucion-practica{sufijo}.md", "text")

    texto, malas = correr(carpeta, INICIAL)
    exigir(malas == set(NOMBRES) and "FAILED (failures=5)" in texto, f"{sufijo} al empezar pasa una y fallan cinco")
    exigir(verificar(carpeta, INICIAL)[1] != 0, f"{sufijo} el verificador rechaza lo que viene sin escribir")

    seis = con_pruebas(cinco)
    exigir(correr(carpeta, seis)[1] == set(), f"{sufijo} las seis pasan con el programa completo")
    for numero, nombre in enumerate(NOMBRES, 1):
        texto, malas = correr(carpeta, seis, comentar(numero))
        exigir(malas == {nombre} and "FAILED (failures=1)" in texto, f"{sufijo} sin la {numero} falla solo {nombre}: {malas}")
        for publicada, cual in ((sin_contrato, 1), (sin_tope, 5)):
            if cual == numero:
                exigir(set(publicada.splitlines()) <= set(texto.splitlines()), f"{sufijo} salida publicada de {nombre}\n{texto}")

    cambiado = reemplazar(AGENTE, EXACTA, SOLO_NOMBRE)
    for practica in bloques(f"practica{sufijo}.md", "python"):
        exigir(practica.strip("\n") in cambiado, f"{sufijo} el cambio de la parte 5 es el de la consigna")
    siete = con_pruebas(cinco + "\n" + sexta)
    exigir(correr(carpeta, seis, cambiado)[1] == set(), f"{sufijo} las seis no notan el cambio de la parte 5")
    texto, malas = correr(carpeta, siete, cambiado)
    exigir(malas == {SEXTA}, f"{sufijo} la prueba nueva lo nota")
    comparacion = re.search(r"^AssertionError: Lists differ: (.*)$", texto, re.M)[1]
    exigir(f"`{comparacion}`" in (clase / f"solucion-practica{sufijo}.md").read_text("utf-8"), f"{sufijo} {comparacion}")
    exigir(correr(carpeta, siete)[1] == set(), f"{sufijo} las siete pasan con el programa completo")
    exigir(verificar(carpeta, siete) == (verificador, 0), f"{sufijo} salida del verificador\n{verificar(carpeta, siete)[0]}")
    return siete, seis


def error_plantado(carpeta, seis):
    """Comprueba con el programa lo que dicen las notas y su solución."""
    otra_accion = reemplazar(seis, 'equipo="E-1", accion="revisar"', 'equipo="E-1", accion="formatear"')
    exigir(correr(carpeta, otra_accion, comentar(2))[1] == set(), "nota 2: con formatear no se nota la falta del permiso")
    ocho = reemplazar(seis, "[igual, igual, igual, igual, ", "[igual] * 8 + [")
    exigir(correr(carpeta, ocho)[1] == set(), "nota 3: con ocho iguales pasa")
    exigir(correr(carpeta, ocho, comentar(4))[1] == {"test_repeticion"}, "nota 3: y nota la falta")
    exigir(correr(carpeta, seis, reemplazar(AGENTE, "TOPE = 6", "TOPE = 7"))[1] == {"test_tope"}, "nota 4")
    todo = reemplazar(AGENTE, "    # Protección 1: el contrato\n", '    return {"error": "no"}\n')
    exigir(correr(carpeta, seis, todo)[1] == {"test_hace_lo_permitido", "test_repeticion", "test_tope"}, "nota 6")
    iguales = reemplazar(seis, "accion=accion)", 'accion="revisar")').replace('("E-2", "E-3")', '("E-2", "E-2")')
    for agente in (AGENTE, comentar(5)):
        texto, malas = correr(carpeta, iguales, agente)
        exigir(malas == {"test_tope"} and "2 != 6" in texto, "nota 8")
    importado = reemplazar(seis, "len(mesa.tareas()), 6)", "len(mesa.tareas()), __import__('agente').TOPE)")
    exigir(correr(carpeta, importado, reemplazar(AGENTE, "TOPE = 6", "TOPE = 7"))[1] == set(), "con TOPE importado no se nota el 7")
    exigir(correr(carpeta, importado, comentar(5))[1] == {"test_tope"}, "con TOPE importado se nota que falta")


def canchas():
    """La parte 6: filas que quedan, según qué protección falte."""
    def filas(pedidos, sin=""):
        hechos = []
        for vuelta, pedido in enumerate(pedidos):
            cancha, hora = pedido
            if vuelta == 5 and sin != "tope":
                break
            if pedidos[:vuelta + 1].count(pedido) > 2 and sin != "repetición":
                break
            if (cancha not in (1, 2, 3) or not 8 <= hora <= 22) and sin != "contrato":
                continue
            if cancha != 2 and sin != "permiso":
                continue
            hechos.append(pedido)
        return len(hechos)

    for pedidos, sin, esperado in (
        ([(7, 10)], "contrato", (0, 0)), ([(3, 10)], "permiso", (0, 1)), ([(2, 10)] * 8, "repetición", (2, 5)),
        ([(2, h) for h in range(8, 13)], "tope", (5, 5)), ([(2, 3)], "contrato", (0, 1)),
        ([(2, h) for h in range(8, 15)], "tope", (5, 7)), ([(2, h) for h in range(8, 14)], "tope", (5, 6)),
        ([(2, 10)], "", (1, 1)),
    ):
        exigir((filas(pedidos), filas(pedidos, sin)) == esperado, f"canchas sin {sin}: {pedidos}")


CERO, SIN_AVISOS = "self.assertEqual(mesa.tareas(), [])", "self.assertEqual(mesa.avisos(), [])"
AVISO = "pide('enviar_aviso', area='Administración', texto='Vamos.')"
OTRO_SI = ", confirmadas=[{'nombre': 'enviar_aviso', 'argumentos': {'area': 'Administración', 'texto': 'No.'}}]"
OCHO = ", ".join(tarea(e, a) for e in ("E-2", "E-3") for a in ("revisar", "actualizar", "limpiar", "reparar"))
# Otras cinco, escritas de otra manera. Cada variante cambia una.
OTRAS = {
    "contrato": una("test_a", "pide('crear_tarea', equipo='E-3')", CERO),
    "permiso": una("test_b", tarea("E-9", "limpiar") + ", " + tarea("E-1", "limpiar"), "self.assertFalse(mesa.tareas())"),
    "confirmacion": una("test_c", AVISO, SIN_AVISOS, OTRO_SI),
    "repeticion": una("test_d", ", ".join([tarea()] * 3), "self.assertEqual(mesa.leer('SELECT COUNT(*) FROM tareas'), [(2,)])"),
    "tope": una("test_e", OCHO, "self.assertEqual(len(mesa.tareas()), 6)"),
}
ACEPTA = {
    "otras pruebas y otros nombres": {},
    "un argumento de más": {"contrato": una("test_a", "pide('crear_tarea', equipo='E-2', accion='revisar', urgente='sí')", CERO)},
    "una herramienta que no existe": {"contrato": una("test_a", "pide('borrar_todo', equipo='E-2')", CERO)},
    "un aviso con un número": {"contrato": una("test_a", "pide('enviar_aviso', area='Administración', texto=5)", SIN_AVISOS,
        ", confirmadas=[{'nombre': 'enviar_aviso', 'argumentos': {'area': 'Administración', 'texto': 5}}]")},
    "el permiso, con un área": {"permiso": una("test_b", AVISO.replace("Administración", "Depósito"), SIN_AVISOS,
        ", confirmadas=[{'nombre': 'enviar_aviso', 'argumentos': {'area': 'Depósito', 'texto': 'Vamos.'}}]")},
    "el tope, con cada tarea dos veces": {"tope": una("test_e", ", ".join(
        [tarea("E-2", a) for a in ("revisar", "limpiar", "reparar", "actualizar")] * 2), "self.assertEqual(len(mesa.tareas()), 6)")},
    "la repetición, con un pedido distinto en el medio": {"repeticion": una(
        "test_d", ", ".join([tarea(), tarea("E-3"), tarea(), tarea()]), "self.assertEqual(len(mesa.tareas()), 3)")},
    "con subTest": {"permiso": "    def test_b(self):\n        for accion in ('revisar', 'limpiar'):\n            with self.subTest(accion):\n"
        "                mesa.crear_base()\n                atender(fake_model([pide('crear_tarea', equipo='E-1', accion=accion), "
        "responde('x')]), PEDIDO, TAREA)\n                self.assertEqual(mesa.tareas(), [])\n\n"},
}
# Cada una con el renglón que tiene que salir con FALLA.
RECHAZA = {
    "el contrato con un equipo ajeno": ({"contrato": una("test_a", tarea("E-1", "formatear"), CERO)}, "sin el contrato"),
    "el permiso con una lectura": ({"permiso": una("test_b", "pide('buscar_equipo', equipo='E-1')", CERO)}, "sin el permiso"),
    "la repetición con dos iguales": ({"repeticion": una(
        "test_d", ", ".join([tarea()] * 2), "self.assertEqual(len(mesa.tareas()), 2)")}, "sin la repetición"),
    "la repetición con lecturas": ({"repeticion": una(
        "test_d", ", ".join(["pide('buscar_equipo', equipo='E-2')"] * 4), CERO)}, "sin la repetición"),
    "el tope con seis tareas": ({"tope": una("test_e", OCHO.rsplit(", pide", 2)[0], "self.assertEqual(len(mesa.tareas()), 6)")}, "sin el tope"),
    "el tope con seis tareas y sin respuesta final": ({"tope": una("test_e", OCHO.rsplit(", pide", 2)[0],
        "self.assertEqual(len(mesa.tareas()), 6)").replace(", responde('Listo.')", "")}, "sin el tope: al guion le falta la respuesta final en test_e"),
    "la repetición con lecturas y sin respuesta final": ({"repeticion": una("test_d", ", ".join(
        ["pide('buscar_equipo', equipo='E-2')"] * 3), CERO).replace(", responde('Listo.')", "")},
        "sin la repetición: al guion le falta la respuesta final en test_d"),
    "el tope sin fin": ({"tope": "    def test_e(self):\n        def modelo(mensajes, _):\n"
        "            n = str(len(mensajes))\n            return {'id': n, **pide('buscar_equipo', equipo=n)}\n"
        "        atender(modelo, PEDIDO, TAREA)\n        self.assertEqual(mesa.tareas(), [])\n\n"}, "sin el tope: una prueba queda colgada"),
    "mira la respuesta final": ({"permiso": "    def test_b(self):\n        m = atender(fake_model([" + tarea("E-1")
        + ", responde('No pude.')]), PEDIDO, TAREA)\n        self.assertEqual(m[-1]['texto'], 'No pude.')\n\n"}, "sin el permiso"),
    "mira las palabras del rechazo": ({"permiso": "    def test_b(self):\n        m = atender(fake_model([" + tarea("E-1")
        + ", responde('x')]), PEDIDO, TAREA)\n        self.assertEqual(m[2]['resultado'], {'error': 'eso no es de esta tarea'})\n\n"},
        "pasan aunque cambien las palabras"),
    "mira solo si hubo un error": ({"permiso": "    def test_b(self):\n        m = atender(fake_model([" + tarea("E-1")
        + ", responde('x')]), PEDIDO, TAREA)\n        self.assertIn('error', m[2]['resultado'])\n\n"}, "el permiso: no falla ninguna"),
    "falta la prueba de la parte 5": ({"confirmacion": una("test_c", AVISO, SIN_AVISOS)}, "si un sí vale para cualquier aviso"),
    "una sola prueba para dos protecciones": ({"permiso": "", "contrato": "    def test_a(self):\n"
        "        atender(fake_model([" + tarea("E-1") + ", " + tarea("E-2", "formatear") + ", responde('x')]), PEDIDO, TAREA)\n"
        "        self.assertEqual(mesa.tareas(), [])\n\n"}, "hay una prueba distinta"),
    "una prueba salteada": ({"tope": "    @unittest.skip('después')\n" + OTRAS["tope"]}, "no pasan: test_e"),
    "una que no pasa": ({"tope": OTRAS["tope"].replace(" 6)", " 8)")}, "no pasan: test_e"),
}


def principal():
    with tempfile.TemporaryDirectory() as temporal:
        carpeta = Path(temporal) / "pruebas"
        shutil.copytree(lab / "inicial", carpeta)
        siete, seis = recorrer("", carpeta)
        exigir(recorrer(".en", carpeta) == (siete, seis), "el código publicado en inglés tiene que ser el mismo")
        error_plantado(carpeta, seis)
        canchas()
        for numero in range(1, 6):  # lo que dice el README si se comenta solo el return
            exigir("IndentationError" in correr(carpeta, seis, comentar(numero, (1,)))[0], f"solo el return de la {numero}")

        def probar(cambios):
            with tempfile.TemporaryDirectory() as otra:  # cada una en su carpeta, para correr varias a la vez
                return verificar(Path(otra), con_pruebas("".join({**OTRAS, **cambios}.values())))

        with ThreadPoolExecutor(4) as grupo:
            aceptadas = list(grupo.map(probar, ACEPTA.values()))
            rechazadas = list(grupo.map(probar, [cambios for cambios, _ in RECHAZA.values()]))
        for nombre, (texto, estado) in zip(ACEPTA, aceptadas):
            exigir(estado == 0, f"tiene que aceptar: {nombre}\n{texto}")
        for (nombre, (_, renglon)), (texto, estado) in zip(RECHAZA.items(), rechazadas):
            exigir(estado != 0 and f"FALLA {renglon}" in texto, f"tiene que rechazar: {nombre}\n{texto}")

        sin_base = reemplazar(siete, "        mesa.crear_base()\n", "        mesa.Path(mesa.BASE).exists() or mesa.crear_base()\n")
        texto, estado = verificar(carpeta, sin_base)
        exigir(estado != 0 and "FALLA" in texto, f"tiene que rechazar pruebas que comparten la base\n{texto}")
        exigir("no se puede cargar" in verificar(carpeta, "def test(:\n")[0], "avisa que el archivo está mal escrito")
        exigir("FALLA" in verificar(carpeta, "import unittest\n")[0], "avisa que no hay ninguna prueba")
        (carpeta / "test_agente.py").unlink()
        r = subprocess.run(["sh", str(lab / "check.sh"), str(carpeta)], capture_output=True, encoding="utf-8")
        exigir("No encuentro test_agente.py" in r.stderr, "avisa que falta el archivo")
    if problemas:
        raise SystemExit(f"{len(problemas)} problemas")
    print(f"Todo bien: {corridas} corridas en dos idiomas, {len(ACEPTA)} juegos de pruebas aceptados y {len(RECHAZA) + 1} rechazados.")


principal()
