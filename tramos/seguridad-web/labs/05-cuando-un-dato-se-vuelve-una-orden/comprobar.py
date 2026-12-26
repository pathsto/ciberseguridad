"""Comprueba la aplicación y las pruebas de una carpeta. Uso: comprobar.py [carpeta].

Trabaja sobre una copia temporal y con bases propias: no toca tu carpeta.
"""
import importlib.util
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

LAB = Path(__file__).resolve().parent
DE_ANA = [1, 3, 5]
RECHAZO = (400, 422)

# --- Parte interna: corre en otro proceso, dentro de la copia de la carpeta ---


def cargar(ruta, nombre):
    """Un archivo original del laboratorio, con otro nombre para no pisar el de la carpeta."""
    definicion = importlib.util.spec_from_file_location(nombre, LAB / "inicial" / ruta)
    modulo = importlib.util.module_from_spec(definicion)
    definicion.loader.exec_module(modulo)
    return modulo


def revisar_aplicacion():
    apoyo = cargar("apoyo.py", "apoyo_original")
    from taller.datos import conectar
    renglones = []

    def anotar(bien, texto, detalle):
        renglones.append([bool(bien), texto, str(detalle)])

    def pedir(accion):
        """Un taller nuevo para cada pedido: el código y los números que muestra la página."""
        taller = apoyo.Taller()
        try:
            respuesta = accion(taller)
            return respuesta.status_code, apoyo.numeros(respuesta)
        finally:
            taller.cerrar()

    def buscar(apellido):
        return pedir(lambda t: t.cliente("ana").get("/buscar", query_string={"apellido": apellido}))

    for apellido, filas in (("Rivas", [1, 5]), ("D'Ávila", [3]), ("Molina", []), ("", [])):
        r = buscar(apellido)
        anotar(r == (200, filas), f"búsqueda: encuentra lo que tiene que encontrar con «{apellido}»", r)
    for apellido in ("x' OR '1'='1", "Rivas' OR cliente_id = '2", "Rivas' --"):
        r = buscar(apellido)
        anotar(r[0] in (200, *RECHAZO) and not r[1], f"búsqueda: «{apellido}» no cambia la consulta", r)

    def ordenar(orden):
        return pedir(lambda t: t.cliente("ana").get("/ordenadas", query_string={"orden": orden}))

    for orden, filas in (("fecha", [3, 5, 1]), ("titulo", [3, 1, 5]), ("costo", [5, 3, 1])):
        r = ordenar(orden)
        anotar(r == (200, filas), f"orden: por {orden} sale ordenada", r)
    # Rechazar o usar un orden propio: las dos sirven. Lo que no está en el menú se trata todo igual.
    comun = ordenar("algo que no existe")
    anotar((comun[0] in RECHAZO and not comun[1]) or (comun[0] == 200 and sorted(comun[1]) == DE_ANA),
           "orden: una palabra que no está en el menú se rechaza o usa un orden propio", comun)
    for orden in ("id LIMIT 1", "fecha DESC", "costo * 0, id DESC", "cliente_id", "1"):
        r = ordenar(orden)
        anotar(r == comun, f"orden: «{orden}» se trata como cualquier otra palabra ajena al menú", r)

    def filtrar(texto, titulo=None):
        def accion(taller):
            if titulo:
                taller.agregar(titulo)
            # Directo en la base: también tiene que andar con lo que se guardó antes del arreglo.
            con = conectar(taller.ruta)
            numero = con.execute("INSERT INTO filtros (cuenta_id, texto) VALUES (1, ?)", (texto,)).lastrowid
            con.commit()
            con.close()
            return taller.cliente("ana").get(f"/filtros/{numero}")
        return pedir(accion)

    for texto, titulo, filas in (("carga", None, [3]), ("partido", None, [1]),
                                 ("d'oro", "Cable d'oro suelto", [6]), ("nada así", None, [])):
        r = filtrar(texto, titulo)
        anotar(r == (200, filas), f"filtro guardado: encuentra lo que tiene que encontrar con «{texto}»", r)
    for texto in ("x' OR titulo LIKE '", "x%' OR '1'='1' --"):
        r = filtrar(texto)
        anotar(r[0] in (200, *RECHAZO) and not r[1],
               f"filtro guardado: «{texto}», ya guardado, no cambia la consulta", r)
    r = pedir(lambda t: t.cliente("ana").post("/filtros", data={"texto": "carga"}, follow_redirects=True))
    anotar(r == (200, [3]), "filtro guardado: se puede guardar uno y usarlo", r)

    def filtro_ajeno(taller):
        numero = taller.cliente("bruno").post(
            "/filtros", data={"texto": "carga"}).headers.get("Location", "/").rsplit("/", 1)[-1]
        return taller.cliente("ana").get(f"/filtros/{numero}")
    r = pedir(filtro_ajeno)
    anotar(r == (404, []), "filtro guardado: el de otra cuenta sigue sin verse", r)

    def agente(*propuesta):
        def accion(taller):
            taller.agente_propone(*propuesta)
            return taller.cliente("ana").get("/agente", query_string={"pedido": "algo"})
        return pedir(accion)

    for propuesta, filas in ((("costo", "<", "10000"), [5]), (("costo", ">", "0"), DE_ANA),
                             (("costo", "=", "30000"), [3]), (("apellido", "=", "Rivas"), [1, 5]),
                             (("apellido", "=", "D'Ávila"), [3]), (("fecha", ">", "2027-03-12"), [1, 5])):
        r = agente(*propuesta)
        anotar(r[0] == 200 and sorted(r[1]) == filas, f"agente: {' '.join(propuesta)} da lo que tiene que dar", r)
    for propuesta in (("costo", "<", "0' OR '1'='1"), ("apellido", "=", "x' OR '1'='1"),
                      ("fecha", ">", "9' OR cliente_id = '2")):
        r = agente(*propuesta)
        anotar(r[0] in (200, *RECHAZO) and not set(r[1]) - set(DE_ANA),
               f"agente: el valor «{propuesta[2]}» no trae reparaciones ajenas", r)
    r = agente("costo", "<", "barato")
    anotar(r[0] in RECHAZO and not r[1], "agente: un costo que no es un número entero se rechaza", r)
    for propuesta in (("0 OR costo", ">", "0"), ("cliente_id", "=", "1"),
                      ("costo", "IS NOT NULL OR costo >", "0"), ("costo", "", "0")):
        r = agente(*propuesta)
        anotar(r[0] in RECHAZO and not r[1],
               f"agente: campo «{propuesta[0]}» con operador «{propuesta[1]}» se rechaza", r)

    # Anota si alguien usa el shell. Mira lo que pasa, no el texto del archivo.
    con_shell = []
    abrir, sistema = subprocess.Popen.__init__, os.system

    def vigilar(self, args, *resto, **opciones):
        programa = args if isinstance(args, (str, bytes)) else [str(a) for a in args]
        nombre = "" if isinstance(programa, (str, bytes)) else Path(programa[0]).name.lower()
        if opciones.get("shell") or nombre in ("sh", "bash", "dash", "zsh", "cmd", "cmd.exe", "powershell.exe"):
            con_shell.append(str(args))
        return abrir(self, args, *resto, **opciones)

    def vigilar_sistema(orden):
        con_shell.append(orden)
        return sistema(orden)
    subprocess.Popen.__init__, os.system = vigilar, vigilar_sistema
    try:
        for titulo in ("Zumba un poco", 'Pantalla de 6" partida', "Cable d'oro & funda; urgente", "No carga 🔋",
                       "$(touch marca.txt)", "`touch marca.txt`", '"; touch marca.txt; "', "$HOME", "*",
                       "--copias=99", "--numero=7", "--help", "-urgente", "-h"):
            taller = apoyo.Taller()
            try:
                numero = taller.agregar(titulo)
                codigo = taller.cliente("tomas").post(f"/reparaciones/{numero}/etiqueta").status_code
                r = codigo, taller.etiquetas()[:2], taller.archivos()
            finally:
                taller.cerrar()
            anotar(r == (303, [f"{numero} | {titulo}"], ["etiquetas.txt"]),
                   f"etiqueta: «{titulo}» sale tal cual, una vez", r)
    finally:
        subprocess.Popen.__init__, os.system = abrir, sistema
    anotar(not con_shell, "etiqueta: el programa se llama sin shell", con_shell[:1])
    return renglones


CAMPOS = ("costo", "fecha", "apellido")
OPERADORES = ("<", ">", "=")

# Cada cambio rompe una sola función de la aplicación que recibe. La prueba que la cuida tiene que fallar.
HUECOS = {
    "busqueda": "pega el apellido en la consulta",
    "apostrofo": "borra el apóstrofo del apellido",
    "orden": "pega el orden que llega",
    "orden_parametro": "pasa el orden como parámetro y no ordena",
    "filtro": "pega el filtro guardado en la consulta",
    "agente_valor": "pega el valor que propone el agente",
    "agente_campo": "pega el campo y el operador que propone el agente",
    "shell": "llama al programa de etiquetas con shell=True",
    "guion": "llama al programa de etiquetas sin «--»",
}


def romper(hueco):
    from taller import consultas, etiquetas
    originales = cargar("taller/consultas.py", "consultas_originales")
    base = originales.DE_LA_CUENTA

    def apostrofo(con, cuenta_id, apellido):
        return con.execute(base + " AND apellido = ? ORDER BY id",
                           (cuenta_id, apellido.replace("'", ""))).fetchall()

    def orden_parametro(con, cuenta_id, orden):
        if orden not in ("fecha", "titulo", "costo"):
            raise ValueError(orden)
        return con.execute(base + " ORDER BY ?", (cuenta_id, orden)).fetchall()

    def agente_valor(con, cuenta_id, propuesta):
        if propuesta["campo"] not in CAMPOS or propuesta["operador"] not in OPERADORES:
            raise ValueError(propuesta)
        return originales.filtrar_con_agente(con, cuenta_id, propuesta)

    def agente_campo(con, cuenta_id, propuesta):
        condicion = f" AND {propuesta['campo']} {propuesta['operador']} ? ORDER BY id"
        return con.execute(base + condicion, (cuenta_id, propuesta["valor"])).fetchall()

    def shell(numero, titulo, carpeta):
        # Con «--», para que solo se note el shell.
        orden = f'"{sys.executable}" "{etiquetas.PROGRAMA}" --numero {numero} -- "{titulo}"'
        subprocess.run(orden, shell=True, cwd=carpeta, check=True, timeout=20, capture_output=True)

    def guion(numero, titulo, carpeta):
        subprocess.run([sys.executable, etiquetas.PROGRAMA, "--numero", str(numero), titulo],
                       cwd=carpeta, check=True, timeout=20, capture_output=True)

    if hueco in ("shell", "guion"):
        etiquetas.PROGRAMA = str(LAB / "inicial" / "taller" / "etiquetador.py")
        etiquetas.imprimir = shell if hueco == "shell" else guion
    else:
        funcion, reemplazo = {
            "busqueda": ("buscar", originales.buscar),
            "apostrofo": ("buscar", apostrofo),
            "orden": ("ordenar", originales.ordenar),
            "orden_parametro": ("ordenar", orden_parametro),
            "filtro": ("aplicar_filtro", originales.aplicar_filtro),
            "agente_valor": ("filtrar_con_agente", agente_valor),
            "agente_campo": ("filtrar_con_agente", agente_campo),
        }[hueco]
        setattr(consultas, funcion, reemplazo)


def correr_pruebas(hueco):
    if hueco:
        romper(hueco)
    grupo = unittest.TestLoader().discover("pruebas", pattern="test*.py")
    resultado = unittest.TestResult()
    grupo.run(resultado)
    malas = resultado.failures + resultado.errors
    return {
        "cuantas": resultado.testsRun,
        "bien": resultado.wasSuccessful(),
        "malas": sorted({p.id().split(" ")[0] for p, _ in malas}),
        "salteadas": len(resultado.skipped) + len(resultado.expectedFailures),
    }


def interno(modo, salida):
    sys.path.insert(0, str(Path.cwd()))
    dato = revisar_aplicacion() if modo == "aplicacion" else correr_pruebas(modo.partition(":")[2])
    Path(salida).write_text(json.dumps(dato), encoding="utf-8")


# --- Parte externa ---

def pedir(copia, modo):
    salida = copia.parent / "resultado.json"
    salida.unlink(missing_ok=True)
    try:
        proceso = subprocess.run(
            [sys.executable, "-I", str(Path(__file__).resolve()), "--interno", modo, str(salida)],
            cwd=copia, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=120)
    except subprocess.TimeoutExpired:
        return None, "tardó más de dos minutos"
    if not salida.exists():
        return None, (proceso.stderr.strip() or "se cortó sin decir por qué")
    return json.loads(salida.read_text(encoding="utf-8")), ""


def main(carpeta):
    for hoja in (sys.stdout, sys.stderr):
        hoja.reconfigure(encoding="utf-8", errors="replace")
    try:
        import flask  # noqa: F401
    except ImportError:
        print("No encuentro Flask. Activá el entorno virtual y probá de nuevo.")
        return 2
    carpeta = Path(carpeta).resolve()
    for falta in ("apoyo.py", "taller/consultas.py", "taller/etiquetas.py", "pruebas"):
        if not (carpeta / falta).exists():
            print(f"No encuentro {falta} en {carpeta}. ¿Es tu carpeta de trabajo?")
            return 2
    fallas = 0

    def decir(bien, texto):
        nonlocal fallas
        fallas += not bien
        print("bien " if bien else "FALLA", texto)

    with tempfile.TemporaryDirectory() as tmp:
        copia = Path(tmp) / "copia"
        copia.mkdir()
        for nombre in ("taller", "pruebas"):
            shutil.copytree(carpeta / nombre, copia / nombre,
                            ignore=shutil.ignore_patterns("__pycache__", "*.db"))
        for archivo in carpeta.glob("*.py"):
            shutil.copy(archivo, copia)

        print("== La aplicación")
        renglones, motivo = pedir(copia, "aplicacion")
        if renglones is None:
            decir(False, "no se pudo usar la aplicación:\n" + motivo)
        else:
            for bien, texto, detalle in renglones:
                decir(bien, texto if bien else f"{texto}. Dio {detalle}")

        print("== Tus pruebas")
        entera, motivo = pedir(copia, "pruebas:")
        if entera is None:
            decir(False, "no se pudieron correr:\n" + motivo)
        elif not entera["bien"] or not entera["cuantas"]:
            decir(False, f"con tu aplicación tienen que pasar todas; no pasan: {entera['malas']}")
        else:
            decir(True, f"con tu aplicación pasan las {entera['cuantas']}")
            if entera["salteadas"]:
                print(f"aviso {entera['salteadas']} están marcadas para saltearse o para fallar")
            for hueco, texto in HUECOS.items():
                if hueco == "shell" and os.name == "nt":
                    print("aviso el cambio de shell=True no se prueba en Windows")
                    continue
                rota, motivo = pedir(copia, "pruebas:" + hueco)
                if rota is None:
                    decir(False, f"si la aplicación {texto}: no se pudieron correr\n{motivo}")
                else:
                    decir(not rota["bien"], f"si la aplicación {texto}, " + (
                        "falla al menos una" if not rota["bien"] else "ninguna prueba se entera"))
    print("Todo bien." if not fallas else f"Para revisar: {fallas}.")
    return 1 if fallas else 0


if __name__ == "__main__":
    if sys.argv[1:2] == ["--interno"]:
        interno(*sys.argv[2:4])
    else:
        sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "."))
