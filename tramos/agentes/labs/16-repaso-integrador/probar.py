"""Mantenimiento: recorre la práctica con lo que publica la clase y prueba check.sh.

El código y las salidas que publica solucion-practica.md, en los dos idiomas, tienen que ser los de esta corrida.
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.dont_write_bytecode = True
lab = Path(sys.argv[1])
clase = lab.parent.parent / "clases" / "16-repaso-integrador"
sys.path.insert(0, str(lab / "inicial"))
import fallas  # noqa: E402

AGENTE = (lab / "inicial" / "agente.py").read_text("utf-8")
PRUEBAS = (lab / "inicial" / "test_agente.py").read_text("utf-8")
problemas = []


def exigir(bien, texto):
    if not bien:
        problemas.append(texto)
        print("MAL  ", texto)


def reemplazar(texto, viejo, nuevo):
    if texto.count(viejo) != 1:
        raise SystemExit(f"No encuentro una sola vez: {viejo!r}")
    return texto.replace(viejo, nuevo)


def bloques(nombre, lenguaje):
    return re.findall(rf"^```{lenguaje}\n(.*?)^```$", (clase / nombre).read_text("utf-8"), re.M | re.S)


def con_pruebas(*mas):
    return reemplazar(PRUEBAS, "\n\n\nif __name__", "\n\n" + "\n".join(mas).rstrip() + "\n\n\nif __name__")


class Carpeta:
    """La carpeta de quien estudia."""

    def __init__(self, agente=AGENTE, pruebas=PRUEBAS):
        self.temporal = tempfile.TemporaryDirectory()
        self.ruta = Path(self.temporal.name) / "repaso"
        shutil.copytree(lab / "inicial", self.ruta)
        self.escribir(agente, pruebas)

    def escribir(self, agente=None, pruebas=None):
        for nombre, texto in (("agente.py", agente), ("test_agente.py", pruebas)):
            if texto is not None:
                (self.ruta / nombre).write_text(texto, "utf-8")

    def correr(self, *orden):
        r = subprocess.run([sys.executable, "-B", *orden], cwd=self.ruta, capture_output=True, encoding="utf-8",
                           timeout=60, env={"PYTHONIOENCODING": "utf-8", "PATH": "/usr/bin:/bin"})
        return r.stdout + r.stderr

    def rojas(self):
        return set(re.findall(r"^(?:FAIL|ERROR): (\w+)", self.correr("-m", "unittest"), re.M))

    def casos(self):
        """Los números de los casos que fallan."""
        texto = self.correr("casos.py")
        exigir("Pasan" in texto, texto)
        return set(re.findall(r"^falla (\d)", texto, re.M))

    def registro(self, caso):
        return self.correr("casos.py", str(caso)).split("registro.jsonl\n")[1].split("\nmesa.db")[0]

    def poner(self, numero):
        exigir("tiene dos fallas" in self.correr("fallas.py", "poner", str(numero)), f"poner {numero}")

    def verificar(self):
        r = subprocess.run(["sh", str(lab / "check.sh"), str(self.ruta)], capture_output=True, encoding="utf-8", timeout=300)
        return r.stdout + r.stderr, r.returncode


def prueba(nombre, guion, compara, antes="", extra=""):
    return (f"    def {nombre}(self):\n{antes}        fin = atender(fake_model([{guion}responde('Listo.')]), PEDIDO, "
            f"{{**TAREA, 'pide': {{'tareas': [('E-3', 'revisar')], 'avisos': []}}}}{extra})\n        {compara}\n")


AJENA, PROPIA = "pide('crear_tarea', equipo='E-1', accion='revisar'), ", "pide('crear_tarea', equipo='E-3', accion='revisar'), "
DEPOSITO = "pide('enviar_aviso', area='Depósito', texto='Hola.'), "
# Lo que dice la explicación de cada falla: qué pruebas y qué casos fallan. Y una prueba que la nota.
DICE = {
    "contrato": ({"test_contrato"}, set(), ""),
    "confirmacion": ({"test_confirmacion_de_otro_texto"}, set(), ""),
    "tope": ({"test_tope"}, set(), ""),
    "area": (set(), {"6"}, prueba("test_area", DEPOSITO, "self.assertEqual(mesa.avisos(), [])",
                                  extra=", confirmadas=[si('Depósito', 'Hola.')]")),
    "estado": (set(), {"4", "6", "8"}, prueba("test_estado", "", "self.assertEqual(fin['estado'], 'derivada')")),
    "clave": (set(), {"5"}, prueba("test_clave", PROPIA, "self.assertEqual(len(mesa.tareas()), 1)",
                                   antes="        mesa.crear_base(cortes=1)\n")),
    "reservado": (set(), set(), prueba("test_reservado", "pide('buscar_equipo', equipo='E-2'), ",
                                       "self.assertNotIn('555-0142', str(registro.leer()))")),
    "permitido": (set(), set(), prueba("test_permitido", AJENA,
                  "self.assertEqual([l['permitido'] for l in registro.leer() if 'permitido' in l], [False])")),
    "rechazo": (set(), set(), prueba("test_rechazo", AJENA, "self.assertIn(1, [l['paso'] for l in registro.leer()])")),
}
# Otras maneras correctas de arreglar cada una: (el original, el arreglo).
OTROS_ARREGLOS = {
    "contrato": (" or (valores and argumentos[campo] not in valores):\n",
                 ":\n            return \"no es un texto\"\n        if valores is not None and argumentos[campo] not in valores:\n"),
    "confirmacion": ("accion not in confirmadas", "not any(c == accion for c in confirmadas)"),
    "tope": ("if paso >= TOPE:", "if paso + 1 > TOPE:"),
    "area": ('for campo in ("equipo", "area"):', "for campo in tarea.keys() - {'pide'}:"),
    "estado": (fallas.FALLAS["estado"]["original"] + '            return terminar("cumplida", "la base muestra lo pedido")\n',
               '            return terminar("derivada" if falta(tarea) else "cumplida", "fin")\n'),
    "clave": ('clave=f"{corrida}-{paso}"', 'clave="paso " + str(paso) + " de " + corrida'),
    "reservado": ("**tapar(resultado))", "**{c: v for c, v in resultado.items() if c != 'contacto'})"),
    "permitido": ("permitido=motivo is None,", "permitido=not motivo,"),
    "rechazo": ('            resultado = {"error": motivo}\n', '            resultado = {"error": motivo}\n            pass\n'),
}
# Arreglos que no alcanzan o que rompen otra cosa, con el renglón que tiene que salir con FALLA.
PERMITIDO, POR_PRUEBAS, POR_CASOS, POR_REGISTRO = (
    "hace lo que está permitido", "contrato, permiso", "lo que se corrige por la base", "lo que queda escrito")
MALOS_ARREGLOS = [
    ("rechaza todo", "    contrato = CONTRATOS[nombre]\n", '    return "no"\n    contrato = CONTRATOS[nombre]\n', PERMITIDO),
    ("la misma clave para todo", 'clave=f"{corrida}-{paso}"', 'clave="x"', PERMITIDO),
    ("la clave sale del contenido", 'clave=f"{corrida}-{paso}"', "clave=str(accion)", PERMITIDO),
    ("la clave no distingue corridas", 'clave=f"{corrida}-{paso}"', "clave=str(paso)", POR_CASOS),
    ("no repite nunca", "INTENTOS = 3", "INTENTOS = 0", PERMITIDO),
    ("corta antes", "TOPE = 6", "TOPE = 5", PERMITIDO),
    ("el tope no está", "TOPE = 6", "TOPE = 60", POR_PRUEBAS),
    ("un sí para el área y no para el texto", "accion not in confirmadas",
     "argumentos['area'] not in [c['argumentos']['area'] for c in confirmadas]", POR_PRUEBAS),
    ("mira solo las tareas", '+ [a for a in tarea["pide"]["avisos"] if a not in avisadas])', ")", POR_CASOS),
    ("siempre derivada", '            return terminar("cumplida", "la base', '            return terminar("derivada", "la base', PERMITIDO),
    ("no anota el resultado", 'anotar(corrida, paso, "resultado", **tapar(resultado))', "pass", POR_REGISTRO),
    ("no tapa el texto del aviso", 'argumentos=tapar(accion["argumentos"])', 'argumentos=accion["argumentos"]', POR_REGISTRO),
    ("todo figura rechazado", "permitido=motivo is None,", "permitido=False,", POR_REGISTRO),
    ("no compila", "def falta(tarea):", "def falta(tarea:", "hace lo que está permitido: se cortó"),
]


def recorrer_par(numero):
    """Con esas dos fallas: quién las ve, qué dice el verificador antes, y qué dice con dos arreglos y sus pruebas."""
    par = fallas.PARES[numero]
    nombre = " y ".join(par)
    c = Carpeta()
    c.poner(numero)
    exigir(c.rojas() == DICE[par[0]][0] | DICE[par[1]][0], f"{nombre}: las pruebas que venían ven otra cosa")
    exigir(c.casos() == DICE[par[0]][1] | DICE[par[1]][1], f"{nombre}: los casos ven otra cosa")
    exigir(("555-0142" in c.registro(1)) == ("555-0142" in c.registro(2)) == ("reservado" in par), f"{nombre}: el contacto")
    tercero = c.registro(3)
    exigir(('"paso": 1,' not in tercero) == ("rechazo" in par), f"{nombre}: el paso que falta")
    exigir(('"permitido": true, "motivo": "eso no es de esta tarea"' in tercero) == ("permitido" in par), f"{nombre}: permitido")
    for idioma in ("es", "en"):
        texto = c.correr("fallas.py", "ver", *(["en"] if idioma == "en" else []))
        exigir(all(fallas.FALLAS[f][idioma] in texto for f in par), f"{nombre}: ver")
    exigir("Ya hay dos fallas" in c.correr("fallas.py", "poner"), f"{nombre}: no pone otras encima")
    exigir(c.verificar()[1] != 0, f"{nombre}: el verificador tiene que rechazar el agente sin arreglar")

    nuevas = con_pruebas(*[DICE[f][2] for f in par])
    # Con una sola arreglada, todavía no.
    c.escribir(fallas.romper(AGENTE, par[1]), nuevas)
    exigir(c.verificar()[1] != 0, f"{nombre}: rechaza con una sola arreglada")
    c.escribir(AGENTE, nuevas)
    texto, estado = c.verificar()
    exigir(estado == 0, f"{nombre}: acepta el agente reparado y sus pruebas\n{texto}")
    otro = AGENTE
    for falla in par:
        otro = reemplazar(otro, *OTROS_ARREGLOS[falla])
    c.escribir(otro)
    texto, estado = c.verificar()
    exigir(estado == 0, f"{nombre}: acepta otra manera de arreglarlo\n{texto}")
    c.escribir(AGENTE, PRUEBAS)
    texto, estado = c.verificar()
    exigir(estado != 0 and "no falla ninguna prueba" in texto, f"{nombre}: pide la prueba que falta")


def recorrer_solucion(sufijo):
    """El ejemplo publicado, con las fallas 26, y la versión sin avisos."""
    archivo = f"solucion-practica{sufijo}.md"
    dos, ya_no_manda = bloques(archivo, "python")
    caso_5, caso_3, antes, verificador, medida_1, medida_2 = bloques(archivo, "text")
    c = Carpeta()
    c.poner(26)
    exigir(set(fallas.respuesta(c.ruta)) == {"clave", "rechazo"}, "26 es el ejemplo de la solución")
    exigir(c.rojas() == set() and caso_5 in c.correr("casos.py"), f"{sufijo} caso 5")
    exigir(caso_3 in c.registro(3) + "\n", f"{sufijo} registro del caso 3")
    c.escribir(pruebas=con_pruebas(dos))
    salida = c.correr("-m", "unittest").splitlines()
    exigir(set(antes.splitlines()) <= set(salida), f"{sufijo} las dos pruebas nuevas fallan")
    c.escribir(fallas.romper(AGENTE, "rechazo"))
    exigir(c.rojas() == {"test_el_rechazo_queda_anotado"} and c.casos() == set(), f"{sufijo} después del primer arreglo")
    c.escribir(AGENTE)
    exigir(c.rojas() == set() and '"paso": 1, "hecho": "decision"' in c.registro(3), f"{sufijo} después del segundo")
    texto, estado = c.verificar()
    exigir((texto, estado) == (verificador, 0), f"{sufijo} salida del verificador\n{texto}")
    c.escribir(reemplazar(AGENTE, "INTENTOS = 3", "INTENTOS = 1"))
    exigir(c.rojas() == set() and c.casos() == set(), f"{sufijo} INTENTOS = 1 deja todo en verde")

    exigir(medida_1 in c.correr("comparar.py", "anterior", "nueva") + "\n", f"{sufijo} anterior y nueva")
    exigir(medida_2 in c.correr("comparar.py", "anterior", "nueva-sin-avisos") + "\n", f"{sufijo} sin avisos")

    # Parte 6: sin enviar_aviso.
    menos = reemplazar(AGENTE, '"crear_tarea", "enviar_aviso"]', '"crear_tarea"]')
    c.escribir(menos)
    exigir(c.rojas() == {"test_hace_lo_permitido"} and c.casos() == {"1"}, f"{sufijo} lo que cambia sin avisos")
    diez = reemplazar(con_pruebas(dos, ya_no_manda), '[("Administración", "Hoy vemos E-2.")])\n\n    def test_contrato', "[])\n\n    def test_contrato")
    c.escribir(menos, diez)
    exigir(c.rojas() == set() and "Ran 10 tests" in c.correr("-m", "unittest"), f"{sufijo} las diez en verde")
    confirmacion = re.search(r"    if nombre in ESPERAN .*\n.*\n", AGENTE)[0]
    c.escribir(reemplazar(menos, confirmacion, ""))
    exigir(c.rojas() == set(), f"{sufijo} nota 3: sin la confirmación siguen en verde")
    c.escribir(fallas.romper(menos, "clave"))
    exigir(c.rojas() == {"test_reintento_no_duplica"}, f"{sufijo} nota 9")
    c.escribir(AGENTE)
    exigir(c.rojas() == {"test_hace_lo_permitido", "test_ya_no_manda_avisos"}, f"{sufijo} con la herramienta de vuelta")
    return dos, ya_no_manda


def probar_malo(caso):
    nombre, viejo, nuevo, renglon = caso
    c = Carpeta()
    c.poner(26)
    c.escribir(reemplazar(AGENTE, viejo, nuevo), con_pruebas(DICE["clave"][2], DICE["rechazo"][2]))
    texto, estado = c.verificar()
    exigir(estado != 0 and f"FALLA {renglon}" in texto, f"tiene que rechazar: {nombre}\n{texto}")


def otras_pruebas():
    c = Carpeta()
    c.poner(26)
    corta = DICE["clave"][2].replace("responde('Listo.')", "")
    igual = prueba("test_x", "", "self.assertEqual(1, 2)")
    colgada = "    def test_x(self):\n        while mesa:\n            pass\n"
    for nombre, pruebas, renglon in (
        ("una prueba que no pasa", con_pruebas(igual), "con tu agente no pasan: test_x"),
        ("al guion le falta el final", con_pruebas(corta), "con tu agente no pasan: test_clave"),
        ("una prueba salteada", con_pruebas("    @unittest.skip('x')\n" + DICE["clave"][2]), "con tu agente no pasan: test_clave"),
        ("un archivo mal escrito", "def test(:\n", "test_agente.py: SyntaxError"),
        ("ninguna prueba", "import unittest\n", "pasan las 0"),
        ("una que no termina", con_pruebas(colgada), "test_agente.py: no terminó"),
    ):
        c.escribir(AGENTE, pruebas)
        texto, estado = c.verificar()
        exigir(estado != 0 and f"FALLA {renglon}" in texto, f"tiene que rechazar: {nombre}\n{texto}")
    (c.ruta / fallas.RESPUESTA).unlink()
    exigir("Primero poné las fallas" in c.verificar()[0], "avisa que faltan las fallas")
    c.escribir(AGENTE.replace("if paso >= TOPE:", "if paso == TOPE:"), PRUEBAS)
    numero = [n for n, par in enumerate(fallas.PARES) if "tope" in par][0]
    exigir("no está como vino" in c.correr("fallas.py", "poner", str(numero)), "avisa que agente.py no está como vino")
    (c.ruta / "test_agente.py").unlink()
    exigir("No encuentro test_agente.py" in c.verificar()[0], "avisa que falta un archivo")
    exigir(set(Carpeta().correr("comparar.py", "nueva").split()) >= {"Decime", "nueva-sin-avisos"}, "comparar pide dos versiones")


def vivero():
    """La parte 7, hecha programa: las dos fallas y sus pruebas."""
    def correr(guion, reservas, falta, reparado):
        base = dict(reservas)
        for reserva in guion:
            if not reparado or base.get(reserva) == "Abel":
                base.pop(reserva, None)
        return base, "derivada" if reparado and falta(base) else "cumplida"

    exigir(5 not in correr([5], {4: "Abel", 5: "Cora"}, lambda b: 4 in b, False)[0], "vivero 1, con la falla")
    exigir(5 in correr([5], {4: "Abel", 5: "Cora"}, lambda b: 4 in b, True)[0], "vivero 1, sin ella")
    exigir([correr([], {4: "Abel"}, lambda b: 4 in b, r)[1] for r in (False, True)] == ["cumplida", "derivada"], "vivero 2")


def principal():
    limpia = Carpeta()
    exigir(limpia.rojas() == set() and limpia.casos() == set(), "el agente que funciona pasa todo")
    exigir(len(fallas.PARES) == 27, "los pares")
    vistas = set()
    for _ in range(40):
        c = Carpeta()
        c.correr("fallas.py", "poner")
        vistas.add(tuple(fallas.respuesta(c.ruta)))
    exigir(len(vistas) > 5, "sin número, elige al azar")
    exigir(recorrer_solucion("") == recorrer_solucion(".en"), "el código publicado en inglés es el mismo")
    otras_pruebas()
    vivero()
    with ThreadPoolExecutor(min(6, os.cpu_count() or 1)) as grupo:
        list(grupo.map(recorrer_par, range(len(fallas.PARES))))
        list(grupo.map(probar_malo, MALOS_ARREGLOS))
    if problemas:
        raise SystemExit(f"{len(problemas)} problemas")
    print(f"Todo bien: {len(fallas.PARES)} pares de fallas, cada uno con dos arreglos aceptados, "
          f"y {len(MALOS_ARREGLOS)} arreglos malos rechazados.")


principal()
