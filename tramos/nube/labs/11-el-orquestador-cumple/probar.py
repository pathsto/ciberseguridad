"""Para quien mantiene la clase: resuelve la práctica y prueba el verificador. No lo abras antes de terminar.

Trabaja en una carpeta temporal y la borra al salir. No usa red ni Docker.
"""
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

LAB = pathlib.Path(__file__).resolve().parent
CLASE = LAB.parents[1] / "clases/11-el-orquestador-cumple"
ENTORNO = {**os.environ, "PYTHONIOENCODING": "utf-8", "PYTHON": sys.executable}


def texto(ruta):
    return (LAB / ruta).read_text(encoding="utf-8")


BUCLE, FILTRO, SEPARADO = texto("solucion/bucle.py"), texto("solucion/filtro.py"), texto("solucion/separado.json")
RESPUESTAS = json.loads(texto("solucion/respuestas.json"))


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


def bloques(ruta):
    """Los bloques de código de un texto, sin la sangría que tengan por estar en una lista."""
    encontrados = re.findall(r"(?ms)^( *)```\w*\n(.*?)^ *```", ruta.read_text(encoding="utf-8"))
    return [re.sub(f"(?m)^{sangria}", "", bloque).strip("\n") for sangria, bloque in encontrados]


BUCLE_CORTO = '''def decidir(pedido, copias):
    faltan = pedido["spec"]["replicas"] - len(copias)
    return ["crear"] * faltan + ["borrar " + copia["nombre"] for copia in copias[:max(0, -faltan)]]
'''
BUCLE_WHILE = '''def decidir(pedido, copias):
    ordenes = []
    quedan = list(copias)
    while len(quedan) + len(ordenes) < pedido["spec"]["replicas"]:
        ordenes.append("crear")
    while len(quedan) > pedido["spec"]["replicas"]:
        ordenes.append(f"borrar {quedan.pop()['nombre']}")
    return ordenes
'''
FILTRO_CORTO = '''from leer import contenedores, heredado, propio, sacadas, tipo_de_filtro

def revisar(pod):
    malos = set()
    for uno in contenedores(pod):
        controles = {
            "runAsNonRoot": heredado(pod, uno, "runAsNonRoot") == True,
            "allowPrivilegeEscalation": propio(uno, "allowPrivilegeEscalation") == False,
            "capabilities": "ALL" in sacadas(uno),
            "seccompProfile": tipo_de_filtro(pod, uno) in {"RuntimeDefault", "Localhost"},
        }
        malos |= {campo for campo, bien in controles.items() if not bien}
    return sorted(malos)
'''
# En cada parte: el archivo, las entregas que valen y las que no, con el renglón que tiene que fallar.
PARTES = {
    "bucle": ("bucle.py", {
        "la solución": BUCLE,
        "borra las más viejas, sin if": BUCLE_CORTO,
        "con while": BUCLE_WHILE,
        "sin los if": cambiar(BUCLE, ("    if corren < pedidas:\n        for _ in range(pedidas - corren):\n            ord", "    for _ in range(pedidas - corren):\n        ord")),
    }, {
        "como viene": (texto("inicial/bucle.py"), "crea las que faltan"),
        "como viene, en inglés": (texto("inicial/bucle.en.py"), "borra las que sobran"),
        "crea una sola": (cambiar(BUCLE, ("range(pedidas - corren)", "range(1)")), "crea las que faltan"),
        "borra siempre la misma": (cambiar(BUCLE, ('copia["nombre"]', 'copias[-1]["nombre"]')), "borra las que sobran"),
        "borra las que quedan": (cambiar(BUCLE, ("copias[pedidas:]", "copias[:pedidas]")), "borra las que sobran"),
        "corrige imágenes": (cambiar(BUCLE, ("    return ordenes", '    ordenes += ["borrar " + c["nombre"] for c in copias if c["imagen"] != "calafate/catalogo:7"]\n    return ordenes')),
                             "cuenta copias"),
        "sin return": (cambiar(BUCLE, ("    return ordenes\n", "")), "crea las que faltan"),
        "sangría rota": (cambiar(BUCLE, ("    if corren > pedidas:", "   if corren > pedidas:")), "se puede abrir"),
    }),
    "respuestas": ("respuestas.json", {
        "la solución": json.dumps(RESPUESTAS),
        "sin tilde y con mayúscula": json.dumps({n: {"sí": "Si", "no": "No"}[r] for n, r in RESPUESTAS.items()}),
        "en inglés": json.dumps({n: {"sí": "yes", "no": "no"}[r] for n, r in RESPUESTAS.items()}),
    }, {
        "como viene": (texto("inicial/respuestas.json"), "pregunta 1"),
        "no es un objeto": ("[]", "se puede leer"),
        **{f"la {n} al revés": (json.dumps({**RESPUESTAS, n: "no" if r == "sí" else "sí"}), f"pregunta {n}.") for n, r in RESPUESTAS.items()},
    }),
    "filtro": ("filtro.py", {
        "la solución": FILTRO,
        "corto, con == y un conjunto": FILTRO_CORTO,
        "con comparaciones por separado": cambiar(FILTRO, (
            'if tipo_de_filtro(pod, contenedor) not in ("RuntimeDefault", "Localhost"):',
            'tipo = tipo_de_filtro(pod, contenedor)\n        if tipo != "RuntimeDefault" and tipo != "Localhost":'), ('if "ALL" not in', 'if not "ALL" in'),
            ("is not False", "!= False")),
    }, {
        "como viene": (texto("inicial/filtro.py"), "allowPrivilegeEscalation"),
        "como viene, en inglés": (texto("inicial/filtro.en.py"), "capabilities"),
        "busca el valor malo": (cambiar(FILTRO, ('"allowPrivilegeEscalation") is not False', '"allowPrivilegeEscalation") is True')), "allowPrivilegeEscalation"),
        "lo toma del Pod": (cambiar(FILTRO, ('propio(contenedor, "allow', 'heredado(pod, contenedor, "allow')), "allowPrivilegeEscalation"),
        "alcanza con sacar algo": (cambiar(FILTRO, ('"ALL" not in sacadas(contenedor)', "not sacadas(contenedor)")), "capabilities"),
        "solo Unconfined": (cambiar(FILTRO, ('not in ("RuntimeDefault", "Localhost")', '== "Unconfined"')), "seccompProfile"),
        "olvida Localhost": (cambiar(FILTRO, ('("RuntimeDefault", "Localhost")', '("RuntimeDefault",)')), "acepta un Pod"),
        "solo el primer contenedor": (cambiar(FILTRO, ("in contenedores(pod)", "in contenedores(pod)[:1]")), "mira cada contenedor"),
        "encadenado con elif": (cambiar(FILTRO, ("\n\n        if ", "\n        elif ")), "varias cosas juntas"),
        "return adentro": (cambiar(FILTRO, ("    return motivos", "        return motivos")), "mira cada contenedor"),
        "otro nombre": (cambiar(FILTRO, ('append("seccompProfile")', 'append("seccomp")')), "seccompProfile"),
        "rechaza siempre": (cambiar(FILTRO, ("motivos = []", 'motivos = ["capabilities"]')), "acepta un Pod"),
    }),
}


def mudar(*cambios, base=None):
    """Aplica cambios a una lista de objetos: (clase, nombre, función)."""
    datos = json.loads(base or SEPARADO)
    for clase, nombre, hacer in cambios:
        tocados = [uno for uno in datos["items"] if (uno["kind"], uno["metadata"]["name"]) == (clase, nombre)]
        assert tocados, f"no está: {clase} {nombre}"
        for uno in tocados:
            hacer(uno, datos["items"])
    return json.dumps(datos)


def a(espacio):
    return lambda uno, todos: uno["metadata"].update(namespace=espacio)


def sujeto(espacio):
    return lambda uno, todos: uno["subjects"][0].update(namespace=espacio)


def sacar(uno, todos):
    todos.remove(uno)


def verbos(lista):
    return lambda uno, todos: uno["rules"][0].update(verbs=lista)


def otra_cuenta(uno, todos):
    todos.append({**uno, "metadata": {**uno["metadata"], "namespace": "biblioteca"}})


INICIO = texto("inicial/separado.json")
ATADURA, PRESTAMOS = ("RoleBinding", "copias-lee-su-clave"), ("RoleBinding", "copias-lee-prestamos")
A_PRESTAMOS = [("ServiceAccount", "copias", a("prestamos")), ("Secret", "clave-copias", a("prestamos")), (*PRESTAMOS, sujeto("prestamos"))]
PARTES["separado"] = ("separado.json", {
    "la solución": SEPARADO,
    "otro nombre de espacio": SEPARADO.replace('"respaldo"', '"seguridad"'),
    "todo a prestamos": mudar(*A_PRESTAMOS, (*ATADURA, sacar), base=INICIO),
    "todo a prestamos, con las dos ataduras": mudar(*A_PRESTAMOS, (*ATADURA, a("prestamos")), (*ATADURA, sujeto("prestamos")), base=INICIO),
    "también muda al asistente y su clave": mudar(
        ("ServiceAccount", "copias", lambda uno, todos: todos.append({"apiVersion": "v1", "kind": "Namespace", "metadata": {"name": "agente"}})),
        ("Secret", "clave-modelo", a("agente")), ("ServiceAccount", "asistente", a("agente")),
        ("RoleBinding", "asistente-lee", sujeto("agente")), ("RoleBinding", "asistente-avisa", sujeto("agente"))),
}, {
    "como viene": (INICIO, "publicador ya no llega a clave-copias"),
    "solo el secreto": (mudar(("ServiceAccount", "copias", a("biblioteca")), (*ATADURA, sujeto("biblioteca")), (*PRESTAMOS, sujeto("biblioteca"))),
                        "publicador ya no llega a clave-prestamos"),
    "solo la cuenta": (mudar(("Secret", "clave-copias", a("biblioteca")), (*ATADURA, a("biblioteca"))), "publicador ya no llega a clave-copias"),
    "olvida la atadura de prestamos": (mudar((*PRESTAMOS, sujeto("biblioteca"))), "copias sigue leyendo"),
    "olvida el espacio de la atadura": (mudar((*ATADURA, a("biblioteca"))), "copias sigue leyendo"),
    "le saca crear a publicador": (mudar(("Role", "publicar", verbos(["get", "list", "delete"])), base=INICIO), "publicador sigue publicando"),
    "muda al asistente y olvida sus ataduras": (mudar(("ServiceAccount", "asistente", a("respaldo"))), "conservan lo suyo"),
    "le saca list a guardia": (mudar(("Role", "ver-la-lista", verbos([]))), "conservan lo suyo"),
    "a talleres, donde hay otra clave": (SEPARADO.replace('"kind": "Namespace", "metadata": { "name": "respaldo"', '"kind": "Namespace", "metadata": { "name": "extra"')
                                         .replace('"respaldo"', '"talleres"'), "ninguna cuenta llega"),
    "deja una cuenta copias al lado": (mudar(("ServiceAccount", "copias", otra_cuenta), (*PRESTAMOS, lambda uno, todos: uno["subjects"].append(
        {"kind": "ServiceAccount", "name": "copias", "namespace": "biblioteca"}))), "publicador ya no llega a clave-prestamos"),
    "sin crear el espacio": (mudar(("Namespace", "respaldo", sacar)), "se puede leer"),
    "el secreto dos veces": (mudar(("Secret", "clave-copias", otra_cuenta)), "están los cuatro secretos"),
    "sin el secreto": (mudar(("Secret", "clave-copias", sacar)), "están los cuatro secretos"),
    "todos los permisos a copias": (mudar(("ClusterRole", "leer-secretos", lambda uno, todos: todos.append({
        "apiVersion": "rbac.authorization.k8s.io/v1", "kind": "ClusterRoleBinding", "metadata": {"name": "todo"},
        "subjects": [{"kind": "ServiceAccount", "name": "copias", "namespace": "respaldo"}],
        "roleRef": {"kind": "ClusterRole", "name": "leer-secretos"}}))), "ninguna cuenta llega"),
    "JSON roto": (SEPARADO[:-5], "se puede leer"),
    "sin metadata en un objeto": ('{"items": [{"kind": "Role"}]}', "se puede leer"),
})


def main():
    with tempfile.TemporaryDirectory() as temporal:
        carpeta = pathlib.Path(temporal) / "orquestador"
        shutil.copytree(LAB / "inicial", carpeta)
        assert texto("inicial/separado.json") == texto("inicial/quien-puede.json"), "separado.json tiene que empezar igual"
        for nombre, contenido in (("bucle.py", BUCLE), ("filtro.py", FILTRO)):
            (carpeta / nombre).write_text(contenido, encoding="utf-8")

        # Las corridas de la parte 4, en orden. Se guardan las cuatro que publica la solución.
        def simular(*orden):
            return programa(carpeta, "simular.py", *orden)

        simular("empezar")
        simular("vuelta")
        salidas = [simular("vuelta")]
        simular("apagar", "catalogo-2")
        assert "creada   catalogo-4" in simular("vuelta")
        simular("cambiar", "catalogo-1", "calafate/catalogo:7-arreglo")
        salidas.append(simular("vuelta"))
        simular("apagar", "catalogo-1")
        salidas.append(simular("vuelta"))
        pedido = carpeta / "pedido.json"
        pedido.write_text(cambiar(pedido.read_text(encoding="utf-8"), ("catalogo:7", "catalogo:8")), encoding="utf-8")
        assert "nada que hacer" in simular("vuelta")
        simular("apagar", "catalogo-3")
        salidas += [simular("vuelta"), programa(carpeta, "mirar.py", "seis"), programa(carpeta, "mirar.py", "aparte")]
        for nombre in ("solucion-practica.md", "solucion-practica.en.md"):
            publicados = bloques(CLASE / nombre)
            for salida in salidas:
                assert salida in publicados, f"{nombre} no publica esta salida:\n{salida}"
            sin_marcas = re.sub(r"(?m)^ *#.*\n", "", BUCLE), re.sub(r"(?m)^ *#.*\n", "", FILTRO)
            for bloque in (uno for uno in publicados if uno.lstrip().startswith("if ")):
                assert any(bloque in uno for uno in sin_marcas), f"{nombre}: otro programa"

        # puede.py contesta las preguntas sobre la API como la solución.
        for numero, pedida in {"1": "celia list pods prestamos", "2": "celia get secrets biblioteca", "3": "copias get secrets talleres",
                               "4": "asistente update configmaps biblioteca", "5": "publicador get secrets biblioteca",
                               "9": "publicador create pods prestamos"}.items():
            assert programa(carpeta, "puede.py", "quien-puede.json", *pedida.split()).startswith(RESPUESTAS[numero]), numero

        # Los archivos que muestran la lectura 3 y el error plantado dan lo que dice el texto.
        for idioma in ("", ".en"):
            faro = json.loads(bloques(CLASE / f"lectura-3{idioma}.md")[0])
            tambo = {**faro, "securityContext": {"runAsNonRoot": True, "seccompProfile": {"type": "RuntimeDefault"}},
                     "containers": [{"name": "carga", "securityContext": {"capabilities": {"drop": ["ALL"]}}}]}
            for nombre, spec, campo in (("mareas", faro, "seccompProfile"), ("planilla", tambo, "allowPrivilegeEscalation")):
                (carpeta / f"{nombre}.json").write_text(json.dumps({"kind": "Pod", "spec": spec}), encoding="utf-8")
                assert programa(carpeta, "mirar.py", f"{nombre}.json").split(None, 1)[1] == f"rechazado: {campo}"

        # El verificador, parte por parte.
        def comprobar(*parte):
            return correr(carpeta, "sh", str(LAB / "check.sh"), ".", *parte)

        for parte, (archivo, buenos, malos) in PARTES.items():
            for nombre, entrega in buenos.items():
                (carpeta / archivo).write_text(entrega, encoding="utf-8")
                codigo, salida = comprobar(parte)
                assert codigo == 0 and "FALLA" not in salida and salida.endswith("Todo bien.\n"), f"{parte}: rechazó {nombre}:\n{salida}"
            for nombre, (entrega, motivo) in malos.items():
                (carpeta / archivo).write_text(entrega, encoding="utf-8")
                codigo, salida = comprobar(parte)
                assert codigo == 1 and any(r.startswith("FALLA") and motivo in r for r in salida.splitlines()), f"{parte}, {nombre}:\n{salida}"
            (carpeta / archivo).write_text(next(iter(buenos.values())), encoding="utf-8")
            print(f"bien   {parte}: {len(buenos)} entregas válidas pasan y {len(malos)} que no cumplen se rechazan")

        codigo, salida = comprobar()
        assert codigo == 0, salida
        for malo in (("otra",), ("bucle", "filtro")):
            assert comprobar(*malo)[0] == 1
    print("Todo bien.")


if __name__ == "__main__":
    main()
