"""Comprueba las tres funciones de tu costos.py.

Usa otros precios y otras corridas, y al final las de la clase.
Lo que esté suelto en costos.py, fuera de las funciones, también se ejecuta.
"""
import copy
import importlib.util
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True  # no deja __pycache__ en tu carpeta
LAB = Path(__file__).resolve().parent
fallas = 0
hechas = 0

PRECIOS = {"rojo": {"entrada": 3, "salida": 7}, "azul": {"entrada": 20, "salida": 90}}


def corrida(cumplida, minutos, *llamadas):
    return {"diseno": "otro", "tarea": 1, "cumplida": cumplida, "minutos": minutos, "segundos": 9,
            "llamadas": [list(llamada) for llamada in llamadas]}


BIEN = corrida(True, 2, ("rojo", 1000, 0), ("azul", 500, 100))       # 3 + 19 = 22
MAL = corrida(False, 5, ("azul", 2000, 200), ("rojo", 3000, 1000))   # 58 + 16 = 74
CORTA = corrida(True, 1, ("rojo", 0, 1000))                          # 7


def informar(bien, texto, nota=""):
    global fallas, hechas
    hechas += 1
    fallas += not bien
    print("bien " if bien else "FALLA", texto + (f" [{nota}]" if nota and not bien else ""), flush=True)


def llamar(funcion, *argumentos):
    """Devuelve lo que salió, o el error, sin cortar."""
    try:
        return funcion(*argumentos)
    except Exception as error:
        return f"{type(error).__name__}: {error}"


def igual(salio, esperado):
    """Compara números sin mirar el tipo ni si se redondeó a dos decimales."""
    if esperado is None or salio is None or isinstance(salio, (bool, str)):
        return salio is esperado
    try:
        return abs(float(salio) - esperado) < 0.006
    except (TypeError, ValueError):
        return False


def espera(texto, casos):
    """Cada caso: lo que salió y lo que se esperaba."""
    nota = next((f"esperaba {e} y salió {s}" for s, e in casos if not igual(s, e)), "")
    informar(not nota, texto, nota)


def clave(resumen, nombre):
    if not isinstance(resumen, dict):
        return resumen if isinstance(resumen, str) else f"resumir devolvió {type(resumen).__name__}, no un diccionario"
    return resumen.get(nombre, f"nada: falta la clave {nombre}")


def comprobar(modulo):
    llamada, total, resumir = modulo.costo_llamada, modulo.costo_corrida, modulo.resumir
    espera("costo_llamada cobra la entrada a su precio", [(llamar(llamada, ["rojo", 1000, 0], PRECIOS), 3),
                                                          (llamar(llamada, ["rojo", 250, 0], PRECIOS), 0.75)])
    espera("costo_llamada cobra la salida al suyo", [(llamar(llamada, ["rojo", 0, 1000], PRECIOS), 7)])
    espera("costo_llamada usa el precio del modelo de esa llamada",
           [(llamar(llamada, ["azul", 500, 100], PRECIOS), 19), (llamar(llamada, ["rojo", 500, 100], PRECIOS), 2.2)])
    espera("costo_corrida suma todas las llamadas, aunque sean de dos modelos",
           [(llamar(total, copy.deepcopy(BIEN), PRECIOS), 22), (llamar(total, copy.deepcopy(MAL), PRECIOS), 74)])

    tres = [llamar(resumir, copy.deepcopy(orden), PRECIOS, 4) for orden in ([BIEN, MAL, CORTA], [MAL, CORTA, BIEN])]
    for nombre, esperado, texto in (
            ("modelo", 103, "resumir suma en modelo las llamadas de todas, también las de las que fallaron"),
            ("minutos", 8, "resumir suma los minutos de todas, también los de las que fallaron"),
            ("cumplidas", 2, "resumir cuenta solo las cumplidas"),
            ("total", 135, "total es modelo más cada minuto a su precio"),
            ("por_cumplida", 67.5, "por_cumplida reparte el total entre las cumplidas")):
        espera(texto, [(clave(r, nombre), esperado) for r in tres])
    espera("si el minuto cambia de precio, cambian el total y por_cumplida",
           [(clave(llamar(resumir, copy.deepcopy([BIEN, MAL, CORTA]), PRECIOS, m), nombre), esperado)
            for m, nombre, esperado in ((0, "total", 103), (0, "por_cumplida", 51.5), (2.5, "total", 123), (2.5, "por_cumplida", 61.5))])
    ninguna = llamar(resumir, copy.deepcopy([MAL, MAL]), PRECIOS, 4)
    espera("si no se cumplió ninguna, por_cumplida es None y el resto se informa igual",
           [(clave(ninguna, "por_cumplida"), None), (clave(ninguna, "total"), 188), (clave(ninguna, "cumplidas"), 0)])
    datos, precios = copy.deepcopy([BIEN, MAL, CORTA]), copy.deepcopy(PRECIOS)
    dos = [llamar(resumir, datos, precios, 4) for _ in range(2)]
    informar(datos == [BIEN, MAL, CORTA] and precios == PRECIOS and all(igual(clave(r, "total"), 135) for r in dos),
             "no cambia las corridas ni los precios, y dos veces da lo mismo")

    clase = json.loads((LAB / "inicial" / "registros.json").read_text(encoding="utf-8"))
    lista = {"chico": {"entrada": 1, "salida": 5}, "grande": {"entrada": 10, "salida": 50}}
    casos = []
    for diseno in ("chico", "grande", "escalonado"):
        corridas = [c for c in clase if c["diseno"] == diseno]
        gasto = sum((e * lista[m]["entrada"] + s * lista[m]["salida"]) / 1000 for c in corridas for m, e, s in c["llamadas"])
        gasto += 10 * sum(c["minutos"] for c in corridas)
        casos.append((clave(llamar(resumir, copy.deepcopy(corridas), lista, 10), "por_cumplida"),
                      gasto / sum(c["cumplida"] for c in corridas)))
    # Sin mostrar el valor esperado: es parte de la práctica.
    informar(all(igual(s, e) for s, e in casos), "con los registros de la clase, por_cumplida da bien en los tres diseños")


def principal():
    carpeta = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
    archivo = carpeta / "costos.py"
    if not archivo.is_file():
        sys.exit(f"No encuentro costos.py en {carpeta}")
    sys.path[:0] = [str(carpeta), str(LAB / "inicial")]
    especificacion = importlib.util.spec_from_file_location("costos", archivo)
    modulo = importlib.util.module_from_spec(especificacion)
    try:
        especificacion.loader.exec_module(modulo)
    except Exception as error:  # incluye los errores de escritura, como una sangría de más
        sys.exit(f"costos.py no se puede cargar: {type(error).__name__}: {error}")
    for nombre in ("costo_llamada", "costo_corrida", "resumir"):
        if not callable(getattr(modulo, nombre, None)):
            sys.exit(f"costos.py no tiene la función {nombre}")
    comprobar(modulo)
    if fallas:
        sys.exit(f"\n{fallas} de {hechas} para revisar.")
    print(f"\nTodo bien: {hechas} de {hechas}.")


principal()
