"""Mantenimiento: extrae los programas de la clase, los corre y prueba check.sh.

Las salidas que publica solucion-practica.md tienen que ser las de esta corrida,
salvo los puertos que elige el sistema.
"""
import re
import signal
import socket
import subprocess
import sys
import tempfile
from pathlib import Path

lab = Path(sys.argv[1])
clase = lab.parent.parent / "clases" / "07-puertos-sockets-udp"
PUERTO = "20007"
BLOQUE = re.compile(r"^```python\n# (\w+\.py)\n(.*?)^```$", re.M | re.S)
problemas = []


def programas(sufijo):
    hallados = {}
    for archivo in ("lectura-1", "solucion-practica"):
        for nombre, cuerpo in BLOQUE.findall((clase / f"{archivo}{sufijo}.md").read_text("utf-8")):
            hallados[nombre] = f"# {nombre}\n{cuerpo}"
    return hallados


def normal(texto):
    return re.sub(r"\b(?!20007\b)[1-6]\d{4}\b", "PUERTO", texto)


with tempfile.TemporaryDirectory() as tmp:
    dir_ = Path(tmp)
    es = programas("")
    esperados = {"servidor_1.py", "cliente_1.py", "cliente_2.py", "servidor_2.py", "cliente_3.py", "servidor_3.py"}
    assert set(es) == esperados, set(es)
    assert programas(".en") == es, "los programas en inglés no son los mismos"
    for nombre, cuerpo in es.items():
        (dir_ / nombre).write_text(cuerpo, "utf-8")

    def arrancar(*args):
        p = subprocess.Popen([sys.executable, "-u", *args], cwd=dir_, text=True,
                             stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        return p, p.stdout.readline()

    def cerrar(p, primera):
        p.send_signal(signal.SIGINT)
        return primera + p.communicate(timeout=10)[0]

    def correr(*args):
        r = subprocess.run([sys.executable, *args], cwd=dir_, text=True, timeout=60,
                           stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        return r.stdout + f"código de salida: {r.returncode}\n"

    salidas = []

    def mostrar(titulo, texto):
        print(f"\n--- {titulo}\n{texto}", end="", flush=True)
        salidas.append((titulo, texto))

    print(sys.version, flush=True)
    subprocess.run(["uname", "-srm"])

    # Dos programas que hablan.
    p, primera = arrancar("servidor_1.py", PUERTO)
    for i in range(3):
        mostrar(f"cliente_1, vez {i + 1}", correr("cliente_1.py", PUERTO, "a1 2 pizzas"))
    mostrar("segundo servidor", correr("servidor_1.py", PUERTO).splitlines()[-2] + "\n")
    mostrar("ss", subprocess.run(["ss", "-Hlun", f"sport = :{PUERTO}"], text=True, capture_output=True).stdout)
    with socket.socket() as tcp:
        tcp.bind(("127.0.0.1", int(PUERTO)))
        tcp.listen()
        print("TCP y UDP en el mismo número: bien")
    mostrar("servidor_1", cerrar(p, primera))

    # Nadie escucha, y alguien escucha y no contesta.
    for cliente in ("cliente_1.py", "cliente_2.py"):
        mostrar(f"{cliente}, nadie escucha", correr(cliente, PUERTO, "a1 2 pizzas"))
        p, primera = arrancar("servidor_2.py", PUERTO, "pierde-pedido")
        mostrar(f"{cliente}, no contestan", correr(cliente, PUERTO, "a1 2 pizzas"))
        cerrar(p, primera)
        p, primera = arrancar("servidor_2.py", PUERTO)
        mostrar(f"{cliente}, contestan", correr(cliente, PUERTO, "a1 2 pizzas"))
        cerrar(p, primera)

    # Reintentos.
    for servidor in ("servidor_2.py", "servidor_3.py"):
        for regla in ("normal", "pierde-pedido", "pierde-respuesta"):
            p, primera = arrancar(servidor, PUERTO, regla)
            mostrar(f"cliente_3 con {servidor} {regla}", correr("cliente_3.py", PUERTO, "a1 2 pizzas"))
            mostrar(f"{servidor} {regla}", cerrar(p, primera))
    mostrar("cliente_3, nadie escucha", correr("cliente_3.py", PUERTO, "a1 2 pizzas"))

    for archivo in ("solucion-practica.md", "solucion-practica.en.md"):
        texto = normal((clase / archivo).read_text("utf-8"))
        for titulo, salida in salidas:
            if normal(salida).strip() not in texto:
                problemas.append(f"{archivo} no trae la salida de «{titulo}»")

    # check.sh acepta la solución y rechaza versiones que no cumplen.
    def check(cambios):
        with tempfile.TemporaryDirectory() as otra:
            for nombre in ("servidor_3.py", "cliente_3.py"):
                (Path(otra) / nombre).write_text(cambios.get(nombre, es[nombre]), "utf-8")
            r = subprocess.run(["sh", str(lab / "check.sh"), otra], text=True, capture_output=True, timeout=200)
            return r.returncode, r.stdout + r.stderr

    codigo, salida = check({})
    print("\n--- check.sh con la solución\n" + salida)
    assert codigo == 0
    for motivo, cambios in {
        "servidor sin memoria": {"servidor_3.py": es["servidor_2.py"]},
        "cliente sin reintentos": {"cliente_3.py": es["cliente_2.py"]},
        "cliente que cambia el mensaje": {"cliente_3.py": es["cliente_3.py"].replace(
            "s.send(pedido.encode())", "s.send(f'{intento}{pedido}'.encode())")},
        "servidor que mira el texto": {"servidor_3.py": es["servidor_3.py"].replace(
            'ident, _, pedido = datos.decode(errors="replace").partition(" ")',
            '_, _, ident = datos.decode(errors="replace").partition(" "); pedido = ident')},
    }.items():
        assert all(cambios[n] != es[n] for n in cambios), motivo
        codigo, salida = check(cambios)
        assert codigo != 0 and "FALLA" in salida, motivo
        print("check.sh rechaza:", motivo, flush=True)

if problemas:
    sys.exit("\n".join(problemas))
print("Las salidas publicadas coinciden con esta corrida.")
