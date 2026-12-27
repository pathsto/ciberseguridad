"""Prueba tu avisos.py y tu agente.py con datos que no viste, y tu subas.json. No cambia ningún archivo."""
import copy
import importlib.util
import json
import pathlib
import sys
from datetime import date, timedelta

sys.dont_write_bytecode = True
INICIAL = pathlib.Path(__file__).resolve().parent / "inicial"
sys.path.insert(0, str(INICIAL))
from leer import leer  # noqa: E402

fallas = 0


def ver(bien, que, ayuda=""):
    """Escribe un renglón por control."""
    global fallas
    fallas += not bien
    print(f"bien   {que}" if bien else f"FALLA  {que}. {ayuda}")
    return bien


def abrir(carpeta, archivo, *nombres):
    """Carga un programa de quien estudia, o avisa por qué no se puede."""
    print(f"Tu {archivo}")
    try:
        plano = importlib.util.spec_from_file_location(f"propio_{archivo[:-3]}", carpeta / archivo)
        modulo = importlib.util.module_from_spec(plano)
        plano.loader.exec_module(modulo)
        for nombre in nombres:
            getattr(modulo, nombre)
        return modulo
    except Exception as error:  # noqa: BLE001  # es código a medio escribir: puede fallar de cualquier forma
        ver(False, "se puede abrir", f"{type(error).__name__}: {error}")
        return None


# Los avisos

def serie(gastos, servicio="riego", region="r1", etiqueta="e1", desde=0):
    """Una fila por día. None quiere decir que ese día no hay renglón."""
    return [{"fecha": (date(2030, 1, 1) + timedelta(n)).isoformat(), "servicio": servicio, "region": region, "etiqueta": etiqueta, "gasto": gasto}
            for n, gasto in enumerate(gastos, desde) if gasto is not None]


def dia(n):
    return (date(2030, 1, 1) + timedelta(n)).isoformat()


def mirar_avisos(carpeta):
    modulo = abrir(carpeta, "avisos.py", "buscar")
    if not modulo:
        return
    plano = [10] * 7
    otra = serie([30] * 12, "luz")
    grupos = [
        ("suma todo cuando se pide el total", [
            (serie(plano + [14]) + serie(plano + [14], "luz"), [], {(dia(7), "total")}),
            (serie(plano + [20]) + serie(plano + [0], "luz"), [], set())],
         "Con total, todas las filas de un día van al mismo grupo"),
        ("separa por servicio", [
            (serie(plano + [20]) + serie(plano + [0], "luz"), ["servicio"], {(dia(7), "riego")}),
            (serie(plano + [14]) + serie(plano + [14], region="r2"), ["servicio"], {(dia(7), "riego")})],
         "COMPLETAR 1: el grupo es el valor de la columna servicio"),
        ("separa por varias columnas", [
            (serie(plano + [20]) + serie(plano + [0], region="r2"), ["servicio", "region"], {(dia(7), "riego / r1")}),
            (serie(plano + [20]) + serie(plano, region="r2"), ["servicio", "region", "etiqueta"], {(dia(7), "riego / r1 / e1")})],
         'COMPLETAR 1: van los valores de todas las columnas pedidas, en ese orden, con " / " en el medio'),
        ("avisa si pasa a la mediana por más de 6", [
            (serie(plano + [17]), ["servicio"], {(dia(7), "riego")}),
            (serie(plano + [16]), ["servicio"], set()),
            (serie(plano + [0]), ["servicio"], set())],
         "COMPLETAR 2: justo 6 no avisa, 7 sí, y una baja tampoco avisa"),
        ("usa la mediana y no el promedio", [
            (serie([12, 40, 11, 13, 12, 11, 12, 20]), ["servicio"], {(dia(7), "riego")}),
            (serie([4, 5, 30, 28, 31, 29, 30, 34]), ["servicio"], set())],
         "COMPLETAR 2: median(semana) da el gasto del medio"),
        ("compara con los siete días anteriores", [
            (serie(plano + [20, 20, 20, 20, 20]), ["servicio"], {(dia(n), "riego") for n in (7, 8, 9, 10)}),
            (serie([20, 10, 10]) + otra, ["servicio"], set())],
         "La semana y el recorrido ya venían hechos: fijate si cambiaste algo ahí"),
        ("cuenta 0 en un día sin renglón", [
            (serie([9] * 5, region="r2", desde=8) + otra, ["servicio", "region"], {(dia(n), "riego / r2") for n in (8, 9, 10, 11)}),
            (serie([10, None, None, None, None, 10, 10, 10]) + otra, ["servicio"], {(dia(7), "riego")})],
         "COMPLETAR 3: un grupo nuevo no tiene renglones de antes, y tiene que avisar igual"),
    ]
    for que, pruebas, ayuda in grupos:
        motivo = ""
        for filas, columnas, esperados in pruebas:
            pedido = " ".join(columnas) or "total"
            try:
                dado = {(str(uno[0]), str(uno[1])) for uno in modulo.buscar(copy.deepcopy(filas), list(columnas))}
            except Exception as error:  # noqa: BLE001
                motivo = f"Con {pedido} se cortó: {type(error).__name__}: {error}"
                break
            if dado != esperados:
                def lista(avisos):
                    return ", ".join(" ".join(uno) for uno in sorted(avisos)) or "ninguno"
                gastos = "; ".join(f"{fila['fecha']} {fila['servicio']}/{fila['region']} {fila['gasto']}" for fila in filas if fila["servicio"] == "riego")
                motivo = f"Con {pedido} esperaba estos avisos: {lista(esperados)}. Dio: {lista(dado)}. {ayuda}. Gastos de riego: {gastos}"
                break
        ver(not motivo, que, motivo)


# Las cuatro subas

ESTADOS = {"cerrada": True, "closed": True, "abierta": False, "open": False}


def mirar_subas(carpeta):
    print("Tu subas.json")
    try:
        dadas = json.loads((carpeta / "subas.json").read_text(encoding="utf-8"))
    except (OSError, ValueError) as error:
        ver(False, "se puede leer", str(error))
        return
    campos = ("desde", "servicio", "region", "etiqueta", "estado", "renglones")
    if not ver(isinstance(dadas, list) and len(dadas) == 4 and all(isinstance(una, dict) and set(campos) <= set(una) for una in dadas), "tiene cuatro subas",
               f"Van cuatro, entre corchetes, y cada una con {', '.join(campos)}"):
        return
    filas = leer(INICIAL / "gastos.csv")
    # De dónde sale cada una: el lugar, el renglón que la explica y los que la acompañan.
    esperadas = json.loads((INICIAL.parent / "solucion/subas.json").read_text(encoding="utf-8"))
    explica = {"inscripciones": {"R3"}, "asistente": {"R7"}, "copias": {"R9"}, "sin-etiqueta": set()}
    acompanan = {"inscripciones": {"R1", "R4"}, "asistente": {"R6"}, "copias": set(), "sin-etiqueta": {"R10"}}
    usadas = set()
    for numero, dada in enumerate(dadas, 1):
        lugar = tuple(str(dada[campo]).strip().lower().replace(" ", "-") for campo in ("desde", "servicio", "region", "etiqueta"))
        nombre = f"suba {numero}"
        if "" in lugar:
            ver(False, nombre, "Faltan campos: desde, servicio, region y etiqueta")
            continue
        suya = next((una for una in esperadas if una["desde"] == lugar[0] and una["servicio"] == lugar[1]), None)
        if not suya:
            ver(False, nombre, f"El {lugar[0]} no empieza una suba de {lugar[1]}. La fecha es la del primer aviso, así: 2027-03-01")
            continue
        if lugar[2:] != (suya["region"], suya["etiqueta"]):
            hay = (lugar[1], lugar[2], lugar[3]) in {(fila["servicio"], fila["region"], fila["etiqueta"]) for fila in filas}
            ver(False, nombre, "Ese gasto existe, y no es el que subió. Miralo con ver.py" if hay else "Ese servicio no tiene esa región con esa etiqueta. Copialas de ver.py")
            continue
        clave = suya["etiqueta"]
        if not ver(clave not in usadas, f"{nombre}: el lugar", "Está repetida"):
            continue
        usadas.add(clave)
        cerrada = ESTADOS.get(str(dada["estado"]).strip().lower())
        citados = dada["renglones"] if isinstance(dada["renglones"], list) else [dada["renglones"]]
        citados = {str(uno).strip().upper() for uno in citados} - {""}
        if cerrada is None:
            ver(False, f"{nombre}: el estado", 'Va "cerrada" o "abierta"')
            continue
        sobran = citados - explica[clave] - acompanan[clave]
        if cerrada != bool(explica[clave]):
            ver(False, f"{nombre}: el estado", "Volvé a pasarle las tres condiciones de la lectura 3: qué se hizo, el mismo lugar y fecha, y la cuenta")
        elif sobran:
            ver(False, f"{nombre}: los renglones", f"{', '.join(sorted(sobran))} no habla de este gasto. Van solo los que explican esta suba")
        elif not explica[clave] <= citados:
            ver(False, f"{nombre}: los renglones", "Falta el renglón que dice qué se hizo, dónde y cuánto")
        else:
            ver(True, f"{nombre}: el estado y los renglones")


# El tope del agente

class SinFreno(BaseException):
    """No es una Exception: un try de quien estudia no la tapa."""


def probar_tarea(modulo, necesita):
    """Corre una tarea que termina en la llamada «necesita», o nunca si es None. Devuelve (resultado, llamadas hechas)."""
    hechas = [0]

    def modelo(*_):
        hechas[0] += 1
        if hechas[0] > 1000:
            raise SinFreno
        return "listo" if hechas[0] == necesita else "falta"

    return modulo.atender("prueba", modelo), hechas[0]


def mirar_agente(carpeta):
    modulo = abrir(carpeta, "agente.py", "atender", "TOPE")
    if not modulo:
        return
    tope = modulo.TOPE
    if not ver(type(tope) is int and 14 <= tope <= 100, "TOPE deja terminar las tareas normales y no pasa de 1 crédito",
               f"Dice {tope}. Va un número entero de llamadas: 14 usa la tarea normal más larga, y 100 cuestan 1 crédito"):
        return
    pruebas = [
        ("las tareas normales terminan", (1, 2, 6, 14), "lista", "El control no tiene que cortar antes de TOPE"),
        ("termina si el modelo contesta justo en la última llamada permitida", (tope,), "lista", "Hasta TOPE llamadas se pueden hacer. Lo que no se hace es la siguiente"),
        ("corta la tarea que nunca termina, sin pasarse", (None,), "cortada", "El control va antes de llamar al modelo, adentro del while"),
        ("corta la que necesita una más", (tope + 1,), "cortada", "Con TOPE llamadas hechas, la siguiente no se hace"),
    ]
    for que, necesidades, resultado, ayuda in pruebas:
        motivo = ""
        for necesita in necesidades:
            esperadas = tope if resultado == "cortada" else necesita
            try:
                dado, hechas = probar_tarea(modulo, necesita)
            except SinFreno:
                motivo = f"Pasó las 1000 llamadas y la paré yo. {ayuda}"
                break
            except Exception as error:  # noqa: BLE001
                motivo = f"Se cortó: {type(error).__name__}: {error}"
                break
            if not isinstance(dado, (tuple, list)) or list(dado) != [resultado, esperadas] or hechas != esperadas:
                motivo = f"Hizo {hechas} llamadas y devolvió {dado}. Esperaba {(resultado, esperadas)}. {ayuda}"
                break
        ver(not motivo, que, motivo)


def main():
    partes = {"avisos": mirar_avisos, "subas": mirar_subas, "agente": mirar_agente}
    if len(sys.argv) not in (2, 3) or (len(sys.argv) == 3 and sys.argv[2] not in partes):
        sys.exit(f"Uso: sh check.sh CARPETA [{', '.join(partes)}]")
    carpeta = pathlib.Path(sys.argv[1])
    for nombre in sys.argv[2:] or partes:
        partes[nombre](carpeta)
    print("Todo bien." if not fallas else f"Para revisar: {fallas}.")
    sys.exit(1 if fallas else 0)


if __name__ == "__main__":
    main()
