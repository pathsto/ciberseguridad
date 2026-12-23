"""Mantenimiento: corre la práctica con el lector publicado en la solución y prueba el verificador.

Las salidas que publica solucion-practica.md tienen que ser las de esta corrida.
"""
import re
import shutil
import sqlite3
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

lab = Path(__file__).resolve().parent
clase = lab.parent.parent / "clases" / "02-una-misma-forma"
problemas = []


def texto(nombre):
    return (clase / nombre).read_text("utf-8")


def bloques(nombre, lenguaje):
    return re.findall(rf"^```{lenguaje}\n(.*?)^```$", texto(nombre), re.M | re.S)


def correr(carpeta, *args):
    r = subprocess.run([sys.executable, "-B", "-X", "utf8", *args], cwd=carpeta, encoding="utf-8", timeout=100,
                       stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    return r.returncode, r.stdout


inicial = (lab / "inicial" / "lectores.py").read_text("utf-8")
corte = inicial.index("def leer_texto(")
fin = inicial.index("LECTORES = {")
solucion = next(b for b in bloques("solucion-practica.md", "python") if b.startswith("def leer_texto("))
if solucion not in bloques("solucion-practica.en.md", "python"):
    problemas.append("la solución en inglés trae otro lector")
dado = inicial[corte:inicial.index("    # Para completar.")].rstrip()
if not solucion.startswith(dado):
    problemas.append("la solución no empieza como el lector de partida")
for sufijo in ("", ".en"):
    if bloques(f"lectura-3{sufijo}.md", "python")[0] not in inicial:
        problemas.append(f"lectura-3{sufijo}.md muestra un lector de CSV que no es el del laboratorio")


def con_lector(funcion):
    return inicial[:corte] + funcion.rstrip("\n") + "\n\n\n" + inicial[fin:]


def cambiar(original, *cambios):
    for viejo, nuevo in cambios:
        assert original.count(viejo) == 1, viejo
        original = original.replace(viejo, nuevo)
    return original


bueno = con_lector(solucion)

with tempfile.TemporaryDirectory() as tmp:
    tmp = Path(tmp)
    dir_ = tmp / "trabajo"
    shutil.copytree(lab / "inicial", dir_)
    print(sys.version, "| SQLite", sqlite3.sqlite_version)

    def mostrar(*args, publicada=True):
        codigo, salida = correr(dir_, *args)
        print(f"\n$ python3 {' '.join(args)}\n{salida}", end="", flush=True)
        if codigo:
            problemas.append(f"falló {args}")
        for sufijo in ("", ".en") if publicada else ():
            if salida not in bloques(f"solucion-practica{sufijo}.md", "text"):
                problemas.append(f"solucion-practica{sufijo}.md no trae la salida de {args}")
        return salida

    def consultas(parte):
        """Las consultas que pide esa parte de la práctica."""
        trozo = texto("practica.md").split("\n## ")[parte]
        return re.findall(r'^ +python3 consulta\.py "(.*)"$', trozo, re.M)

    # Parte 3.
    codigo_corte = next(b for b in re.findall(r"```python\n(.*?)```", texto("practica.md"), re.S) if "split" in b)
    mostrar("-c", re.sub(r"^   ", "", codigo_corte, flags=re.M))
    mostrar("normalizar.py")
    rechazos, _ = consultas(3)
    mostrar("consulta.py", rechazos)

    # Parte 4.
    (dir_ / "lectores.py").write_text(bueno, "utf-8")
    (dir_ / "eventos.db").unlink()
    mostrar("normalizar.py")
    assert len(consultas(4)) == 3
    for consulta in consultas(4):
        mostrar("consulta.py", consulta)
    for linea in ("2026-11-10T11:05:42Z|2026-11-10 08:05:40 catalogo-1 ingreso usua", "2026-11-10T11:05:42Z|2026-11-10 08:0", ""):
        _, salida = correr(dir_, "-c", "import json; from lectores import leer_texto; ficha = json.load(open("
                           f"'datos/fuentes.json', encoding='utf-8'))['ingresos.log']; leer_texto({linea!r}, ficha)")
        if "lectores.NoSeEntiende" not in salida:
            problemas.append(f"{linea!r} no da NoSeEntiende")

    # Parte 5.
    mostrar("cuentas.py", "7")
    assert len(consultas(5)) == 2
    for consulta in consultas(5):
        mostrar("consulta.py", consulta)

    # Los experimentos de la parte 5 y del error plantado: las tres cuentas dan igual.
    def valor(columna, id_):
        con = sqlite3.connect(dir_ / "eventos.db")
        try:
            return con.execute(f"SELECT {columna} FROM eventos WHERE id = ?", (id_,)).fetchone()[0]
        finally:
            con.close()

    for nombre, cambios, columna, id_, esperado in (
        ("lo desconocido como éxito", [('"desconocido")', '"éxito")')], "resultado", "ingresos.log:8", "éxito"),
        ("las dos horas cruzadas en JSON", [('llegada=campos["llegada"], hora=campos["hora"], equipo=campos["equipo"],\n'
                                             '                  accion=campos["accion"]',
                                             'llegada=campos["hora"], hora=campos["llegada"], equipo=campos["equipo"],\n'
                                             '                  accion=campos["accion"]')],
         "hora", "agente.jsonl:1", "2026-11-10T11:00:01Z"),
    ):
        (dir_ / "lectores.py").write_text(cambiar(bueno, *cambios), "utf-8")
        (dir_ / "eventos.db").unlink()
        correr(dir_, "normalizar.py")
        _, salida = correr(dir_, "cuentas.py", "7")
        if salida not in bloques("solucion-practica.md", "text") or valor(columna, id_) != esperado:
            problemas.append(f"{nombre}: las cuentas no dieron igual")
        # Nota 8: corregir y cargar sin borrar no cambia nada.
        (dir_ / "lectores.py").write_text(bueno, "utf-8")
        correr(dir_, "normalizar.py")
        if valor(columna, id_) != esperado:
            problemas.append(f"{nombre}: la fila vieja cambió sin borrar la base")

    # Un archivo que cambió detiene la carga.
    datos = dir_ / "datos" / "ingresos.log"
    entero = datos.read_text("utf-8")
    datos.write_text(entero.replace("irene.paz", "otra.cuenta", 1), "utf-8")
    codigo, salida = correr(dir_, "normalizar.py")
    if not codigo or "ingresos.log:5 cambió" not in salida:
        problemas.append("un archivo cambiado no detuvo la carga")

    # El refugio de la parte 6, con las mismas funciones.
    refugio = re.search(r"```text\n(2026-08-02.*?)```", texto("practica.md"), re.S)[1].splitlines()
    lector = '''def leer_texto(linea, ficha):
    v = linea.split(";")
    if len(v) != 6:
        raise NoSeEntiende(f"tiene {len(v)} campos y van 6")
    return evento(ficha, str(v[1:]), v[0], v[1], v[2], v[4], actor=v[3], resultado=v[5])
'''
    (dir_ / "lectores.py").write_text(con_lector(lector), "utf-8")
    otro = tmp / "refugio"
    otro.mkdir()
    (otro / "alquileres.txt").write_text("\n".join(refugio) + "\n", "utf-8")
    (otro / "fuentes.json").write_text('{"alquileres.txt": {"fuente": "alquileres", "formato": "texto", "zona": "-0300",'
                                       ' "resultados": {"listo": "éxito", "cancelado": "fallo"}}}', "utf-8")
    correr(dir_, "normalizar.py", str(otro), "refugio.db")
    con = sqlite3.connect(dir_ / "refugio.db")
    filas = [tuple("NULL" if v is None else f"`{v}`" for v in f)
             for f in con.execute("SELECT id, hora, resultado, repite FROM eventos")]
    filas += [(f"`{i}`", f"{m}", "", "") for i, m in con.execute("SELECT id, motivo FROM rechazados")]
    con.close()
    for sufijo in ("", ".en"):
        for fila in filas:
            if fila[2] and "| " + " | ".join(fila) + " |" not in texto(f"solucion-practica{sufijo}.md"):
                problemas.append(f"solucion-practica{sufijo}.md: falta {fila}")
    if len(filas) != 7 or filas[-1][:2] != ("`alquileres.txt:6`", "tiene 5 campos y van 6"):
        problemas.append(f"el refugio dio otra cosa: {filas}")

    # El verificador: acepta otras formas válidas y rechaza lo que no cumple.
    def verificar(lectores, semilla, normalizar=None):
        caso = Path(tempfile.mkdtemp(dir=tmp)) / "trabajo"
        shutil.copytree(lab / "inicial", caso)
        (caso / "lectores.py").write_text(lectores, "utf-8")
        if normalizar:
            (caso / "normalizar.py").write_text(normalizar, "utf-8")
        return correr(tmp, str(lab / "comprobar.py"), str(caso), str(semilla))

    con_regex = r'''def leer_texto(linea, ficha):
    import re
    forma = re.fullmatch(r"([^|]*)\|(\S+ \S+) (\S+) (\S+)((?: \w+=(?:\"[^\"]*\"|[^\s\"]+))*)", linea)
    if forma is None:
        raise NoSeEntiende("no tiene la forma de la ficha")
    llegada, hora, equipo, accion, resto = forma.groups()
    datos = {c: v.strip('"') for c, v in re.findall(r"(\w+)=(\"[^\"]*\"|\S+)", resto)}
    if accion != "señal" and "resultado" not in datos:
        raise NoSeEntiende("cortada")
    traducido = ficha["resultados"].get(datos["resultado"], "desconocido") if "resultado" in datos else None
    return dict(hora=a_utc(hora, ficha["zona"]), hora_llegada=a_utc(llegada, None), equipo=equipo,
                actor=datos.get("usuario"), en_nombre_de=None, accion=accion, objeto=datos.get("orden"),
                resultado=traducido, origen=datos.get("desde"), comparar=linea.split("|", 1)[1])
'''
    normalizar = (lab / "inicial" / "normalizar.py").read_text("utf-8")
    validas = {
        "la solución": (bueno, None),
        "con una expresión regular y sin evento()": (con_lector(con_regex), None),
        "con otros motivos": (bueno.replace('raise NoSeEntiende("', 'raise NoSeEntiende("Ojo: '), None),
    }

    def probar_todas(casos, semillas):
        """Corre cada caso con cada semilla, de a cuatro a la vez, y devuelve (nombre, semilla, código, salida)."""
        with ThreadPoolExecutor(4) as grupo:
            pedidos = [(nombre, semilla, grupo.submit(verificar, lectores, semilla, otro))
                       for nombre, (lectores, otro) in casos.items() for semilla in semillas]
            return [(nombre, semilla, *pedido.result()) for nombre, semilla, pedido in pedidos]

    for nombre, semilla, codigo, salida in probar_todas(validas, range(1, 9)):
        if codigo:
            problemas.append(f"check.sh rechazó {nombre}, semilla {semilla}:\n{salida}")
    print(f"\ncheck.sh aceptó {len(validas)} formas válidas, con 8 semillas cada una")

    ultimo = 'llegada=llegada, hora=f"{fecha} {hora}"'
    exige = 'exigir(campos, "usuario", "resultado")'
    malas = {
        "sin completar": (inicial, None),
        "las dos horas cruzadas": (cambiar(bueno, (ultimo, 'llegada=llegada, hora=llegada')), None),
        "la zona sin convertir": (cambiar(bueno, (ultimo, 'llegada=llegada, hora=f"{fecha} {hora}Z"')), None),
        "lo desconocido como éxito": (cambiar(bueno, ('"desconocido")', '"éxito")')), None),
        "lo desconocido, rechazado": (cambiar(bueno, (exige, exige + '\n        if campos["resultado"] not in ficha["resultados"]:\n'
                                                      '            raise NoSeEntiende("resultado raro")')), None),
        "sin respetar las comillas": (cambiar(bueno, ("shlex.split(resto)", "resto.split()")), None),
        "cortar en cada =": (cambiar(bueno, ('clave, _, valor = palabra.partition("=")',
                                             'clave, valor = (palabra.split("=") + [""])[:2]')), None),
        "detenerse en una palabra sin =": (cambiar(bueno, ('clave, _, valor = palabra.partition("=")',
                                                           'clave, valor = palabra.split("=", 1)')), None),
        "exigir desde": (cambiar(bueno, (exige, 'exigir(campos, "usuario", "resultado", "desde")')), None),
        "exigir resultado a la señal": (cambiar(bueno, ('    if accion != "señal":\n        exigir(campos, "usuario"',
                                                        '    if True:\n        exigir(campos, "usuario"')), None),
        "aceptar líneas cortadas": (cambiar(bueno, (exige, "pass")), None),
        "mirar solo si la clave está": (cambiar(bueno, (exige, 'if "usuario" not in campos or "resultado" not in campos:\n'
                                                        '            raise NoSeEntiende("falta algo")')), None),
        "comparar con la llegada": (cambiar(bueno, ("comparar=resto", "comparar=linea")), None),
        "texto vacío en lugar de NULL": (cambiar(bueno, ('"origen": origen or None', '"origen": origen or ""')), None),
        "atrapar todo": (cambiar(bueno, ("fecha, hora, equipo, accion = palabras[:4]", "fecha, hora, equipo, accion = palabra[:4]")),
                         cambiar(normalizar, ("except NoSeEntiende as motivo", "except Exception as motivo"))),
        "saltear líneas en blanco": (bueno, cambiar(normalizar, ('            original = linea.rstrip("\\n")\n',
                                                                 '            original = linea.rstrip("\\n")\n            if not original:\n                continue\n'))),
        "borrar las repetidas": (bueno, cambiar(normalizar, ("            if not guardada:\n                evento.update(",
                                                             "            if not guardada and primera == id_:\n                evento.update("))),
        "un número de línea corrido": (bueno, cambiar(normalizar, ("start=1", "start=0"))),
        "repite apunta a la anterior": (bueno, cambiar(normalizar, ('primera = primeras.setdefault(evento.pop("comparar"), id_)',
                                                                    'c = evento.pop("comparar"); primera = primeras.get(c, id_); primeras[c] = id_'))),
    }
    for nombre, semilla, codigo, salida in probar_todas(malas, range(1, 5)):
        if codigo != 1 or "FALLA" not in salida:
            problemas.append(f"check.sh no encontró «{nombre}», semilla {semilla}: {codigo}\n{salida}")
    print(f"check.sh rechazó {len(malas)} que no cumplen, con 4 semillas cada una")

if problemas:
    sys.exit("\nFALLÓ:\n- " + "\n- ".join(problemas))
print("Pruebas completas.")
