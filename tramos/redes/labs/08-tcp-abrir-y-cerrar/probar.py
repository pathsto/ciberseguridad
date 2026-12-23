"""Mantenimiento: comprueba cuentas, rondas y salidas de la clase 8. Lo llama probar.sh.

  cuentas    las tablas publicadas y los recorridos, por otro camino que tcp.py
  resolver   contesta la ronda de trabajo/ sin usar tcp.py
  observar   corre los programas publicados en 127.0.0.1 y compara sus salidas
"""
import os
import re
import signal
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

modo, lab = sys.argv[1], Path(sys.argv[2])
clase = lab.parent.parent / "clases" / "08-tcp-abrir-y-cerrar"
PUERTO = "20008"


def texto(nombre):
    return (clase / nombre).read_text("utf-8")


def tcp(*args):
    r = subprocess.run([sys.executable, "-I", "tcp.py", *args], text=True, capture_output=True, timeout=30)
    return r.stdout + r.stderr


# --- Los números, contados de otra forma: byte por byte en una lista por sentido


def contar(eventos, inicial):
    """eventos: (quién, tipo, datos). Devuelve seq y ack de cada uno."""
    ocupados = {quien: [] for quien in inicial}
    otro = dict(zip(inicial, reversed(list(inicial))))
    filas = []
    for quien, tipo, datos in eventos:
        seq = inicial[quien] + len(ocupados[quien])
        ack = None if tipo == "SYN" else inicial[otro[quien]] + len(ocupados[otro[quien]])
        ocupados[quien] += ["señal"] * (tipo[:3] in ("SYN", "FIN")) + ["byte"] * datos
        filas.append((seq, ack))
    return filas


def filas_de(salida):
    """(n, de, tipo, seq, ack, datos) de la tabla que escribe tcp.py."""
    return [(int(n), de, tipo, seq, ack, int(datos)) for n, de, tipo, seq, ack, datos in re.findall(
        r"^ *(\d+)  (\w+) +\w+ +(SYN\+ACK|FIN\+ACK|SYN|ACK|datos) +(\S+) +(\S+) +(\d+)$", salida, re.M)]


def cuentas():
    for caso, inicial in (("clase", {"estudio": 1000, "fonoteca": 5000}),
                          ("practica", {"estudio": 7300, "fonoteca": 42000})):
        salida = tcp("numeros", f"casos/{caso}.txt")
        filas = filas_de(salida)
        esperadas = contar([(de, tipo, datos) for _, de, tipo, _, _, datos in filas], inicial)
        assert [(s, a) for *_, s, a, _ in filas] == [(str(s), "-" if a is None else str(a)) for s, a in esperadas], salida
        estados = dict(re.findall(r"^ *(\d+)  ((?:[A-Z]|\(nada).*\S)$", salida.split("Estado")[1], re.M))
        if caso == "practica":
            for sufijo in ("", ".en"):
                assert salida.strip() in texto(f"solucion-practica{sufijo}.md"), f"la tabla de la parte 2{sufijo}"
            continue
        for sufijo, nombres, nada in (("", ("estudio", "fonoteca"), "nada"), (".en", ("studio", "library"), "nothing")):
            es_en = dict(zip(nombres, ("estudio", "fonoteca")))
            publicadas = []
            for lectura in ("lectura-1", "lectura-3"):
                for linea in texto(f"{lectura}{sufijo}.md").splitlines():
                    celdas = [c.strip() for c in linea.strip("|").split("|")]
                    if celdas[0].isdigit():
                        publicadas.append(celdas)
            assert [int(c[0]) for c in publicadas] == list(range(1, 12)), publicadas
            for celdas, (n, de, tipo, seq, ack, datos) in zip(publicadas, filas):
                assert (es_en[celdas[1]], celdas[3], celdas[4]) == (de, seq, ack), celdas
                if n < 8:
                    assert int(celdas[5]) == datos and (tipo == "datos" or celdas[2] == tipo), celdas
                else:
                    limpio = " ".join(c.strip("`").replace(nada, "(nada)") for c in celdas[5:])
                    assert celdas[2] == tipo and limpio == " ".join(estados[str(n)].split()), (celdas, estados[str(n)])

    esperado = {  # (abierto, cerrado): lo que ve el programa
        "completa": ("aceptada", "rechazada"), "sin-vuelta": ("silencio", "silencio"),
        "dos-routers": ("silencio", "silencio"), "sin-ida": ("silencio", "silencio")}
    reparacion = {"sin-vuelta": ("equipo fonoteca", "0.0.0.0/0 via 192.168.40.1"),
                  "dos-routers": ("router r2", "192.168.30.0/24 via 10.40.0.1"),
                  "sin-ida": ("router r1", "192.168.40.0/24 via 10.40.0.2")}
    for red, finales in esperado.items():
        for puerto, final in zip(("20008", "20009"), finales):
            salida = tcp("conectar", f"redes/{red}.txt", "estudio", "fonoteca", puerto)
            assert final in re.search(r"ve: (.*)", salida)[1], salida
            assert ("SYN-RECV" in salida) == (red == "dos-routers" and puerto == "20008"), salida
            assert ("aviso" in salida.split("ss en")[0]) == (red == "sin-ida"), salida
            for sufijo in ("", ".en"):
                bloque = salida.split("\n\nCalculado")[0].strip()
                if red in ("sin-vuelta", "dos-routers") and puerto == "20008":
                    assert bloque in texto(f"solucion-practica{sufijo}.md"), f"falta {red} {puerto} en la solución{sufijo}"
        if red in reparacion:
            equipo, ruta = reparacion[red]
            original = Path(f"redes/{red}.txt").read_text("utf-8")
            reparada = original.replace(f"{equipo}\n", f"{equipo}\n  ruta {ruta}\n")
            assert reparada != original
            Path("redes/copia.txt").write_text(reparada, "utf-8")
            assert "aceptada" in tcp("conectar", "redes/copia.txt", "estudio", "fonoteca", "20008"), red
            assert "rechazada" in tcp("conectar", "redes/copia.txt", "estudio", "fonoteca", "20009"), red
            for sufijo in ("", ".en"):
                assert f"ruta {ruta}" in texto(f"solucion-practica{sufijo}.md"), f"la reparación de {red}{sufijo}"

    # Errores de uso: un mensaje, no una traza.
    for args in (("numeros", "no-existe.txt"), ("conectar", "redes/completa.txt", "estudio", "otro", "20008"),
                 ("conectar", "redes/completa.txt", "estudio", "fonoteca", "web"), ()):
        assert "Traceback" not in tcp(*args), args
    # La cuenta da la vuelta en 2^32.
    Path("casos/vuelta.txt").write_text(f"inicial a {2**32 - 3}\ninicial b 7\na manda 10\na cierra\nb cierra\n", "utf-8")
    assert [f[4] for f in filas_de(tcp("numeros", "casos/vuelta.txt"))][4] == "8", tcp("numeros", "casos/vuelta.txt")
    print("Tablas, recorridos y reparaciones: bien.")


def resolver():
    ronda = Path("trabajo/ronda.txt").read_text("utf-8")
    filas = filas_de(ronda)
    inicial = {filas[0][1]: int(filas[0][3]), filas[1][1]: int(filas[1][3])}
    numeros = contar([(de, tipo, datos) for _, de, tipo, _, _, datos in filas], inicial)
    primero = next(de for _, de, tipo, *_ in filas if tipo == "FIN+ACK")
    salida = []
    for linea in Path("trabajo/respuestas.txt").read_text("utf-8").splitlines():
        if re.match(r"\d", linea):
            n, campo = re.match(r"(\d+)\.(seq|ack)", linea).groups()
            linea = f"{n}.{campo} = {numeros[int(n) - 1][campo == 'ack']}"
        elif linea.startswith("time-wait"):
            linea = f"time-wait = {primero}"
        salida.append(linea)
    Path("trabajo/respuestas.txt").write_text("\n".join(salida) + "\n", "utf-8")


# --- Las consolas y los programas, de verdad

BLOQUE = re.compile(r"^ *```python\n *# ([^\n]+)\n(.*?)^ *```$", re.M | re.S)


def bloques(archivo):
    hallados = {}
    for nombre, cuerpo in BLOQUE.findall(texto(archivo)):
        margen = len(cuerpo) - len(cuerpo.lstrip(" ")) if not nombre.endswith(".py") else 0
        hallados[nombre] = "\n".join(linea[margen:] for linea in cuerpo.splitlines()) + "\n"
    return hallados


def normal(salida):
    """Sin puertos ni PID elegidos por el sistema, sin alineación y sin orden de renglones."""
    salida = salida.replace("PortProcess", "Port Process")
    salida = re.sub(r"pid=(\d+|PID)", "pid=PID", salida)
    salida = re.sub(r"timewait,\d+sec", "timewait,SEGUNDOSsec", salida)
    salida = re.sub(r"\b(?!200(?:08|09|10)\b)[1-6]\d{4}\b", "PUERTO", salida)
    return sorted(" ".join(linea.split()) for linea in salida.splitlines() if linea.strip())


class Consola:
    """Una consola interactiva de Python, como la que abre quien estudia."""

    def __init__(self):
        self.p = subprocess.Popen([sys.executable, "-iqu"], text=True, stdin=subprocess.PIPE,
                                  stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        self.n = 0

    def escribir(self, codigo):
        self.n += 1
        marca = f"@@{self.n}"
        self.p.stdin.write(codigo + f"print('{marca}')\n")
        self.p.stdin.flush()
        salida = ""
        while marca not in salida:
            linea = self.p.stdout.readline()
            assert linea, salida
            salida += linea
        limpia = [re.sub(r"^(>>> |\.\.\. )+", "", x) for x in salida.splitlines()]
        limpia = [x for x in limpia if x and marca not in x]
        if any(x.startswith("Traceback") for x in limpia):  # se publica solo el último renglón
            corte = next(i for i, x in enumerate(limpia) if x.startswith("Traceback"))
            error = next(i for i in range(corte, len(limpia)) if re.match(r"\w*(Error|timeout)", limpia[i]))
            limpia = limpia[:corte] + limpia[error:]
        time.sleep(0.2)
        return "\n".join(limpia) + "\n"

    def cerrar(self):
        self.p.stdin.write("exit()\n")
        self.p.stdin.close()
        self.p.wait(10)


def observar():
    es = bloques("practica.md")
    assert bloques("practica.en.md") == es, "los programas en inglés no son los mismos"
    solucion = bloques("solucion-practica.md")
    assert bloques("solucion-practica.en.md") == solucion, "los de la solución tampoco"
    funcion = re.search(r"^mirar\(\) .*$", texto("practica.md"), re.M)[0]
    assert funcion in texto("practica.en.md")
    salidas = []

    def mostrar(titulo, salida):
        print(f"\n--- {titulo}\n{salida}", end="", flush=True)
        salidas.append((titulo, salida))
        return salida

    def bash(orden):
        return subprocess.run(["bash", "-c", f"{funcion}\n{orden}"], text=True, capture_output=True, timeout=20).stdout

    def mirar(titulo, puerto=PUERTO):
        return mostrar(f"mirar: {titulo}", bash(f"mirar {puerto}"))

    print(sys.version, flush=True)
    subprocess.run(["uname", "-srm"])
    subprocess.run(["ss", "-V"])

    def consolas():
        fonoteca, estudio = Consola(), Consola()
        assert fonoteca.escribir(es["fonoteca 1"]).strip() == ""
        mirar("la fonoteca escucha")
        mostrar("estudio 1", estudio.escribir(es["estudio 1"]))
        mirar("nadie llamó a accept")
        mostrar("fonoteca 2", fonoteca.escribir(es["fonoteca 2"]))
        mostrar("s.recv(100)", estudio.escribir("s.recv(100)\n"))
        mirar("atendida")
        vacio = mirar("20009, antes", "20009")
        empezo = time.monotonic()
        mostrar("estudio 2", estudio.escribir(es["estudio 2"]))
        print(f"(tardó {time.monotonic() - empezo - 0.2:.3f} s)")
        assert mirar("20009, después", "20009") == vacio

        estudio.escribir("s.close()\n")
        mirar("cerró el estudio")
        mostrar("fonoteca 3", fonoteca.escribir(es["fonoteca 3"]))
        mirar("cerraron los dos, primero el estudio")
        mostrar("reloj", bash(f"ss -tano 'sport = :{PUERTO} or dport = :{PUERTO}'"))
        assert fonoteca.escribir(es["fonoteca 4"]).strip() == "", "el TIME-WAIT del estudio no tenía que molestar"
        assert estudio.escribir(es["estudio 3"]).strip() == ""
        mostrar("fonoteca 5", fonoteca.escribir(es["fonoteca 5"]))
        mostrar("estudio 4", estudio.escribir(es["estudio 4"]))
        cierre = time.monotonic()
        mirar("cerraron los dos, primero la fonoteca")
        mostrar("fonoteca 4, otra vez", fonoteca.escribir(es["fonoteca 4"].split("escucha.listen")[0]))
        # Linux pide SO_REUSEADDR en los dos sockets: el que dejó el TIME-WAIT y el nuevo.
        con_opcion = es["fonoteca 6"].split("escucha.listen")[0]
        error = mostrar("fonoteca 6, enseguida", fonoteca.escribir(con_opcion))
        while "Error" in error:
            assert time.monotonic() - cierre < 120
            time.sleep(1)
            error = fonoteca.escribir(con_opcion)
        segundos = time.monotonic() - cierre
        print(f"\nEl bind volvió a andar a los {segundos:.0f} s")
        assert 55 < segundos < 70
        assert fonoteca.escribir(es["fonoteca 6"]).strip() == ""
        assert estudio.escribir(es["estudio 3"]).strip() == ""
        fonoteca.escribir(es["fonoteca 5"])
        estudio.escribir(es["estudio 4"])
        mirar("otra vez primero la fonoteca, con la opción")
        assert fonoteca.escribir(es["fonoteca 6"]).strip() == "", "con la opción en los dos tenía que andar"
        fonoteca.escribir("escucha.close()\n")
        # SO_REUSEADDR no deja que dos sockets escuchen a la vez en el mismo puerto.
        dos = fonoteca.escribir("".join(
            f"{x} = socket.socket()\n{x}.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)\n"
            f"{x}.bind(('127.0.0.1', {PUERTO}))\n{x}.listen()\n" for x in "ab") + "a.close(); b.close()\n")
        assert "Address already in use" in dos, dos
        fonoteca.cerrar()
        estudio.cerrar()

    with tempfile.TemporaryDirectory() as tmp:
        dir_ = Path(tmp)
        programas = {n: f"# {n}\n{c}" for n, c in (es | solucion).items() if n.endswith(".py")}
        assert set(programas) == {"servidor_1.py", "cliente_1.py", "servidor_2.py"}, set(programas)
        for nombre, cuerpo in programas.items():
            (dir_ / nombre).write_text(cuerpo, "utf-8")

        def atender(servidor, titulo, esperar, puerto):
            p = subprocess.Popen([sys.executable, "-u", servidor, puerto], cwd=dir_, text=True,
                                 stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
            escrito = p.stdout.readline()
            for _ in range(3):
                r = subprocess.run([sys.executable, "cliente_1.py", puerto], cwd=dir_, text=True, capture_output=True, timeout=20)
                assert r.stdout == "disponible\n", r
            time.sleep(0.3)
            if esperar:
                mirar(f"{titulo}, tres clientes", puerto)
                time.sleep(65)
                mirar(f"{titulo}, después de un minuto", puerto)
            else:  # quién cierra primero es una carrera: no se publica la salida
                ahora = bash(f"mirar {puerto}")
                print(f"\n--- {titulo}, tres clientes\n{ahora}", end="")
                assert "CLOSE-WAIT" not in ahora and 3 <= ahora.count("TIME-WAIT") <= 6 and "LISTEN" in ahora, ahora
            p.send_signal(signal.SIGINT)
            escrito += p.communicate(timeout=10)[0]
            time.sleep(0.3)
            if esperar:
                assert "CLOSE-WAIT" not in bash(f"mirar {puerto}"), bash(f"mirar {puerto}")
                print("\ndespués de Ctrl+C:\n" + bash(f"mirar {puerto}"), end="")
            return escrito

        def check(cuerpo):
            with tempfile.TemporaryDirectory() as otra:
                archivo = Path(otra) / "servidor.py"
                archivo.write_text(cuerpo, "utf-8")
                r = subprocess.run(["bash", str(lab / "check.sh"), "servidor", str(archivo)], text=True,
                                   capture_output=True, timeout=200)
                return r.returncode, r.stdout + r.stderr

        malo, bueno = programas["servidor_1.py"], programas["servidor_2.py"]

        def cambiar(cuerpo, *pares):
            for a, b in pares:
                assert cuerpo.count(a) == 1, (a, cuerpo.count(a))
                cuerpo = cuerpo.replace(a, b)
            return cuerpo

        enviar = '                    conexion.sendall(b"disponible")\n'
        aviso = '                print("un cliente falló:", error, flush=True)\n'
        rechazadas = {
            "el de la falla": malo,
            "sin la lista, pero sin cerrar": cambiar(malo, ("            conexiones.append(conexion)\n", "")),
            "cierra solo si contestó": cambiar(malo, (enviar, enviar + "                    conexion.close()\n")),
            "cierra adentro del if, y si falla": cambiar(
                malo, (enviar, enviar + "                    conexion.close()\n"), (aviso, aviso + "                conexion.close()\n")),
            "se cae si le cortan de golpe": cambiar(bueno, ("except OSError as error:", "except TimeoutError as error:")),
            "cierra el socket que escucha": cambiar(malo, (enviar, enviar + "                    escucha.close()\n")),
            "cierra antes de contestar": cambiar(malo, ("                if pedido:\n", "                conexion.close()\n                if pedido:\n")),
            "contesta otra cosa": bueno.replace('b"disponible"', 'b"prestado"'),
        }
        aceptadas = {
            "la solución": bueno,
            "con finally": cambiar(malo, ("            conexiones.append(conexion)\n", ""),
                                   (aviso, aviso + "            finally:\n                conexion.close()\n")),
            "espera a que el cliente cierre": cambiar(malo, (enviar, enviar + "                    conexion.recv(100)\n"),
                                                      (aviso, aviso + "            conexion.close()\n")),
        }
        # Las esperas largas van a la vez, cada una en su puerto.
        with ThreadPoolExecutor(14) as a_la_vez:
            a_mano = a_la_vez.submit(consolas)
            primero = a_la_vez.submit(atender, "servidor_1.py", "servidor_1", True, "20010")
            segundo = a_la_vez.submit(atender, "servidor_2.py", "servidor_2", False, "20011")
            corridas = {n: a_la_vez.submit(check, c) for n, c in (rechazadas | aceptadas).items()}
        mostrar("servidor_1.py", primero.result())
        segundo.result()
        a_mano.result()
        for nombre, corrida in corridas.items():
            codigo, salida = corrida.result()
            print(f"check.sh servidor, {nombre}: sale con {codigo}", flush=True)
            if nombre in aceptadas:
                assert codigo == 0, salida
            else:
                assert codigo != 0 and "FALLA" in salida, salida
        mostrar("check.sh servidor", corridas["la solución"].result()[1])

    problemas = []
    for archivo in ("solucion-practica.md", "solucion-practica.en.md"):
        publicadas = [normal(b) for b in re.findall(r"^```text\n(.*?)^```$", texto(archivo), re.M | re.S)]
        problemas += [f"{archivo} no trae la salida de «{titulo}»" for titulo, salida in salidas
                      if normal(salida) not in publicadas]
    if problemas:
        sys.exit("\n".join(problemas))
    print("\nLas salidas publicadas coinciden con esta corrida.")


os.environ["LC_ALL"] = "C.UTF-8"
{"cuentas": cuentas, "resolver": resolver, "observar": observar}[modo]()
