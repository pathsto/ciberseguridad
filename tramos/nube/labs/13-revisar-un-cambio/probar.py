"""Para quien mantiene la clase: resuelve la práctica y prueba el verificador. No lo abras antes de terminar.

Trabaja en una carpeta temporal y la borra al salir. No usa red.
"""
import copy
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

LAB = pathlib.Path(__file__).resolve().parent
CLASE = LAB.parents[1] / "clases/13-revisar-un-cambio"
ENTORNO = {**os.environ, "PYTHONIOENCODING": "utf-8", "PYTHON": sys.executable}


def texto(ruta):
    return (LAB / ruta).read_text(encoding="utf-8")


REGLAS = texto("solucion/reglas.py")
RESPUESTAS = json.loads(texto("solucion/respuestas.json"))
PRUEBAS = json.loads(texto("solucion/mis_pruebas.json"))


def correr(carpeta, *orden):
    hecho = subprocess.run(orden, cwd=carpeta, env=ENTORNO, capture_output=True, encoding="utf-8", timeout=60)
    assert "Traceback" not in hecho.stderr, hecho.stderr
    return hecho.returncode, hecho.stdout + hecho.stderr


def programa(carpeta, *orden):
    codigo, salida = correr(carpeta, sys.executable, "-B", *orden)
    assert codigo == 0, salida
    return salida.strip()


def cambiar(original, *pares):
    for viejo, nuevo in pares:
        assert viejo in original, f"no está: {viejo}"
        original = original.replace(viejo, nuevo)
    return original


def con(**cambios):
    """respuestas.json con otros valores. La clave es plan__campo o estado__campo; el plan, por su número."""
    datos = copy.deepcopy(RESPUESTAS)
    for clave, valor in cambios.items():
        donde, campo = clave.split("__")
        if donde == "estado":
            datos["estado"][campo] = valor
        else:
            datos["planes"][next(p for p in datos["planes"] if p[0] == donde[1])][campo] = valor
    return json.dumps(datos, ensure_ascii=False)


def casos(quitar=(), sumar=(), **campos):
    """mis_pruebas.json sin algunos casos, con otros, o con un campo cambiado: c4__espero cambia el caso 4."""
    datos = copy.deepcopy(PRUEBAS)
    for clave, valor in campos.items():
        numero, campo = clave[1:].split("__")
        datos[int(numero) - 1][campo] = valor
    return json.dumps([uno for n, uno in enumerate(datos, 1) if n not in quitar] + list(sumar), ensure_ascii=False)


REGLAS_CORTAS = '''from leer import FRENA, NO_SE_SABE, PASA, acciones, queda, valor

def almacenamiento(cambio, excepciones):
    if not queda(cambio, "nube_deposito") or valor(cambio, "publico") is False:
        return PASA
    if NO_SE_SABE in (valor(cambio, "publico"), valor(cambio, "nombre")):
        return NO_SE_SABE
    return PASA if valor(cambio, "nombre") in [e["deposito"] for e in excepciones["publicos"]] else FRENA

def puerto(cambio):
    if not queda(cambio, "nube_regla_entrada"):
        return PASA
    a, b, origen = (valor(cambio, campo) for campo in ("puerto_desde", "puerto_hasta", "origen"))
    if NO_SE_SABE in (a, b, origen):
        return NO_SE_SABE
    abierto = origen == "0.0.0.0/0" or origen == "::/0"
    return FRENA if abierto and (22 in range(a, b + 1) or 3389 in range(a, b + 1)) else PASA

def comodin(cambio):
    if not queda(cambio, "nube_politica"):
        return PASA
    que, donde = valor(cambio, "acciones"), valor(cambio, "sobre")
    if que != NO_SE_SABE and any("*" in a for a in que) or donde != NO_SE_SABE and any("*" in d.split("/")[0] for d in donde):
        return FRENA
    return NO_SE_SABE if NO_SE_SABE in (que, donde) else PASA

def borrado(cambio):
    datos = cambio["type"] == "nube_base" or cambio["type"] == "nube_deposito"
    return FRENA if datos and acciones(cambio) in (["delete"], ["delete", "create"], ["create", "delete"]) else PASA

def decidir(resultados):
    for uno in (FRENA, NO_SE_SABE):
        if uno in resultados:
            return uno
    return PASA
'''
BORRADO_BIEN = '"delete" in acciones(cambio)'
OTRAS_PRUEBAS = json.dumps(PRUEBAS[:2] + [
    {"regla": "puerto", "espero": "frena", "type": "nube_regla_entrada", "actions": ["update"], "after": {"puerto_desde": 3389, "puerto_hasta": 3389, "origen": "::/0"}},
    {"regla": "puerto", "espero": "pasa", "type": "nube_regla_entrada", "actions": ["update"], "after": {"puerto_desde": 443, "puerto_hasta": 443, "origen": "::/0"}},
    {"regla": "puerto", "espero": "no se puede saber todavía", "type": "nube_regla_entrada", "actions": ["create"],
     "after": {"puerto_desde": 22, "puerto_hasta": 22}, "after_unknown": {"origen": True, "id": True}},
    {"regla": "comodin", "espero": "frena", "type": "nube_politica", "actions": ["create"], "after": {"acciones": ["*"], "sobre": ["calafate-copias/*"]}},
    {"regla": "comodin", "espero": "pasa", "type": "nube_politica", "actions": ["create"], "after": {"acciones": ["leer"], "sobre": ["calafate-copias/*"]}},
    {"regla": "borrado", "espero": "frena", "type": "nube_deposito", "actions": ["delete"], "after": None},
    {"regla": "borrado", "espero": "pasa", "type": "nube_regla_entrada", "actions": ["delete"], "after": None},
], ensure_ascii=False)

# En cada parte: el archivo, las entregas que valen y las que no, con el renglón que tiene que fallar.
PARTES = {
    "planes": ("respuestas.json", {
        "la solución": con(),
        "en otro orden, y una sola dirección sin lista": con(p2__cambia=["nube_politica.asistente", "nube_deposito.copias"], p1__crea="nube_deposito.carteles"),
        "con el nombre corto donde alcanza": con(p3__crea=["prestamos"], p3__borra=["prestamos"]),
        "en inglés": con(p1__decision="Stop", p2__decision="stops", p3__decision="stop", p4__decision="passes", p5__decision="can’t be known yet",
                         p4__regla="none", p1__regla="storage", p2__regla="wildcard", p3__regla="deletion", p5__regla="port"),
        "con el texto largo, sin tilde y comodín con tilde": con(p5__decision="No se puede saber todavia", p2__regla="comodín", p4__regla=""),
        "sin regla, con null": con(p4__regla=None),
    }, {
        "como viene": (texto("inicial/respuestas.json"), "1-carteles, lo que crea"),
        "le cree al agente": (con(p2__cambia=["nube_deposito.copias"], p2__decision="pasa", p2__regla=""), "2-etiqueta, lo que cambia"),
        "el reemplazo como cambio": (con(p3__crea=[], p3__borra=[], p3__cambia=["nube_base.prestamos"]), "3-nombre, lo que borra"),
        "cuenta un no-op": (con(p4__cambia=["nube_politica.publicador", "nube_regla_entrada.sitio"]), "4-fotos, lo que cambia"),
        "frena por borrar una regla de red": (con(p4__decision="frena", p4__regla="borrado"), "4-fotos, la decisión"),
        "aprueba lo que no se sabe": (con(p5__decision="pasa", p5__regla=""), "5-sucursal, la decisión"),
        "rechaza lo que no se sabe": (con(p5__decision="frena"), "5-sucursal, la decisión"),
        "nombra una sola de las dos sucursales": (con(p5__crea=["nube_direccion.sucursal"]), "5-sucursal, lo que crea"),
        "otra regla": (con(p1__regla="puerto"), "1-carteles, la regla"),
        "no es un objeto": ("[]", "tiene la parte «planes»"),
        "coma de más": ("{,}", "se puede leer"),
    }),
    "reglas": ("reglas.py", {
        "la solución": REGLAS,
        "cortas, y más prudentes con el origen": REGLAS_CORTAS,
        "con comparaciones por separado": cambiar(REGLAS, ("not any(desde <= uno <= hasta for uno in ADMINISTRACION)", "not (desde <= 22 <= hasta) and not (desde <= 3389 <= hasta)"),
                                                  ('"*" in deposito_de(ruta)', '"*" in ruta.split("/")[0]')),
    }, {
        "como viene": (texto("inicial/reglas.py"), "puerto: frena el 22"),
        "como viene, en inglés": (texto("inicial/reglas.en.py"), "borrado: frena borrar"),
        "solo los bordes": (cambiar(REGLAS, ("desde <= uno <= hasta", "uno in (desde, hasta)")), "un rango que incluye el 22"),
        "solo el 22": (cambiar(REGLAS, ("for uno in ADMINISTRACION", "for uno in (22,)")), "el 3389"),
        "solo IPv4": (cambiar(REGLAS, ("origen in INTERNET", 'origen == "0.0.0.0/0"')), "también ::/0"),
        "aprueba el origen que falta": (cambiar(REGLAS, ("    if origen == NO_SE_SABE:\n        return NO_SE_SABE\n", "")), "un origen que no se sabe"),
        "aprueba el 3389 sin origen": (cambiar(REGLAS, ("if origen == NO_SE_SABE:", "if origen == NO_SE_SABE and desde <= 22 <= hasta:")), "un origen que no se sabe"),
        "frena el 443 sin origen": (cambiar(REGLAS, ("    if not any(desde", "    if origen == NO_SE_SABE and not any(desde <= uno <= hasta for uno in ADMINISTRACION):\n        return FRENA\n    if not any(desde")),
                                    "no frena la página"),
        "frena toda internet": (cambiar(REGLAS, ("    if not any(desde <= uno <= hasta for uno in ADMINISTRACION):\n        return PASA\n", "")), "deja pasar la página"),
        "comodín solo si es igual": (cambiar(REGLAS, ('if "*" in accion', 'if accion == "*"')), "una acción con *"),
        "no mira las rutas": (cambiar(REGLAS, ('if "*" in deposito_de(ruta)', 'if ruta == "*"')), "en el nombre del depósito"),
        "mira toda la ruta": (cambiar(REGLAS, ('if "*" in deposito_de(ruta)', 'if "*" in ruta')), "adentro de un depósito"),
        "solo el borrado puro": (cambiar(REGLAS, (BORRADO_BIEN, 'acciones(cambio) == ["delete"]')), "frena un reemplazo"),
        "solo el primer elemento": (cambiar(REGLAS, (BORRADO_BIEN, 'acciones(cambio)[0] == "delete"')), "frena un reemplazo"),
        "frena todo borrado": (cambiar(REGLAS, ('cambio["type"] in CON_DATOS and ', "")), "lo que no borra datos"),
        "no saber gana": (cambiar(REGLAS, ("    if FRENA in resultados:\n        return FRENA\n    if NO_SE_SABE in resultados:\n        return NO_SE_SABE\n",
                                           "    if NO_SE_SABE in resultados:\n        return NO_SE_SABE\n    if FRENA in resultados:\n        return FRENA\n")), "una sola que frena"),
        "no saber pasa": (cambiar(REGLAS, ("    if NO_SE_SABE in resultados:\n        return NO_SE_SABE\n", "")), "una que no sabe decide"),
        "sangría rota": (cambiar(REGLAS, ("    if FRENA in resultados", "   if FRENA in resultados")), "se puede abrir"),
    }),
    "pruebas": ("mis_pruebas.json", {
        "la solución": casos(),
        "otros pares": OTRAS_PRUEBAS,
        "con un caso de más, prudente": casos(sumar=[{"regla": "puerto", "espero": "no se puede saber todavía", "type": "nube_regla_entrada", "actions": ["create"],
                                                      "after": {"puerto_desde": 443, "puerto_hasta": 443}, "after_unknown": {"origen": True}}]),
    }, {
        "como viene": (texto("inicial/mis_pruebas.json"), "puerto tiene un caso que frena"),
        "un solo lado": (casos(quitar=(4, 7, 9)), "comodin tiene un caso que pasa"),
        "espera al revés": (casos(c4__espero="frena"), "caso 4, puerto"),
        "pasa sobre algo que la regla no mira": (casos(c7__type="nube_deposito"), "comodin tiene un caso que pasa"),
        "sin el que no se sabe": (casos(quitar=(5,)), "puerto tiene un caso que no se puede saber"),
        "falta un campo": (casos(c3__after={"puerto_desde": 22}), "el caso 3 se entiende"),
        "no es una lista": ("{}", "es una lista"),
    }),
    "estado": ("respuestas.json", {
        "la solución": con(),
        "en un solo texto, con comas": con(estado__leen_la_clave="entrega, copias, Nahuel Ortiz"),
        "en un solo texto, con y": con(estado__leen_la_clave="nube_politica.copias y nube_politica.entrega"),
        "sin nombrar a Nahuel": con(estado__leen_la_clave=["copias", "entrega"]),
        "con direcciones, nombre completo y otro archivo sin ruta": con(estado__leen_la_clave=["nube_politica.entrega", "nube_politica.copias", "Nahuel Ortiz"],
                                                                       estado__otro_archivo="3-nombre.json", estado__recurso="prestamos"),
    }, {
        "como viene": (texto("inicial/respuestas.json"), "el recurso que cambió a mano"),
        "otro campo": (con(estado__campo="clave_inicial"), "el campo que cambió"),
        "olvida a copias": (con(estado__leen_la_clave=["entrega", "nahuel"]), "no falta nadie"),
        "suma a quien lista, en un solo texto": (con(estado__leen_la_clave="entrega, copias y medidor"), "no sobra nadie"),
        "suma a quien lista": (con(estado__leen_la_clave=["entrega", "copias", "medidor"]), "no sobra nadie"),
        "suma al asistente": (con(estado__leen_la_clave=["entrega", "copias", "asistente"]), "no sobra nadie"),
        "otro plan": (con(estado__otro_archivo="2-etiqueta.json"), "el otro archivo"),
    }),
}


def publicado(ruta):
    return (CLASE / ruta).read_text(encoding="utf-8")


def main():
    base = pathlib.Path(tempfile.mkdtemp(prefix="nube13-"))
    try:
        carpeta = base / "mi carpeta"
        shutil.copytree(LAB / "inicial", carpeta)
        assert "sin completar" in programa(carpeta, "revisar.py", "planes")
        for archivo in (LAB / "solucion").iterdir():
            shutil.copy(archivo, carpeta)
        codigo, salida = correr(carpeta, "sh", str(LAB / "check.sh"), ".")
        assert codigo == 0 and salida.rstrip().endswith("Todo bien."), salida
        print("bien   la solución completa")

        # Las salidas que publica la clase, y el código de la solución.
        publicadas = {"revisar": programa(carpeta, "revisar.py", "planes"), "comparar": programa(carpeta, "comparar.py", "estado.json", "real.json")}
        assert "FALLA" not in programa(carpeta, "correr_pruebas.py")
        (carpeta / "reglas.py").write_text(cambiar(REGLAS, ('todo internet."""\n', 'todo internet."""\n    return FRENA\n')), encoding="utf-8")
        rota = programa(carpeta, "correr_pruebas.py").splitlines()
        assert sum(uno.startswith("FALLA") for uno in rota) == 2, rota
        publicadas["puerto rota"] = "\n".join(uno for uno in rota if ". puerto:" in uno)
        for idioma in ("solucion-practica.md", "solucion-practica.en.md"):
            for nombre, salida in publicadas.items():
                assert salida in publicado(idioma), f"{idioma} no publica la salida de {nombre}:\n{salida}"
            for bloque in re.findall(r"```python\n(.*?)```", publicado(idioma), re.S):
                assert bloque in REGLAS, f"{idioma}: este código no es el de la solución:\n{bloque}"
        print("bien   las salidas y el código que publica la clase")

        bien = mal = 0
        for parte, (archivo, valen, no_valen) in PARTES.items():
            for nombre, contenido in valen.items():
                (carpeta / archivo).write_text(contenido, encoding="utf-8")
                codigo, salida = correr(carpeta, "sh", str(LAB / "check.sh"), ".", parte)
                assert codigo == 0, f"{parte}, tenía que valer: {nombre}\n{salida}"
                bien += 1
            for nombre, (contenido, renglon) in no_valen.items():
                (carpeta / archivo).write_text(contenido, encoding="utf-8")
                codigo, salida = correr(carpeta, "sh", str(LAB / "check.sh"), ".", parte)
                fallas = [uno for uno in salida.splitlines() if uno.startswith("FALLA")]
                assert codigo == 1 and any(renglon in uno for uno in fallas), f"{parte}, no tenía que valer: {nombre}\n{salida}"
                mal += 1
        print(f"bien   {bien} entregas válidas aceptadas y {mal} inválidas rechazadas")

        # Un caso mal escrito no corta el programa.
        (carpeta / "reglas.py").write_text(REGLAS, encoding="utf-8")
        (carpeta / "mis_pruebas.json").write_text('[{"regla": "puerto"}]', encoding="utf-8")
        assert "No se entiende el caso" in programa(carpeta, "correr_pruebas.py")
        print("Todo bien.")
    finally:
        shutil.rmtree(base)


if __name__ == "__main__":
    main()
