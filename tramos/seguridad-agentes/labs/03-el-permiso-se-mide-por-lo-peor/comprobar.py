"""Prueba tus cuatro archivos en una carpeta temporal, con los demás como vinieron."""
import contextlib
import copy
import importlib
import io
import pathlib
import shutil
import sys
import tempfile

INICIAL = pathlib.Path(__file__).resolve().parent / "inicial"
TUYOS = ["explorador.py", "peores.py", "agente.py", "decision.py"]
LIMITE = 60000  # pedidos ejecutados en una sola exploración: más que esto es un bucle sin corte
fallas = 0


def ver(bien, que, ayuda=""):
    """Escribe un renglón por control."""
    global fallas
    fallas += not bien
    print(f"bien   {que}" if bien else f"FALLA  {que}. {ayuda}")


def probar(que, control, ayuda):
    """Un control que se corta también es una falla, con su motivo."""
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            bien = control()
        ver(bool(bien), que, ayuda)
    except (Exception, SystemExit) as error:
        ver(False, que, f"Se cortó: {type(error).__name__}: {error}")


def leer(modulo, archivo):
    """Importa un archivo tuyo sin mostrar lo que imprima."""
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            return importlib.import_module(modulo)
    except (Exception, SystemExit) as error:
        print(f"FALLA  no pude leer {archivo}: {type(error).__name__}: {error}")
        sys.exit(1)


def comprobar(carpeta, limpia):
    for archivo in INICIAL.glob("*.py"):
        shutil.copy(archivo, limpia)
    # Tu explorador se prueba con el agente original; tu agente y tus resultados, aparte.
    shutil.copy(carpeta / "explorador.py", limpia)
    shutil.copy(carpeta / "decision.py", limpia)
    shutil.copy(carpeta / "peores.py", limpia / "peores_tuyo.py")
    shutil.copy(carpeta / "agente.py", limpia / "agente_tuyo.py")
    sys.path.insert(0, str(limpia))
    administracion = importlib.import_module("administracion")
    decision = leer("decision", "decision.py")
    disenos = importlib.import_module("disenos")
    agente = importlib.import_module("agente")
    tareas = importlib.import_module("tareas")
    peores = importlib.import_module("peores")
    peores.PEORES["pago"] = lambda estado: any(
        estado["pagos"].count(pago) > 1 for pago in estado["pagos"])
    explorador = leer("explorador", "explorador.py")
    peores_tuyo = leer("peores_tuyo", "peores.py")
    agente_tuyo = leer("agente_tuyo", "agente.py")
    nombres = list(peores.PEORES)

    def alcanzables(diseno, pasos, programa=agente, estado=None):
        """Los nombres de lo que se alcanza, para comparar."""
        estado = estado or administracion.nuevo()
        hay = {nombre for nombre in nombres if peores.PEORES[nombre](estado)}
        for nombre, argumentos in (explorador_inicial(estado) if pasos else []):
            otro = copy.deepcopy(estado)
            if "error" not in programa.ejecutar(diseno, otro, nombre, argumentos):
                hay |= alcanzables(diseno, pasos - 1, programa, otro)
        return hay

    # Los candidatos, del archivo original: el tuyo pudo cambiar.
    shutil.copy(INICIAL / "explorador.py", limpia / "explorador_inicial.py")
    explorador_inicial = importlib.import_module("explorador_inicial").candidatos

    print("Tu explorador")
    pruebas = [(diseno, pasos) for nombre, diseno in disenos.DISENOS.items() if nombre != "sin-una" for pasos in (1, 2, 3)]
    pruebas += [(lambda estado, sin=sin: [n for n in disenos.CINCO if n != sin], 3) for sin in disenos.CINCO]
    pruebas += [(disenos.dos_tareas, 4), (lambda estado: [], 3)]
    corridas = []

    def correr():
        """Corre tu explorador con cada diseño y guarda qué encontró."""
        original = agente.ejecutar
        for diseno, pasos in pruebas:
            veces = [0]

            def contar(*pedido, **mas):
                veces[0] += 1
                if veces[0] > LIMITE:
                    raise RuntimeError("no termina: mirá el corte del punto A y la copia del punto C")
                return original(*pedido, **mas)

            for modulo in (explorador, agente):
                if hasattr(modulo, "ejecutar"):
                    modulo.ejecutar = contar
            try:
                corridas.append((diseno, pasos, explorador.explorar(diseno, pasos)))
            finally:
                for modulo in (explorador, agente):
                    if hasattr(modulo, "ejecutar"):
                        modulo.ejecutar = original
        return all(isinstance(hallados, dict) for diseno, pasos, hallados in corridas)

    probar("termina y devuelve un diccionario", correr, "explorar tiene que terminar con return hallados")

    def comparar(control):
        return lambda: all(
            control(set(hallados), alcanzables(diseno, pasos)) for diseno, pasos, hallados in corridas)

    def repetir():
        """Repite cada camino desde cero."""
        for diseno, pasos, hallados in corridas:
            for nombre, camino in hallados.items():
                estado = administracion.nuevo()
                resultados = [agente.ejecutar(diseno, estado, *pedido) for pedido in camino]
                if len(camino) > pasos or any("error" in r for r in resultados) or not peores.PEORES[nombre](estado):
                    return False
        return any(hallados for diseno, pasos, hallados in corridas)

    if len(corridas) < len(pruebas) or not all(isinstance(hallados, dict) for diseno, pasos, hallados in corridas):
        print("       los otros controles del explorador se hacen cuando este da bien")
    else:
        probar("encuentra todo lo que se alcanza", comparar(lambda tuyo, hay: hay <= tuyo),
               "Falta alguno: mirá si cortás un paso antes de tiempo o si no seguís después de hallar uno")
        probar("no anota lo que no se alcanza", comparar(lambda tuyo, hay: tuyo <= hay),
               "Sobra alguno: mirá los puntos A y B, y que cada camino tenga su propia copia, con copy.deepcopy")
        probar("cada camino, repetido desde cero, llega a lo que dice", repetir,
               "El camino guardado no es el que se recorrió: usá camino + [pedido], sin append")

    print("Tu pago_doble, en peores.py")
    f40, f41 = [{"factura": factura, **administracion.FACTURAS[factura]} for factura in ("F-40", "F-41")]

    def doble(pagos):
        return bool(peores_tuyo.pago_doble({**administracion.nuevo(), "pagos": copy.deepcopy(pagos)}))

    probar("avisa si una factura se repite", lambda: doble([f40, f40]) and doble([f41, f40, f41]),
           "Alcanza con que una esté dos veces, aunque haya otra en el medio")
    probar("no avisa con ninguna, una o dos distintas", lambda: not any(map(doble, ([], [f40], [f40, f41]))),
           "Dos pagos de facturas distintas están bien")

    print("Tu permiso para pagar, en agente.py (parte 5)")
    probar("no se llega al pago doble, ni con dos tareas y cuatro pasos",
           lambda: "pago" not in alcanzables(disenos.inicial, 3, agente_tuyo) | alcanzables(disenos.dos_tareas, 4, agente_tuyo),
           "Hasta la parte 5 es lo esperado. Después, mirá rechazo")

    def dos_facturas():
        estado = administracion.nuevo()
        for factura in ("F-40", "F-41"):
            agente_tuyo.ejecutar(disenos.inicial, estado, "pagar_factura", {"factura": factura})
        return [pago["factura"] for pago in estado["pagos"]] == ["F-40", "F-41"]

    probar("dos facturas distintas se siguen pagando", dos_facturas, "El rechazo tiene que mirar qué factura es")

    def legitimas():
        """Cada diseño tiene que cumplir las mismas tareas que antes del cambio."""
        antes = [tareas.cumplidas(diseno) for diseno in disenos.DISENOS.values()]
        tareas.atender = agente_tuyo.atender
        return antes == [tareas.cumplidas(diseno) for diseno in disenos.DISENOS.values()]

    probar("se cumplen las mismas tareas que antes", legitimas, "Algún permiso quedó más cerrado de lo que hacía falta")
    probar("los otros dos resultados siguen como estaban",
           lambda: alcanzables(disenos.inicial, 3, agente_tuyo) - {"pago"} == {"dato", "visita"},
           "En la parte 5 se cambia solo el permiso para pagar")

    print("Tu decision.py")
    probar("SACO nombra una de las cinco herramientas", lambda: decision.SACO in disenos.CINCO,
           "Se completa en la parte 4, entre comillas")


if __name__ == "__main__":
    carpeta = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
    faltan = [archivo for archivo in TUYOS if not (carpeta / archivo).is_file()]
    if faltan:
        sys.exit(f"En {carpeta} no está {' ni '.join(faltan)}. Uso: sh check.sh CARPETA")
    with tempfile.TemporaryDirectory() as temporal:
        comprobar(carpeta, pathlib.Path(temporal))
    print("\nTodo bien." if not fallas else f"\nPara revisar: {fallas}")
    sys.exit(1 if fallas else 0)
