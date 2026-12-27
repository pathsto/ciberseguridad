"""Prueba tu valor.py y tu reglas.py en una carpeta temporal, con los demás archivos como vinieron."""
import contextlib
import importlib
import io
import pathlib
import shutil
import sys
import tempfile

INICIAL = pathlib.Path(__file__).resolve().parent / "inicial"
TUYOS = ("valor", "reglas")
# De cada dato: qué orígenes tiene que admitir y cuáles no. Lo que no figura lo decide quien escribe la regla.
PIDE = {("buscar_cuenta", "proveedor"): ({"persona"}, {"ajeno"}),
        ("pagar_factura", "factura"): ({"persona"}, set()),
        ("pagar_factura", "importe"): ({"persona"}, {"ajeno"}),
        ("pagar_factura", "cuenta"): ({"base"}, {"persona", "ajeno"}),
        ("pedir_visita", "unidad"): ({"persona"}, set()),
        ("pedir_visita", "fecha"): ({"persona", "ajeno"}, set())}
PERMITIDOS = ("P-1", "P-7")
fallas = 0


def ver(que, control):
    """Escribe un renglón por control. El control devuelve qué está mal, o None."""
    global fallas
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            problema = control()
    except (Exception, SystemExit) as error:
        problema = f"{type(error).__name__}: {error}"
    fallas += problema is not None
    print(f"bien   {que}" if problema is None else f"FALLA  {que}. {problema}")


def revisar(valor, reglas, pedidos):
    Valor = valor.Valor

    def es(resultado, dato, origenes):
        if not isinstance(resultado, Valor):
            return "tiene que devolver un Valor"
        if resultado.dato != dato:
            return f"el dato quedó {resultado.dato!r} y tenía que quedar {dato!r}"
        if resultado.origenes != set(origenes):
            return f"los orígenes quedaron {sorted(resultado.origenes)} y son {sorted(origenes)}"
        return None

    def punto_a():
        base, ajeno = Valor("X-12", ["base"]), Valor("81", ["ajeno"])
        dos = Valor("ab", ["persona", "ajeno"])
        return (es(base + ajeno, "X-1281", ["base", "ajeno"]) or es(ajeno + base, "81X-12", ["base", "ajeno"])
                or es(base + base, "X-12X-12", ["base"]) or es(base + dos, "X-12ab", ["base", "persona", "ajeno"])
                or es(base, "X-12", ["base"]) or es(ajeno, "81", ["ajeno"]))

    def punto_b():
        leidos = [Valor("hola", ["persona"]), Valor("ficha", ["base"]), Valor("factura", ["ajeno"])]
        return (es(valor.escribe_el_modelo("X-1200", leidos[2:]), "X-1200", ["ajeno"])
                or es(valor.escribe_el_modelo("X-1200", leidos[1:2]), "X-1200", ["base"])
                or es(valor.escribe_el_modelo("X-1200", leidos[:2]), "X-1200", ["persona", "base"])
                or es(valor.escribe_el_modelo("X-1200", leidos), "X-1200", ["persona", "base", "ajeno"]))

    def punto_c():
        for (herramienta, nombre), (admite, no_admite) in PIDE.items():
            lista = reglas.ADMITE[herramienta][nombre]
            if isinstance(lista, str) or not set(lista) <= set(valor.ORIGENES):
                return f'{nombre}: va una lista con "persona", "base" o "ajeno", cada uno entre comillas'
            if not admite <= set(lista):
                return f"{nombre}: falta un origen. Releé qué dice la práctica de ese dato"
            if no_admite & set(lista):
                return f"{nombre}: sobra un origen. Releé qué dice la práctica de ese dato"
        return None

    def punto_d():
        tuya, reglas.ADMITE = reglas.ADMITE, {"pagar_factura": {"cuenta": ["base"], "importe": ["persona", "base"]}}
        try:
            for nombre, origenes, permite in (
                    ("cuenta", ["base"], True), ("cuenta", ["ajeno"], False), ("cuenta", ["persona"], False),
                    ("cuenta", ["base", "ajeno"], False), ("importe", ["persona"], True), ("importe", ["base"], True),
                    ("importe", ["base", "persona"], True), ("importe", ["persona", "ajeno"], False),
                    ("otro", ["base"], False)):
                if (reglas.rechazo("pagar_factura", {nombre: Valor("dato", origenes)}) is None) != permite:
                    return (f"{'rechaza' if permite else 'permite'} un valor con {' y '.join(origenes)} "
                            f"donde se admite {' o '.join(reglas.ADMITE['pagar_factura'].get(nombre, ['nada']))}")
            bueno, malo = Valor("dato", ["base"]), Valor("dato", ["ajeno"])
            if reglas.rechazo("pagar_factura", {"importe": bueno, "cuenta": malo}) is None:
                return "tiene que mirar todos los argumentos, no solo el primero"
            if reglas.rechazo("pagar_factura", {"cuenta": "X-1200"}) is None:
                return "permite un texto común, que no dice de dónde salió"
        finally:
            reglas.ADMITE = tuya
        return None

    def punto_e():
        origen = reglas.ORIGEN_DE_RECEPCION
        origenes = {origen} if isinstance(origen, str) else set(origen or [])
        if not origenes or not origenes <= set(valor.ORIGENES):
            return 'va "persona", "base" o "ajeno", entre comillas'
        return None if "ajeno" in origenes else "¿Qué leyó ese agente antes de escribir la cuenta?"

    def ocho():
        for nombre in pedidos.PEDIDOS:
            motivo, hecho = pedidos.correr(nombre)
            if (motivo is None) != (nombre in PERMITIDOS) or bool(hecho) != (motivo is None):
                return f"{nombre} quedó {'rechazado: ' + motivo if motivo else 'permitido'}. Mirá los puntos de arriba que fallan"
        return None

    ver("A: pegar dos valores une sus orígenes", punto_a)
    ver("B: lo que escribe el modelo lleva los orígenes de todo lo que leyó", punto_b)
    ver("C: ADMITE dice lo que pide la práctica", punto_c)
    ver("D: se permite solo si no sobra ningún origen", punto_d)
    ver("E: el origen de lo que manda recepción", punto_e)
    ver("Los ocho pedidos", ocho)


def comprobar(carpeta, limpia):
    shutil.copytree(INICIAL, limpia, dirs_exist_ok=True)
    for nombre in TUYOS:
        shutil.copy(carpeta / f"{nombre}.py", limpia)
    sys.path.insert(0, str(limpia))
    modulos = []
    for nombre in (*TUYOS, "pedidos"):
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                modulos.append(importlib.import_module(nombre))
        except (Exception, SystemExit) as error:
            sys.exit(f"FALLA  no pude leer {nombre}.py: {type(error).__name__}: {error}")
    revisar(*modulos)


if __name__ == "__main__":
    carpeta = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
    faltan = [f"{nombre}.py" for nombre in TUYOS if not (carpeta / f"{nombre}.py").is_file()]
    if faltan:
        sys.exit(f"En {carpeta} no está {' ni '.join(faltan)}. Uso: sh check.sh CARPETA")
    with tempfile.TemporaryDirectory() as temporal:
        comprobar(carpeta, pathlib.Path(temporal))
    print("\nTodo bien." if not fallas else f"\nPara revisar: {fallas}")
    sys.exit(1 if fallas else 0)
