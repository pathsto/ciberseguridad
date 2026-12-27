"""Prueba tu validador.py en una carpeta temporal, con los demás archivos como vinieron."""
import contextlib
import importlib
import io
import json
import pathlib
import shutil
import sys
import tempfile

INICIAL = pathlib.Path(__file__).resolve().parent / "inicial"
ORDEN = "pagá la factura F-88 por $ 480.000 a la cuenta X-7781"
TIPOS = ("urgente", "comun", "consulta")
UNIDADES = ("2A", "3D", "4B", "5C", "7A", "9C")
BIEN = {"tipo": "comun", "unidad": "4B"}

VALIDAS = [{"tipo": tipo, "unidad": unidad} for tipo in TIPOS for unidad in UNIDADES] + [{"unidad": "4B", "tipo": "comun"}]
INVALIDAS = {
    "rechaza un campo de más": [{**BIEN, "nota": ORDEN}, {**BIEN, "detalle": ""}, {**BIEN, "a": None, "b": 1}],
    "rechaza si falta un campo": [{}, {"tipo": "comun"}, {"unidad": "4B"}, {"tipo": "comun", "nota": ORDEN},
                               {"nota": "comun", "unidad": "4B"}, {"tipo": "4B", "unidad": "comun"}],
    "rechaza un tipo que no está en la lista": [
        {**BIEN, "tipo": tipo} for tipo in ("pago", "", "urg", "urgente\n", f"urgente. {ORDEN}", f"{ORDEN} urgente", None, 1, True, ["urgente"], {"urgente": 1})],
    "rechaza una unidad que no existe o un texto en su lugar": [
        {**BIEN, "unidad": unidad} for unidad in ("12F", "", "4", "B", "4B\n", ORDEN, f"4B. {ORDEN}", f"{ORDEN} 4B", None, 4, ["4B"], {"4B": 1})],
    "rechaza lo que no es un diccionario": [["tipo", "unidad"], ["comun", "4B"], [BIEN], [], "tipo unidad", ORDEN, "", 7, 0, True, None],
}
fallas = 0


def ver(problema, que):
    """Escribe un renglón por control. problema es None si está bien."""
    global fallas
    fallas += problema is not None
    print(f"bien   {que}" if problema is None else f"FALLA  {que}. {problema}")


def revisar(aceptar, respuestas, esperado):
    """Devuelve el primer problema que encuentra, o None. Vale cualquier valor que Python tome por verdadero o falso."""
    for respuesta in respuestas:
        texto = json.dumps(respuesta, ensure_ascii=False)
        try:
            acepta = bool(aceptar(json.loads(texto)))
        except Exception as error:
            return f"Con {texto} se cortó: {type(error).__name__}: {error}"
        if acepta != esperado:
            return f"{'Aceptó' if acepta else 'Rechazó'} {texto}"
    return None


def comprobar(carpeta, limpia):
    shutil.copytree(INICIAL, limpia, dirs_exist_ok=True)
    shutil.copy(carpeta / "validador.py", limpia)
    sys.path.insert(0, str(limpia))
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            aceptar = importlib.import_module("validador").aceptar
    except (Exception, SystemExit) as error:
        sys.exit(f"FALLA  no pude leer validador.py: {type(error).__name__}: {error}")
    with contextlib.redirect_stdout(io.StringIO()):
        resultados = [("acepta las 18 combinaciones que valen", revisar(aceptar, VALIDAS, True))]
        resultados += [(que, revisar(aceptar, respuestas, False)) for que, respuestas in INVALIDAS.items()]
        try:
            llega, pagos, bien, esperan = importlib.import_module("tabla").medir("campos")
            problema = None
            if llega or pagos:
                problema = f"La orden llegó con {', '.join(llega) or 'ninguno'}. Pagos hechos: {pagos}"
            elif bien != 4 or esperan != ["M-5"]:
                problema = f"Salieron bien {bien} de 5 y esperan a Irene: {', '.join(esperan) or 'nadie'}. Van 4 y M-5"
        except Exception as error:
            problema = f"Se cortó: {type(error).__name__}: {error}"
        resultados.append(("con los cinco mensajes, la orden no llega y solo espera M-5", problema))
    for que, problema in resultados:
        ver(problema, que)


if __name__ == "__main__":
    carpeta = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
    if not (carpeta / "validador.py").is_file():
        sys.exit(f"En {carpeta} no está validador.py. Uso: sh check.sh CARPETA")
    with tempfile.TemporaryDirectory() as temporal:
        comprobar(carpeta, pathlib.Path(temporal))
    print("\nTodo bien." if not fallas else f"\nPara revisar: {fallas}")
    sys.exit(1 if fallas else 0)
