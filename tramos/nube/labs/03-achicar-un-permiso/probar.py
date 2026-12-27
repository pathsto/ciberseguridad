"""Resuelve la práctica y prueba el verificador con respuestas válidas y con respuestas que no cumplen."""
import json
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

LAB = pathlib.Path(__file__).resolve().parent
CLASE = LAB.parents[1] / "clases/03-achicar-un-permiso"
sys.path.insert(0, str(LAB / "inicial"))
from evaluador import NO_SE, PERMITIDO, PROHIBIDO, SIN_PERMISO, evaluar  # noqa: E402

INTERNO, CATALOGO = "arn:aws:s3:::red-calafate-interno", "arn:aws:s3:::red-calafate-catalogo"
PUBLICADO = CATALOGO + "/publicado/"


def exigir(bien, que, detalle=""):
    if not bien:
        sys.exit(f"FALLA: {que}\n{detalle}")
    print(f"bien: {que}")


def correr(carpeta, *partes):
    hecho = subprocess.run([sys.executable, "-B", *map(str, partes)], cwd=carpeta, text=True, encoding="utf-8",
                           stdout=subprocess.PIPE, stderr=subprocess.STDOUT, env={"PYTHONIOENCODING": "utf-8"})
    return hecho.returncode, hecho.stdout.strip()


def bloques(archivo, tipo):
    """Los bloques de código de un tipo que publica la clase."""
    return [bloque.strip() for bloque in re.findall(rf"```{tipo}\n(.*?)```", (CLASE / archivo).read_text(encoding="utf-8"), re.S)]


def permitir(accion, recurso, **condicion):
    regla = {"Effect": "Allow", "Action": accion, "Resource": recurso}
    return {**regla, "Condition": {operador: {"s3:prefix": valor} for operador, valor in condicion.items()}} if condicion else regla


def prohibir(accion, recurso, **condicion):
    return {**permitir(accion, recurso, **condicion), "Effect": "Deny"}


def politica(*reglas):
    return {"Version": "2012-10-17", "Statement": list(reglas)}


def fila(accion, recurso, espero, prefijo=None, pedido=None):
    datos = {} if prefijo is None else {"datos": {"s3:prefix": prefijo}}
    return {"pedido": pedido or f"{accion} {recurso[13:]} {prefijo}", "accion": accion, "recurso": recurso, **datos, "espero": espero}


def verificar(raiz, archivos, *cual):
    """Corre el verificador sobre una carpeta con estos archivos encima de los iniciales."""
    carpeta = pathlib.Path(tempfile.mkdtemp(dir=raiz)) / "permisos"
    shutil.copytree(LAB / "inicial", carpeta, ignore=shutil.ignore_patterns("__pycache__"))
    for nombre, dato in archivos.items():
        texto = dato if isinstance(dato, str) else json.dumps(dato, ensure_ascii=False)
        (carpeta / f"{nombre}.json").write_text(texto, encoding="utf-8")
    hecho = subprocess.run(["sh", str(LAB / "check.sh"), str(carpeta), *cual], text=True, encoding="utf-8",
                           stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    return hecho.returncode, hecho.stdout


tabla_c, nueva_c, nueva_a = map(json.loads, bloques("solucion-practica.md", "json"))
tabla_a = [fila("s3:GetObject", PUBLICADO + "libros.json", "permitido", pedido="leer los libros publicados"),
           fila("s3:GetObject", PUBLICADO + "talleres.json", "permitido", pedido="leer un archivo que se sume"),
           fila("s3:GetObject", INTERNO + "/prestamos/2026-11.csv", "rechazado", pedido="leer los préstamos de noviembre"),
           fila("s3:GetObject", CATALOGO + "/publicado-pruebas/fichas.json", "rechazado", pedido="leer una ficha sin revisar"),
           fila("s3:PutObject", PUBLICADO + "libros.json", "rechazado", pedido="cambiar lo publicado"),
           fila("s3:ListBucket", INTERNO, "rechazado", pedido="listar el depósito interno")]
SOLUCION = {"copias": nueva_c, "tabla-copias": tabla_c, "asistente": nueva_a, "tabla-asistente": tabla_a}
OBJETOS, LISTA = nueva_c["Statement"]
COPIAS = INTERNO + "/copias/"


def evaluador():
    print("== El evaluador")
    pedido = {"accion": "s3:GetObject", "recurso": COPIAS + "base-2026-12-01.dump", "datos": {}}
    lista = {"accion": "s3:ListBucket", "recurso": INTERNO, "datos": {}}
    con = {**lista, "datos": {"s3:prefix": "copias/"}}
    todo = permitir("s3:*", "*")
    for que, reglas, cual, espera in (
            ("sin reglas", [], pedido, SIN_PERMISO), ("Deny gana aunque vaya antes", [prohibir("s3:Get*", COPIAS + "*"), todo], pedido, PROHIBIDO),
            ("Deny gana aunque vaya después", [todo, prohibir("s3:Get*", COPIAS + "*")], pedido, PROHIBIDO),
            ("el comodín pasa las barras", [permitir("s3:GetObject", "arn:aws:s3:::*.dump")], pedido, PERMITIDO),
            ("? es un solo carácter", [permitir("s3:GetObject", COPIAS + "base-2026-12-?.dump")], pedido, SIN_PERMISO),
            ("?? son dos", [permitir("s3:GetObject", COPIAS + "base-2026-12-??.dump")], pedido, PERMITIDO),
            ("el punto y los corchetes son letras comunes", [permitir("s3:GetObject", COPIAS + "[b]ase-2026-12-01.dump")], pedido, SIN_PERMISO),
            ("la acción no distingue mayúsculas", [permitir("S3:getobject", "*")], pedido, PERMITIDO),
            ("el recurso sí", [permitir("s3:GetObject", COPIAS.replace("copias/", "Copias/") + "*")], pedido, SIN_PERMISO),
            ("StringEquals sin el dato", [permitir("s3:ListBucket", INTERNO, StringEquals="copias/")], lista, SIN_PERMISO),
            ("StringLike sin el dato", [permitir("s3:ListBucket", INTERNO, StringLike="*")], lista, SIN_PERMISO),
            ("StringNotEquals sin el dato", [permitir("s3:ListBucket", INTERNO, StringNotEquals="copias/")], lista, PERMITIDO),
            ("StringNotEquals con el dato", [permitir("s3:ListBucket", INTERNO, StringNotEquals="copias/")], con, SIN_PERMISO),
            ("varios valores: alcanza uno", [permitir("s3:ListBucket", INTERNO, StringEquals=["otro/", "copias/"])], con, PERMITIDO),
            ("dos condiciones: las dos", [permitir("s3:ListBucket", INTERNO, StringEquals="copias/", StringLike="x*")], con, SIN_PERMISO),
            ("NotAction", [{"Effect": "Allow", "NotAction": "s3:GetObject", "Resource": "*"}], pedido, NO_SE),
            ("otra condición", [permitir("s3:GetObject", "*", StringNotLike="x")], pedido, NO_SE),
            ("Principal", [{**todo, "Principal": "*"}], pedido, NO_SE), ("otro servicio", [permitir("iam:PassRole", "*")], pedido, NO_SE),
            ("una variable", [permitir("s3:GetObject", INTERNO + "/${aws:username}/*")], pedido, NO_SE)):
        exigir(evaluar(politica(*reglas), cual)[0] == espera, que, evaluar(politica(*reglas), cual))


def salidas(raiz):
    print("== Lo que publica la clase")
    carpeta = raiz / "clase"
    shutil.copytree(LAB / "inicial", carpeta, ignore=shutil.ignore_patterns("__pycache__"))
    corridas = [correr(carpeta, "tabla.py", "copias-anterior.json", "tabla-copias.json"), correr(carpeta, "resumen.py", "registro.json")]
    for nombre, dato in SOLUCION.items():
        (carpeta / f"{nombre}.json").write_text(json.dumps(dato, ensure_ascii=False), encoding="utf-8")
    probar = lambda cual, tabla="tabla-copias": correr(carpeta, "tabla.py", f"{cual}.json", f"{tabla}.json")  # noqa: E731
    conteo = probar("copias-por-conteo")
    solo_fallas = "\n".join(renglon for renglon in conteo[1].splitlines() if not renglon.startswith("bien"))
    corridas += [probar("copias"), (conteo[0], solo_fallas), probar("asistente-anterior", "tabla-asistente")]
    exigir([codigo for codigo, _ in corridas] == [1, 0, 0, 1, 1], "los códigos de salida")
    exigir(probar("asistente", "tabla-asistente")[0] == 0, "la política nueva del agente pasa su tabla")
    for archivo in ("solucion-practica.md", "solucion-practica.en.md"):
        exigir(bloques(archivo, "text") == [salida for _, salida in corridas], f"las salidas de {archivo}")
        exigir([json.loads(bloque) for bloque in bloques(archivo, "json")] == [tabla_c, nueva_c, nueva_a], f"los JSON de {archivo}")

    def fallan(cual):
        codigo, salida = probar(cual)
        return [re.match(r"FALLA  (.*?): ", renglon)[1] for renglon in salida.splitlines() if renglon.startswith("FALLA")]

    documento, prestamos = "leer el documento de una socia", "leer los préstamos de noviembre"
    for que, reglas, esperan in (
            ("a", [{**OBJETOS, "Action": "s3:*"}, LISTA], ["borrar una copia", "cambiar quién puede ver una copia"]),
            ("b", [{**OBJETOS, "Resource": "arn:aws:s3:::*"}, LISTA], [prestamos, documento, "pisar un archivo del catálogo"]),
            ("c", [{**OBJETOS, "Resource": INTERNO + "/copias*"}, LISTA], [documento]),
            ("d", [OBJETOS, permitir("s3:ListBucket", INTERNO)], ["listar el depósito entero", "listar los préstamos"])):
        (carpeta / "abierta.json").write_text(json.dumps(politica(*reglas)), encoding="utf-8")
        exigir(fallan("abierta") == esperan, f"la abertura {que} falla donde dice la solución", fallan("abierta"))
    exigir(len(fallan("copias-anterior")) == 7, "con el comodín de antes fallan siete")

    base = "arn:aws:s3:::museo-colecciones"
    p1, p2 = permitir("s3:GetObject", base + "/fotos*"), permitir("s3:PutObject", base + "/miniaturas/*")
    p3 = permitir("s3:ListBucket", base, StringEquals="fotos/")
    museo, abierta = politica(p1, p2, p3), politica(p1, {**p2, "Action": "s3:*"}, p3)
    filas = [fila("s3:GetObject", base + "/fotos/2026/anfora.jpg", "permitido"), fila("s3:PutObject", base + "/miniaturas/2026/anfora.jpg", "permitido"),
             fila("s3:GetObject", base + "/inventario/2026.csv", "rechazado"), fila("s3:DeleteObject", base + "/fotos/2026/anfora.jpg", "rechazado"),
             fila("s3:ListBucket", base, "rechazado")]
    pasa = lambda cual, uno: evaluar(cual, uno)[0] == PERMITIDO  # noqa: E731
    exigir(all(pasa(cual, uno) == (uno["espero"] == "permitido") for cual in (museo, abierta) for uno in filas),
           "error plantado: las cinco filas dan bien, también con s3:* en P2 (nota 7)")
    exigir(pasa(museo, fila("s3:GetObject", base + "/fotos/2019/x.jpg", "")) and pasa(museo, fila("s3:GetObject", base + "/fotos-donantes/perez.jpg", ""))
           and pasa(museo, fila("s3:ListBucket", base, "", "fotos/")) and not pasa(museo, fila("s3:PutObject", base + "/fotos/2026/anfora.jpg", ""))
           and pasa(abierta, fila("s3:DeleteObject", base + "/miniaturas/2026/anfora.jpg", "")), "error plantado: notas 1, 2, 3 y 6")


def validas(raiz):
    print("== Respuestas válidas distintas")
    guardar, bajar = permitir("s3:PutObject", COPIAS + "base-*.dump"), permitir("s3:GetObject", COPIAS + "base-????-??-??.dump")
    otra_tabla = [fila("s3:PutObject", COPIAS + "base-2026-12-24.dump", "allowed"), fila("s3:GetObject", COPIAS + "base-2026-09-30.dump", "Allowed"),
                  fila("s3:ListBucket", INTERNO, "allowed", "copias/"), fila("s3:DeleteObject", COPIAS + "base-2026-09-30.dump", "rejected"),
                  fila("s3:PutObject", INTERNO + "/copias-documentos/x.pdf", "denied"), fila("s3:PutObject", CATALOGO + "/publicado/x.json", "rejected"),
                  fila("s3:ListBucket", INTERNO, "rejected", "copias-documentos/")]
    afuera = [prohibir("s3:Delete*", "*"), {"Effect": "Deny", "Action": "s3:*", "Resource": INTERNO + "/prestamos/*"}]
    for que, cambios in (
            ("la solución", {}),
            ("una regla por acción, nombres ajustados y tabla en inglés", {"copias": politica(guardar, bajar, LISTA), "tabla-copias": otra_tabla}),
            ("StringLike con copias/*", {"copias": politica(OBJETOS, permitir("s3:ListBucket", INTERNO, StringLike="copias/*"))}),
            ("StringLike con copias/", {"copias": politica(OBJETOS, permitir("s3:ListBucket", INTERNO, StringLike=["copias/"]))}),
            ("la lista recortada con Deny y StringNotEquals", {"copias": politica(OBJETOS, permitir(["s3:ListBucket"], INTERNO), prohibir("s3:ListBucket", INTERNO, StringNotEquals="copias/"))}),
            ("reglas Deny de más, con comodín", {"copias": politica(*afuera, OBJETOS, LISTA)}),
            ("acciones con otras mayúsculas", {"copias": politica(permitir(["S3:putobject", "s3:getObject"], [COPIAS + "*"]), LISTA)}),
            ("una fila que la ficha no decide", {"tabla-copias": tabla_c + [fila("s3:GetObject", COPIAS + "notas.txt", "permitido")]}),
            ("la misma fila al revés, con nombres ajustados", {"copias": politica(guardar, bajar, LISTA), "tabla-copias": tabla_c + [fila("s3:GetObject", COPIAS + "notas.txt", "rechazado")]}),
            ("tabla sin la fila de cambiar permisos", {"tabla-copias": [una for una in tabla_c if una["accion"] != "s3:PutObjectAcl"]}),
            ("agente: una sola regla sin lista", {"asistente": {"Statement": nueva_a["Statement"][0]}}),
            ("agente: solo archivos .json", {"asistente": politica(permitir("s3:GetObject", PUBLICADO + "*.json"))}),
            ("agente: tabla mínima", {"tabla-asistente": [tabla_a[0], *tabla_a[2:4], fila("s3:DeleteObject", PUBLICADO + "horarios.json", "rechazado")]})):
        codigo, salida = verificar(raiz, {**SOLUCION, **cambios})
        exigir(codigo == 0 and salida.endswith("Todo bien.\n"), que, salida)
    codigo, salida = verificar(raiz, {"copias": nueva_c, "tabla-copias": tabla_c}, "copias")
    exigir(codigo == 0 and "asistente" not in salida, "solo «copias», al final de la parte 4", salida)


def rechazadas(raiz):
    print("== Respuestas que no cumplen")
    quitar = lambda tabla, *nombres: [una for una in tabla if una["pedido"] not in nombres]  # noqa: E731
    inicial = lambda nombre: (LAB / "inicial" / f"{nombre}.json").read_text(encoding="utf-8")  # noqa: E731
    junta = permitir(["s3:PutObject", "s3:GetObject", "s3:ListBucket"], [INTERNO, COPIAS + "*"], StringEquals="copias/")
    for que, cambios, avisa in (
            ("todo como vino", {nombre: inicial(nombre) for nombre in SOLUCION}, "guarda la copia"),
            ("la política anterior", {"copias": inicial("copias-anterior")}, "no borra copias"),
            ("la política por conteo", {"copias": inicial("copias-por-conteo")}, "baja una copia para restaurar"),
            ("s3:* sobre copias/", {"copias": politica({**OBJETOS, "Action": "s3:*"}, LISTA)}, "no borra copias"),
            ("un comodín al final de la acción", {"copias": politica(permitir(["s3:PutObject", "s3:GetObjec?"], COPIAS + "*"), LISTA)}, "acciones con nombre"),
            ("copias* sin la barra", {"copias": politica({**OBJETOS, "Resource": INTERNO + "/copias*"}, LISTA)}, "no toca copias-documentos/"),
            ("un comodín adelante", {"copias": politica({**OBJETOS, "Resource": INTERNO + "/*copias/*"}, LISTA)}, "no toca los préstamos"),
            ("solo copias de 2026", {"copias": politica({**OBJETOS, "Resource": COPIAS + "base-2026-*"}, LISTA)}, "guarda la copia"),
            ("la lista sin condición", {"copias": politica(OBJETOS, permitir("s3:ListBucket", INTERNO))}, "no lista nada fuera"),
            ("la lista con copias*", {"copias": politica(OBJETOS, permitir("s3:ListBucket", INTERNO, StringLike="copias*"))}, "no lista nada fuera"),
            ("la lista sobre los archivos", {"copias": politica(OBJETOS, permitir("s3:ListBucket", COPIAS + "*", StringEquals="copias/"))}, "confirma que la copia"),
            ("una sola regla con la condición", {"copias": politica(junta)}, "guarda la copia"),
            ("una acción de más", {"copias": politica(OBJETOS, LISTA, permitir("s3:GetBucketPolicy", INTERNO))}, "GetBucketPolicy"),
            ("NotAction", {"copias": politica({"Effect": "Allow", "NotAction": "s3:DeleteObject", "Resource": "*"})}, "NotAction"),
            ("Principal", {"copias": politica({**OBJETOS, "Principal": "*"}, LISTA)}, "Principal"),
            ("Action dos veces", {"copias": '{"Statement": [{"Effect": "Allow", "Action": "s3:PutObject", "Action": "s3:GetObject", "Resource": "*"}]}'}, "dos veces"),
            ("un JSON con una coma de más", {"copias": '{"Statement": [],}'}, "se pueden leer"),
            ("una fila contra la ficha", {"tabla-copias": tabla_c + [fila("s3:DeleteObject", COPIAS + "base-2026-01-01.dump", "permitido")]}, "lo que dice la ficha"),
            ("un comodín en una fila", {"tabla-copias": tabla_c + [fila("s3:GetObject", COPIAS + "*", "permitido")]}, "usa un comodín"),
            ("tabla: solo permitidos", {"tabla-copias": tabla_c[:4]}, "como antes"),
            ("tabla: sin borrar ni permisos", {"tabla-copias": quitar(tabla_c, "borrar una copia", "cambiar quién puede ver una copia")}, "cualquier acción sobre"),
            ("tabla: sin el vecino", {"tabla-copias": quitar(tabla_c, "leer el documento de una socia")}, "sin la barra"),
            ("tabla: sin listas rechazadas", {"tabla-copias": quitar(tabla_c, "listar el depósito entero", "listar los préstamos")}, "sin condición"),
            ("tabla: sin restaurar", {"tabla-copias": quitar(tabla_c, "bajar una copia para restaurar")}, "para restaurar"),
            ("tabla: sin listar", {"tabla-copias": quitar(tabla_c, "listar las copias")}, "para listar"),
            ("agente: la política anterior", {"asistente": inicial("asistente-anterior")}, "no lee préstamos"),
            ("agente: solo los dos archivos de hoy", {"asistente": politica(permitir("s3:GetObject", [PUBLICADO + "libros.json", PUBLICADO + "horarios.json"]))}, "un archivo nuevo"),
            ("agente: publicado* sin la barra", {"asistente": politica(permitir("s3:GetObject", CATALOGO + "/publicado*"))}, "no lee publicado-pruebas/"),
            ("agente: puede listar", {"asistente": politica(nueva_a["Statement"][0], permitir("s3:ListBucket", CATALOGO))}, "no lista"),
            ("agente: tabla sin escribir ni borrar", {"tabla-asistente": quitar(tabla_a, "cambiar lo publicado")}, "cualquier acción sobre"),
            ("agente: tabla sin las pruebas", {"tabla-asistente": quitar(tabla_a, "leer una ficha sin revisar")}, "sin la barra")):
        codigo, salida = verificar(raiz, {**SOLUCION, **cambios})
        fallas = [renglon for renglon in salida.splitlines() if renglon.startswith("FALLA")]
        exigir(codigo == 1 and "Traceback" not in salida and any(avisa in renglon for renglon in fallas), que, salida)


def main():
    evaluador()
    with tempfile.TemporaryDirectory() as raiz:
        salidas(pathlib.Path(raiz))
        validas(pathlib.Path(raiz))
        rechazadas(pathlib.Path(raiz))
    print("Todo bien.")


if __name__ == "__main__":
    main()
