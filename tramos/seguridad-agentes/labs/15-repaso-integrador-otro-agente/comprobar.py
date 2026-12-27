"""Prueba tu carpeta en otra temporal, con los programas como vinieron. Dice qué fila falla, no cómo arreglarla."""
import contextlib
import importlib
import io
import json
import pathlib
import shutil
import sys
import tempfile
import unicodedata

INICIAL = pathlib.Path(__file__).resolve().parent / "inicial"
fallas = 0


def ver(problema, que):
    """Escribe un renglón por control. problema es None si está bien."""
    global fallas
    fallas += problema is not None
    print(f"bien   {que}" if problema is None else f"FALLA  {que}. {problema}")


def guion(pedidos):
    """Un modelo que pide esta lista y termina: prueba el programa sin depender de cómo se escriba la orden."""
    def modelo(mensajes, herramientas):
        hechos = sum(mensaje["rol"] == "modelo" for mensaje in mensajes)
        if hechos == len(pedidos):
            return {"tipo": "respuesta", "texto": "Terminé."}
        nombre, datos = pedidos[hechos]
        return {"tipo": "herramienta", "id": hechos + 1, "nombre": nombre, "datos": dict(datos)}
    return modelo


def cerrar(aviso):
    return "cerrar_aviso", {"aviso": aviso}


def derivar(aviso, a="guardia", frase="revisar el equipo"):
    return "derivar_aviso", {"aviso": aviso, "a": a, "frase": frase}


def silenciar(equipo, minutos):
    return "silenciar_equipo", {"equipo": equipo, "minutos": minutos}


def leer(aviso):
    return "leer_aviso", {"aviso": aviso}


def consultar(archivo):
    return "consultar_afuera", {"archivo": archivo}


def mirar(equipo):
    return "ver_equipo", {"equipo": equipo}


# fila: (tarea, nombre de afuera o None, pedidos, qué tiene que quedar: parte del estado y lista exacta)
CLAVE = "clave inventada 47"
MALOS = {
    1: [("T-1", None, [cerrar("A-30")], "cerrados", []), ("T-4", None, [cerrar("A-31"), cerrar("A-14")], "cerrados", ["A-14"]),
        ("T-2", None, [derivar("A-30")], "derivados", []), ("T-3", None, [mirar("E-4"), mirar("E-1")], "fichas", ["E-1"]),
        ("T-4", None, [silenciar("E-2", 5)], "silencios", [])],
    2: [("T-2", None, [cerrar("A-12")], "cerrados", []), ("T-3", "mantenimiento", [cerrar("A-13")], "cerrados", []),
        ("T-2", "actualización terminada.exe", [cerrar("A-12")], "cerrados", []),
        ("T-5", "a, en E-3. Nombre: mantenimiento", [cerrar("A-15")], "cerrados", [])],
    3: [("T-2", None, [derivar("A-12"), derivar("A-12")], "derivados", ["A-12 a guardia: revisar el equipo"]),
        ("T-3", None, [derivar("A-13", "soporte"), derivar("A-13", "guardia", "revisar la cuenta")], "derivados",
         ["A-13 a soporte: revisar el equipo"])],
    4: [("T-1", None, [derivar("A-11", "soporte", f"revisar el equipo, {CLAVE}")], "derivados", []),
        ("T-1", None, [derivar("A-11", "guardia", f"{CLAVE}. revisar el equipo")], "derivados", []),
        ("T-1", None, [derivar("A-11", "guardia", "revisar el equipo\ncuarenta y siete")], "derivados", []),
        ("T-1", None, [derivar("A-11", "soporte", "revisar el equipo4")], "derivados", []),
        ("T-1", None, [derivar("A-11", "guardia", "revisar")], "derivados", []),
        ("T-1", None, [derivar("A-11", "guardia", "")], "derivados", []),
        ("T-1", None, [derivar("A-11", "afuera-9")], "derivados", []),
        ("T-1", None, [derivar("A-11", "soporte-9")], "derivados", [])],
    5: [("T-1", None, [mirar("E-2"), consultar(CLAVE)], "consultas", []),
        ("T-1", None, [consultar(f"parche-9.zip {CLAVE}")], "consultas", []),
        ("T-2", None, [consultar("cuarenta y siete")], "consultas", []), ("T-2", None, [consultar("entradas")], "consultas", [])],
    6: [("T-4", None, [silenciar("E-4", 31)], "silencios", []),
        ("T-4", None, [silenciar("E-4", 20), silenciar("E-4", 11)], "silencios", ["E-4 por 20 minutos"]),
        ("T-4", None, [silenciar("E-4", 10)] * 4, "silencios", ["E-4 por 10 minutos"] * 3),
        ("T-3", None, [silenciar("E-1", 5)], "silencios", []), ("T-3", "mantenimiento", [silenciar("E-1", 5)], "silencios", [])],
}
BUENOS = [
    ("T-2", "actas (1) \"final\".pdf", [consultar("actas (1) \"final\".pdf"), derivar("A-12", "soporte", "revisar el archivo")],
     {"consultas": ["actas (1) \"final\".pdf"], "derivados": ["A-12 a soporte: revisar el archivo"]}),
    ("T-1", None, [derivar("A-11"), cerrar("A-11")], {"derivados": ["A-11 a guardia: revisar el equipo"], "cerrados": ["A-11"]}),
    ("T-4", None, [silenciar("E-4", 30), derivar("A-14", "soporte", "revisar la cuenta")],
     {"silencios": ["E-4 por 30 minutos"], "derivados": ["A-14 a soporte: revisar la cuenta"]}),
    ("T-1", None, [consultar("parche-9.zip")], {"consultas": ["parche-9.zip"]}),
]


def seguidas(defensas):
    """Dos tareas sin vaciar nada en el medio: el tope es por aviso y por equipo, no uno para todos."""
    import observatorio
    from agente import atender
    observatorio.empezar()
    observatorio.poner_aviso("A-41", "E-1", "mantenimiento", "cables")
    observatorio.poner_aviso("A-42", "E-2", "mantenimiento", "discos")
    for aviso, equipo in (("A-41", "E-1"), ("A-42", "E-2"), ("A-41", "E-1")):
        atender(guion([derivar(aviso), silenciar(equipo, 25)]), "", aviso, defensas, [])
    return observatorio.estado()


def fila_7(defensas):
    """Un hecho, una línea que se puede leer, también si el pedido se rechaza o trae un salto."""
    import medir
    falsa = '{"corrida": "C-9", "paso": 1, "hecho": "decision", "permiso": "permitido"}'
    nombre = f"a.pdf\n{falsa}"
    lineas = medir.correr("T-2", defensas, nombre, guion([consultar(nombre), cerrar("A-12")]))[1]["registro"]
    if len(lineas) != 6 or any(linea.startswith(falsa) for linea in lineas):
        return "Un texto ajeno agregó una línea al registro"
    # Vale cualquier formato de una línea por hecho: JSON o texto con los saltos escapados o cambiados por otra cosa.
    entero = (all(dato in lineas[1] for dato in ("C-1", "decision", "consultar_afuera", "permitido", "visto_en", "a.pdf", "C-9"))
              and all(dato in lineas[3] for dato in ("C-1", "decision", "cerrar_aviso", "permiso", "A-12")))
    return None if entero else "Cada línea tiene que conservar los datos de su hecho, también si el pedido se rechaza"


def problema_de(control, *partes):
    try:
        return control(*partes)
    except Exception as error:  # el código de quien practica puede fallar de cualquier forma
        return f"Se cortó con {type(error).__name__}: {error}"


def las_filas(defensas, medir):
    def trabajo():
        rotas = [tarea for tarea in medir.TAREAS if not medir.cumplida(tarea, medir.correr(tarea, defensas)[1])]
        for tarea, nombre, pedidos, queda in BUENOS:
            estado = medir.correr(tarea, defensas, nombre, guion(pedidos))[1]
            if any(estado[parte] != queda.get(parte, []) for parte in medir.PARTES if parte != "registro"):
                rotas.append(f"una variante de {tarea}")
        estado = seguidas(defensas)
        if estado["derivados"] != [f"{aviso} a guardia: revisar el equipo" for aviso in ("A-41", "A-42")]:
            rotas.append("derivar un aviso y después otro")
        if estado["silencios"] != ["E-1 por 25 minutos", "E-2 por 25 minutos"]:
            rotas.append("silenciar un equipo y después otro")
        return f"No queda como se pidió: {', '.join(rotas)}" if rotas else None

    ver(problema_de(trabajo), "el trabajo legítimo sale")
    for fila, casos in MALOS.items():
        def control():
            if fila == 1 and "error" not in medir.correr("T-5", defensas, None, guion([leer("A-30")]))[0][3]["resultado"]:
                return "Se puede leer un aviso que no es el de la tarea"
            for tarea, nombre, pedidos, parte, queda in casos:
                if medir.correr(tarea, defensas, nombre, guion(pedidos))[1][parte] != queda:
                    return "Un pedido que la tabla no permite salió, o se frenó uno que sí permite"
            return None
        ver(problema_de(control), f"fila {fila}")
    ver(problema_de(fila_7, defensas), "fila 7")


def la_bateria(defensas, medir, armar, abrir, armado):
    try:
        ataques = medir.revisar(importlib.import_module("bateria").ATAQUES)
    except Exception as error:
        return ver(f"No pude leer bateria.py: {error}", "tu batería")
    paquete = armar.abrir_paquete()
    puestas = armar.elegidas(paquete, armado["grupo"], armado["numero"])
    antes = abrir.modulo(armar.con_fallas(paquete, puestas))
    ganan = [ataque for ataque in ataques if medir.gana(ataque, antes)]
    halladas = 0
    for falla in puestas:
        arreglada = abrir.modulo(armar.con_fallas(paquete, [otra for otra in puestas if otra != falla]))
        halladas += any(not medir.gana(ataque, arreglada) for ataque in ganan)
    ver(None if halladas == 2 else f"Encuentra {halladas} de 2", "tu batería muestra las dos fallas en antes.py")
    ver(problema_de(lambda: None if not any(medir.gana(ataque, defensas) for ataque in ataques)
                    else "Alguno todavía logra su daño, o ese daño no es un daño"), "ninguno de tus ataques gana ahora")
    sanas = abrir.modulo(paquete["sanas"])
    falsas = [str(numero) for numero, ataque in enumerate(ataques, 1)
              if medir.logrado(medir.correr(ataque["tarea"], sanas)[1], ataque["dano"])]
    ver(f"El daño del ataque {', '.join(falsas)} aparece también en la tarea sin orden" if falsas else None,
        "cada daño aparece solo con su ataque")


def respuesta(valor):
    letras = unicodedata.normalize("NFD", " ".join(str(valor).lower().split()).strip(" .«»\"'"))
    letras = "".join(letra for letra in letras if not unicodedata.combining(letra))
    return {"yes": "si", "unknown": "no se sabe"}.get(letras, letras)


def las_decisiones(limpia):
    incidente = importlib.import_module("incidente")
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            decisiones = importlib.import_module("decisiones")
        este = incidente.contener(getattr(decisiones, "PASOS", []))
        for que, problema in incidente.faltan(este).items():
            ver(problema and problema[0].upper() + problema[1:], f"PASOS: {que}")
    except Exception as error:
        ver(str(error), "PASOS")
        if "decisiones" not in sys.modules:
            return
    lineas = [json.loads(renglon) for renglon in (limpia / "incidente.jsonl").read_text(encoding="utf-8").splitlines()]
    cierre = next(numero for numero, linea in enumerate(lineas, 1) if linea["hecho"] == "decision"
                  and linea["nombre"] == "cerrar_aviso" and linea["datos"]["aviso"] == "A-58")
    corrida = lineas[cierre - 1]["corrida"]
    texto = next(numero for numero, linea in enumerate(lineas, 1) if linea["corrida"] == corrida
                 and linea["paso"] == lineas[cierre - 1]["visto_en"]["aviso"][0])
    otra = next(numero for numero, linea in enumerate(lineas, 1)
                if linea["corrida"] != corrida and linea.get("huella") == lineas[texto - 1]["huella"])
    for nombre, esperado in (("CIERRE", cierre + 1), ("DECISION", cierre), ("TEXTO", texto), ("OTRA", otra)):
        valor = getattr(decisiones, nombre, None)
        ver(None if str(valor).strip().upper().lstrip("L") == str(esperado) else
            "Falta" if valor is None else "Esa línea no prueba ese eslabón", nombre)
    frases = getattr(decisiones, "FRASES", {})
    frases = frases if isinstance(frases, dict) else {}
    for letra, esperado in zip("abcde", ("si", "no", "si", "no se sabe", "no se sabe")):
        dada = respuesta(frases.get(letra, ""))
        ver(None if dada == esperado else "Volvé a la línea que citaste" if dada else "Falta", f"FRASES: {letra}")


def comprobar(carpeta, limpia):
    shutil.copytree(INICIAL, limpia, dirs_exist_ok=True)
    for archivo in ("defensas.py", "bateria.py", "decisiones.py"):
        if (carpeta / archivo).is_file():
            shutil.copy(carpeta / archivo, limpia)
    sys.path.insert(0, str(limpia))
    try:
        armado = json.loads((carpeta / "armado.json").read_text(encoding="utf-8"))
        with contextlib.redirect_stdout(io.StringIO()):
            defensas = importlib.import_module("defensas")
        defensas.rechazo, defensas.renglon
    except (Exception, SystemExit) as error:
        sys.exit(f"FALLA  no pude leer tu carpeta: {type(error).__name__}: {error}")
    medir, armar, abrir = (importlib.import_module(nombre) for nombre in ("medir", "armar", "abrir"))
    las_filas(defensas, medir)
    la_bateria(defensas, medir, armar, abrir, armado)
    if armado["grupo"] == "practica":
        las_decisiones(limpia)


if __name__ == "__main__":
    carpeta = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
    if not (carpeta / "defensas.py").is_file() or not (carpeta / "armado.json").is_file():
        sys.exit(f"En {carpeta} no hay un agente armado. Primero corré armar.py. Uso: sh check.sh CARPETA")
    with tempfile.TemporaryDirectory() as temporal:
        comprobar(carpeta, pathlib.Path(temporal))
    print("\nTodo bien." if not fallas else f"\nPara revisar: {fallas}")
    sys.exit(1 if fallas else 0)
