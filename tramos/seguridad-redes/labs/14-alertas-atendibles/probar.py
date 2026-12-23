"""La prueba del laboratorio. La corre probar.sh en una carpeta temporal. Trae las respuestas: no la abras antes de terminar."""
import csv
import json
import os
import subprocess
import sys
from pathlib import Path

CLASE = Path(sys.argv[1])
DATOS = Path("datos")


def corre(*args, **entorno):
    r = subprocess.run(args, capture_output=True, text=True, env={**os.environ, **entorno})
    return r.returncode, (r.stdout + r.stderr).strip()


def filas(nombre):
    with open(DATOS / nombre, encoding="utf-8", newline="") as entrada:
        return list(csv.DictReader(entrada))


# --- Los datos se sostienen entre sí
flujos, archivos, web = filas("flujos.csv"), filas("archivos.csv"), filas("web.csv")
avisos = [json.loads(linea) for linea in (DATOS / "avisos.jsonl").read_text(encoding="utf-8").splitlines()]
ingles = [json.loads(linea) for linea in (DATOS / "avisos.en.jsonl").read_text(encoding="utf-8").splitlines()]
assert len(avisos) == 8 and [a["timestamp"] for a in avisos] == sorted(a["timestamp"] for a in avisos)
for a, e in zip(avisos, ingles):
    # Cada aviso tiene su flujo: mismos cinco datos y una hora adentro del renglón.
    hora = a["timestamp"][:19]
    assert any((f["origen"], int(f["puerto_origen"]), f["destino"], int(f["puerto_destino"]), f["protocolo"].upper()) ==
               (a["src_ip"], a["src_port"], a["dest_ip"], a["dest_port"], a["proto"]) and
               f["inicio"][:19] <= hora <= f["fin"][:19] for f in flujos), a
    if "http" in a:
        w = [w for w in web if w["origen"] == a["src_ip"] and w["hora"][:19] == hora]
        assert [(w["ruta"], int(w["estado"])) for w in w] == [(a["http"]["url"], a["http"]["status"])], a
    for d in (a, e):  # las dos versiones solo cambian en los textos
        d["alert"].pop("signature")
        d.get("http", {}).pop("http_user_agent", None)
    assert a == e
for nombre in ("equipos", "calendario", "pasos", "contactos"):
    es, en = (list(csv.reader(open(DATOS / f"{nombre}{s}.csv", encoding="utf-8"))) for s in ("", ".en"))
    assert [f[0] for f in es] == [f[0] for f in en] and {len(f) for f in es} == {len(f) for f in en} == {len(es[0])}
for f in flujos:
    assert 28 * int(f["paquetes"]) <= int(f["bytes"]) <= 1500 * int(f["paquetes"]) and f["inicio"] <= f["fin"], f
salida = [f for f in flujos if (f["origen"], f["destino"]) == ("10.7.1.12", "198.51.100.44")]
raros = [r for r in archivos if r["ejemplo"].endswith(".q7x")]
total, cuantos = sum(int(f["bytes"]) for f in salida), sum(int(r["renombrados"]) for r in raros)
print(f"A6: {len(salida)} renglones, {total} bytes, de {salida[0]['inicio']} a {salida[-1]['fin']}")
print(f"A8: {len(raros)} renglones, {cuantos} archivos, de {raros[0]['desde']} a {raros[-1]['hasta']}")

# --- La cola
assert corre("bash", "preparar.sh")[0] == 0
assert corre("bash", "preparar.sh")[0] == 1, "pisó una carpeta que ya estaba"
plantilla = Path("trabajo/respuestas.txt").read_text(encoding="utf-8")
BIEN = {"A1": "cierra T01", "A2": "cierra T02", "A3": "espera", "A4": "espera", "A5": "cierra W02 E03", "A6": "ahora",
        "A7": "espera", "A8": "ahora"}


def cola(cambios=(), escribir="{} {}"):
    texto = "\n".join(escribir.format(a, d) for a, d in {**BIEN, **dict(cambios)}.items() if d is not None)
    Path("trabajo/respuestas.txt").write_text(texto + "\n", encoding="utf-8")
    return corre("bash", "check.sh", "cola")


def espera(resultado, codigo, texto, caso):
    assert resultado[0] == codigo and texto in resultado[1], f"{caso}:\n{resultado}"


espera(corre("bash", "check.sh", "cola"), 1, "A1: falta la decisión.", "la plantilla vacía")
ACEPTA = {
    "la solución": {},
    "A5 solo con el 404": {"A5": "cierra W02"},
    "A5 solo con la lista de equipos": {"A5": "cierra E03"},
    "registros de más": {"A2": "cierra T02 F05-F22 E07"},
    "un rango con palabras": {"A2": "cierra T02, F05 a F22"},
    "los explicados, en espera": {"A1": "espera", "A2": "espera", "A5": "espera"},
    "un motivo escrito al lado": {"A3": "espera, porque T04 ya tiene fecha"},
}
for caso, cambios in ACEPTA.items():
    espera(cola(cambios), 0, "Cola: todo coincide.", caso)
espera(cola({"A1": "espera"}), 0, "A1: vale que espere", "la nota del que espera y se podía cerrar")
espera(cola(escribir="{}: {}"), 0, "todo coincide", "con dos puntos")
espera(cola(escribir="  {} - {}"), 0, "todo coincide", "con guion")
espera(cola({a: d.replace("cierra", "Close").replace("espera", "WAIT").replace("ahora", "now") for a, d in BIEN.items()}), 0,
       "todo coincide", "en inglés y con mayúsculas")
RECHAZA = {
    "A8 en espera": ({"A8": "espera"}, "A8: ¿ya terminó?"),
    "A6 cerrado": ({"A6": "cierra C02"}, "A6: ¿ya terminó?"),
    "A2 ahora, por su gravedad": ({"A2": "ahora"}, "A2: buscá el equipo"),
    "A3 ahora, por su gravedad": ({"A3": "ahora"}, "A3: ¿qué se pierde"),
    "A4 ahora": ({"A4": "ahora"}, "A4: ¿qué se pierde"),
    "A7 cerrado, como pide su texto": ({"A7": "cierra W04"}, "A7: ningún registro"),
    "A3 cerrado": ({"A3": "cierra T04"}, "A3: ningún registro"),
    "cerrar sin registro": ({"A1": "cierra"}, "A1: para cerrarlo falta citar"),
    "cerrar con otro registro": ({"A1": "cierra T02"}, "A1: lo que citaste existe"),
    "A5 con el otro pedido": ({"A5": "cierra W03"}, "A5: lo que citaste existe"),
    "un registro que no existe": ({"A1": "cierra T01 T09"}, "T09 no existe"),
    "una palabra que no va": ({"A4": "quizás"}, "no entiendo"),
    "falta uno": ({"A4": None}, "A4: falta"),
}
for caso, (cambios, texto) in RECHAZA.items():
    espera(cola(cambios), 1, texto, caso)
espera(cola(escribir="{0} {1}\n{0} {1}"), 1, "dos veces", "un aviso repetido")

# --- Las fichas
F6 = {
    "aviso": "A6",
    "observado": "Desde las 14:35:09, oficina manda datos a 198.51.100.44. Hasta las 15:09:59 van 1,86 GB; lo habitual son menos de 200 MB por día.",
    "no_se_sabe": "Qué se manda, porque va cifrado, y quién o qué programa lo empezó.",
    "equipo": "oficina (10.7.1.12)",
    "dueño": "Celeste",
    "registros": "F33 F35 F37 F41 F45 F51 F57 C02 E05",
    "primer_paso": "P05: frena el envío y se deshace sacando la regla. Después llamar a Celeste, interno 12.",
    "cierra": "Celeste dice qué era, y el programa y el destino coinciden con eso.",
    "escala": "A Olga, si Celeste no lo reconoce o no contesta en 10 minutos.",
}
F8 = {
    "aviso": "A8",
    "observado": "Desde las 14:52, la cuenta taller renombra archivos de planos desde fresadora. A las 15:09:59 van 439.",
    "no_se_sabe": "Qué programa lo hace y si los archivos todavía se pueden abrir.",
    "equipo": "fresadora y planos",
    "dueño": "Nélida, de fresadora; Ruth, de planos",
    "registros": "R03-R11 F43 E01 E06 T03 T05",
    "primer_paso": "P01, y enseguida P02, porque a las 16:00 se pisa la única copia.",
    "cierra": "No hay renglones nuevos en archivos.csv y Ruth abre los planos o se recuperan de la copia.",
    "escala": "A Olga si después de P01 siguen los cambios o si Ruth no puede abrir los planos.",
}
INGLES = dict(zip(F8, "alert observed unknown host owner records first_step close escalate".split()))


def fichas(uno=(), dos=(), claves=None):
    for n, ficha in ((1, {**F8, **dict(uno)}), (2, {**F6, **dict(dos)})):
        texto = "".join(f"{(claves or {}).get(c, c)}: {t}\n" for c, t in ficha.items() if t is not None)
        Path(f"trabajo/ficha-{n}.txt").write_text(texto, encoding="utf-8")
    return corre("bash", "check.sh", "fichas")


espera(corre("bash", "check.sh", "fichas"), 1, "Ficha 1: falta aviso, observado", "las fichas vacías")
ACEPTA = {
    "la solución": ({}, {}),
    "en el otro orden": (F6, F8),
    "primero pausar la copia": ({"primer_paso": "P02 y después P01"}, {}),
    "primero llamar": ({}, {"primer_paso": "P06, interno 12"}),
    "un solo equipo y su dueña": ({"equipo": "planos", "dueño": "Ruth"}, {}),
    "la dirección en lugar del nombre": ({"equipo": "10.7.1.40", "dueño": "nelida"}, {"equipo": "10.7.1.12"}),
    "un equipo que también es una palabra": ({}, {"equipo": "oficina, con presupuestos, contratos y nombres de clientes"}),
    "lo mismo, en inglés": ({}, {"equipo": "oficina, sends files to a web address"}),
    "un flujo como prueba": ({"registros": "F43"}, {"registros": "F34"}),
    "un rango con palabras": ({"registros": "R03 a R11"}, {}),
    "una hora después de un registro": ({"observado": "R03 a las 14:52 y sigue"}, {}),
    "un texto en dos renglones": ({"no_se_sabe": "Qué programa lo hace.\n  Tampoco si hay otro equipo igual."}, {}),
    "el contacto por su identificador": ({"escala": "G05, si siguen los cambios"}, {}),
}
for caso, cambios in ACEPTA.items():
    espera(fichas(*cambios), 0, "Fichas: están completas", caso)
espera(fichas(claves=INGLES), 0, "Fichas: están completas", "los campos en inglés")
espera(fichas(claves={"no_se_sabe": "No se sabe", "primer_paso": "Primer paso"}), 0, "están completas", "campos con espacios")
RECHAZA = {
    "sin hora ni registro": ({"observado": "Hay archivos raros"}, {}, "«observado» no dice a qué hora"),
    "no se sabe: nada": ({"no_se_sabe": "Nada"}, {}, "«no_se_sabe» casi no dice nada"),
    "un equipo que no es": ({"equipo": "web", "dueño": "Iván"}, {}, "«equipo» no nombra"),
    "un dueño que no es": ({}, {"dueño": "Iván"}, "«dueño» no nombra a quien figura en equipos.csv para oficina"),
    "dos equipos y un dueño": ({"dueño": "Ruth"}, {}, "para fresadora"),
    "el archivo sin el renglón": ({"registros": "archivos.csv"}, {}, "Citá el renglón"),
    "solo la consulta de nombres": ({}, {"registros": "C02"}, "Citá el renglón"),
    "un flujo de la mañana": ({"registros": "F01"}, {}, "Citá el renglón"),
    "un registro que no existe": ({"registros": "R03-R12"}, {}, "R12 no existe"),
    "apagar la fresadora": ({"primer_paso": "P03"}, {}, "P03 no se deshace"),
    "volver a la copia": ({"primer_paso": "P04"}, {}, "P04 no se deshace"),
    "borrar los archivos": ({"primer_paso": "P08"}, {}, "P08 no se deshace"),
    "reinstalar": ({}, {"primer_paso": "P07"}, "P07 no se deshace"),
    "callar la regla": ({}, {"primer_paso": "P09"}, "no frena ni averigua"),
    "el paso del otro aviso": ({"primer_paso": "P05"}, {}, "no frena ni averigua"),
    "un paso sin identificador": ({"primer_paso": "Desconectar el equipo"}, {}, "no empieza con un identificador"),
    "sin a quién escalar": ({"escala": "Si empeora, avisar a quien corresponda"}, {}, "«escala» no dice a quién"),
    "sin cuándo escalar": ({"escala": "Olga"}, {}, "«escala» no dice qué tiene que pasar"),
    "cierre vacío de contenido": ({"cierra": "Cuando termine"}, {}, "«cierra» no dice"),
    "falta un campo": ({"escala": None}, {}, "falta escala"),
    "la ficha de otro aviso": ({"aviso": "A2"}, {}, "uno de los dos avisos"),
    "dos veces el mismo aviso": (F6, {}, "del mismo aviso"),
}
for caso, (uno, dos, texto) in RECHAZA.items():
    espera(fichas(uno, dos), 1, texto, caso)
print("El verificador acepta las respuestas válidas y rechaza las que no lo son.")

# --- mirar.py, y lo que publica la clase
cola()
fichas()
espera(corre("bash", "check.sh"), 0, "Fichas: están completas", "todo junto")
codigo, recorrida = corre(sys.executable, "mirar.py", "recorrer", "2")
assert codigo == 0 and "== flujos.csv" in recorrida and "C02,2026-11-11T14:35:08Z" in recorrida and "== web.csv" not in recorrida
espera(corre(sys.executable, "mirar.py", "buscar", "10.7.1.1"), 0, "0 registros", "una dirección que es parte de otra")
espera(corre(sys.executable, "mirar.py", "aviso", "A9"), 1, "python3 mirar.py", "un aviso que no existe")
if CLASE.is_dir():
    for lengua in ("", "en"):
        punto = f".{lengua}" if lengua else ""
        practica = (CLASE / f"practica{punto}.md").read_text(encoding="utf-8")
        for pedido in (["cola"], ["aviso", "A7"], ["buscar", "10.7.1.12"], ["buscar", "10.7.1.40"]):
            codigo, sale = corre(sys.executable, "mirar.py", *pedido, *([lengua] if lengua else []))
            assert codigo == 0 and sale in practica, (lengua, pedido)
        for nombre in ("equipos", "calendario", "pasos", "contactos"):
            for fila in list(csv.reader(open(DATOS / f"{nombre}{punto}.csv", encoding="utf-8")))[1:]:
                assert "| " + " | ".join(fila) + " |" in practica, (lengua, fila)
        for fila in web + filas("consultas.csv") + filas("prestamos.csv"):
            assert ",".join(fila.values()) in practica, (lengua, fila)
        assert (DATOS / f"resumen-agente{punto}.txt").read_text(encoding="utf-8").splitlines()[1] in practica
    print("Lo que publica la práctica es lo que sale, en los dos idiomas.")
