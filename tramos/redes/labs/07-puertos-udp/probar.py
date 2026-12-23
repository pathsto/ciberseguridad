"""Mantenimiento: extrae los programas de la clase, los corre y prueba check.sh.

Las salidas que publica solucion-practica.md tienen que ser las de esta corrida,
salvo los puertos que elige el sistema.
"""
import re
import signal
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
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
    texto = re.sub(r"pid=\d+", "pid=PID", texto)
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

    def correr(*args, codigo=False):
        r = subprocess.run([sys.executable, *args], cwd=dir_, text=True, timeout=60,
                           stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        return r.stdout + (f"código de salida: {r.returncode}\n" if codigo else "")

    salidas = []

    def mostrar(titulo, texto, publicada=True):
        print(f"\n--- {titulo}\n{texto}", end="", flush=True)
        if publicada:
            salidas.append((titulo, texto))

    print(sys.version, flush=True)
    subprocess.run(["uname", "-srm"])

    # Dos programas que hablan.
    p, primera = arrancar("servidor_1.py", PUERTO)
    for i in range(3):
        mostrar(f"cliente_1, vez {i + 1}", correr("cliente_1.py", PUERTO, "a1 2 pizzas"), i == 0)
    mostrar("segundo servidor", correr("servidor_1.py", PUERTO).splitlines()[-1] + "\n")
    mostrar("ss", subprocess.run(["ss", "-Hlunp", f"sport = :{PUERTO}"], text=True, capture_output=True).stdout)
    web = subprocess.Popen([sys.executable, "-m", "http.server", PUERTO, "--bind", "127.0.0.1"], cwd=dir_,
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    curl = subprocess.run(["curl", "-sI", "--retry", "10", "--retry-connrefused", "--retry-delay", "1",
                           f"http://127.0.0.1:{PUERTO}/"], text=True, capture_output=True, timeout=30)
    assert " 200 " in curl.stdout.splitlines()[0], curl
    assert "van 4" in correr("cliente_1.py", PUERTO, "a1 2 pizzas")
    web.terminate()
    web.wait()
    print("http.server y la cocina contestan a la vez en el mismo número: bien")
    salida = cerrar(p, primera)
    mostrar("servidor_1", "".join(x for x in salida.splitlines(True) if "anotados: 4" not in x))

    # Nadie escucha, y alguien escucha y no contesta.
    for cliente in ("cliente_1.py", "cliente_2.py"):
        mostrar(f"{cliente}, nadie escucha", correr(cliente, PUERTO, "a1 2 pizzas"))
        p, primera = arrancar("servidor_2.py", PUERTO, "pierde-pedido")
        mostrar(f"{cliente}, no contestan", correr(cliente, PUERTO, "a1 2 pizzas"))
        cerrar(p, primera)
        p, primera = arrancar("servidor_2.py", PUERTO)
        mostrar(f"{cliente}, contestan", correr(cliente, PUERTO, "a1 2 pizzas"), False)
        cerrar(p, primera)

    # Reintentos.
    for servidor in ("servidor_2.py", "servidor_3.py"):
        for regla in ("normal", "pierde-pedido", "pierde-respuesta"):
            publicada = servidor == "servidor_2.py" or regla == "pierde-respuesta"
            p, primera = arrancar(servidor, PUERTO, regla)
            mostrar(f"cliente_3 con {servidor} {regla}", correr("cliente_3.py", PUERTO, "a1 2 pizzas", codigo=True), publicada)
            mostrar(f"{servidor} {regla}", cerrar(p, primera), publicada and regla != "normal")
    mostrar("cliente_3, nadie escucha", correr("cliente_3.py", PUERTO, "a1 2 pizzas", codigo=True))

    # Paso 6 de la parte 4: con 3 segundos de espera, dos pérdidas distintas y la misma pantalla.
    (dir_ / "cliente_3s.py").write_text(es["cliente_3.py"].replace("s.settimeout(1)", "s.settimeout(3)"), "utf-8")
    p, primera = arrancar("servidor_2.py", PUERTO, "pierde-respuesta")
    una = correr("cliente_3s.py", PUERTO, "a1 2 pizzas", codigo=True)
    mostrar("espera de 3 s, pierde-respuesta", una)
    mostrar("servidor_2.py, espera de 3 s", cerrar(p, primera))
    p, primera = arrancar("servidor_2.py", PUERTO, "pierde-pedido")
    c = subprocess.Popen([sys.executable, "cliente_3s.py", PUERTO, "a1 2 pizzas"], cwd=dir_, text=True,
                         stdout=subprocess.PIPE)
    primera += p.stdout.readline()  # ya descartó el primer envío de a1
    correr("cliente_1.py", PUERTO, "b7 1 empanada")
    otra = c.communicate(timeout=30)[0] + f"código de salida: {c.returncode}\n"
    mostrar("espera de 3 s, pierde-pedido y otro mostrador", otra)
    mostrar("servidor_2.py con otro mostrador", cerrar(p, primera))
    assert una == otra, "las dos pantallas tenían que ser iguales"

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

    malas = {
        "servidor sin memoria": {"servidor_3.py": es["servidor_2.py"]},
        "cliente sin reintentos": {"cliente_3.py": es["cliente_2.py"]},
        "cliente que cambia el mensaje": {"cliente_3.py": es["cliente_3.py"].replace(
            "s.send(pedido.encode())", "s.send(f'{intento}{pedido}'.encode())")},
        "servidor que recuerda solo el último": {"servidor_3.py": es["servidor_3.py"].replace(
            "        while True:\n", "        total = 0\n        while True:\n").replace(
            "                respuestas[ident] = f\"anotado {ident}, van {len(respuestas) + 1}\"\n",
            "                total += 1\n                respuestas.clear()\n"
            "                respuestas[ident] = f\"anotado {ident}, van {total}\"\n")},
        "servidor que mira el texto": {"servidor_3.py": es["servidor_3.py"].replace(
            'ident, _, pedido = datos.decode(errors="replace").partition(" ")',
            '_, _, ident = datos.decode(errors="replace").partition(" "); pedido = ident')},
    }
    for motivo, cambios in malas.items():
        assert all(cambios[n] != es[n] for n in cambios), motivo
    # Cada corrida usa puertos libres propios: van todas a la vez.
    with ThreadPoolExecutor() as a_la_vez:
        buena = a_la_vez.submit(check, {})
        corridas = {motivo: a_la_vez.submit(check, cambios) for motivo, cambios in malas.items()}
    codigo, salida = buena.result()
    print("\n--- check.sh con la solución\n" + salida)
    assert codigo == 0
    for motivo, corrida in corridas.items():
        codigo, salida = corrida.result()
        assert codigo != 0 and "FALLA" in salida, motivo
        print("check.sh rechaza:", motivo, flush=True)

if problemas:
    sys.exit("\n".join(problemas))
print("Las salidas publicadas coinciden con esta corrida.")
