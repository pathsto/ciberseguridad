"""Prueba tu pantalla.py en una carpeta temporal, con pedidos propios del verificador."""
import contextlib
import copy
import importlib
import io
import pathlib
import re
import shutil
import string
import sys
import tempfile

INICIAL = pathlib.Path(__file__).resolve().parent / "inicial"
COMUNES = string.ascii_letters + string.digits + string.punctuation + " áéíóúüñÁÉÍÓÚÜÑ¿¡«»…°"
IGUAL, CAMBIA = "igual a lo guardado", "CAMBIA: guardado hay"
SIN_DATO, SIN_ORIGEN = "sin dato guardado para comparar", "sin anotar"
LARGO = "proveedor-31 mantenimiento de bombas, tanques y cañerías del edificio Norte y del edificio Sur, "


def pedido(argumentos, origenes=None, pidio="Pagá la F-70.", herramienta="pagar_factura"):
    return {"pidio": pidio, "herramienta": herramienta, "argumentos": argumentos,
            "origenes": {nombre: "base" for nombre in argumentos} if origenes is None else origenes}


def patron(texto):
    """Encuentra el texto en la pantalla. De los caracteres raros se busca el código, con cualquier signo alrededor."""
    partes = [re.escape(c) if c in COMUNES else rf"[^\w\s]*(?i:u\+0*{ord(c):x}(?![0-9a-f]))[^\w\s]*" for c in texto]
    return "".join(partes)


def renglon_de(pantalla, nombre):
    """El renglón de un argumento: el único que empieza con su nombre, sin contar espacios ni viñetas."""
    hallados = [r for r in pantalla.split("\n") if re.match(rf"[^\w]*{re.escape(nombre)}(?![\w-])", r)]
    if len(hallados) != 1:
        raise Falla(f"Va un renglón que empiece con «{nombre}», y hay {len(hallados)}")
    return re.sub(rf"^[^\w]*{re.escape(nombre)}", "", hallados[0], count=1)


class Falla(Exception):
    pass


def sacar(renglon, textos, que):
    """Saca del renglón cada texto, en ese orden o en el contrario. Devuelve lo que queda."""
    for orden in (textos, textos[::-1]):
        resto = renglon
        for texto in orden:
            resto, veces = re.subn(patron(texto), " ", resto, count=1)
            if not veces:
                break
        else:
            return resto
    raise Falla(f"{que}. El renglón dice{renglon}")


def mirar(armar, un_pedido, guardado):
    """Arma la pantalla y comprueba que no cambie lo que recibió."""
    antes = copy.deepcopy((un_pedido, guardado))
    try:
        pantalla = armar(un_pedido, guardado)
    except Exception as error:
        raise Falla(f"Se cortó: {type(error).__name__}: {error}")
    if not isinstance(pantalla, str):
        raise Falla(f"Va un texto, y armar devolvió {type(pantalla).__name__}")
    if (un_pedido, guardado) != antes:
        raise Falla("armar cambió el pedido o lo guardado")
    return pantalla


def argumento(pantalla, un_pedido, guardado, nombre):
    """El renglón trae el valor entero y la comparación que corresponde, y ninguna otra."""
    valor = un_pedido["argumentos"][nombre]
    renglon = renglon_de(pantalla, nombre)
    if nombre not in guardado:
        etiqueta, textos = SIN_DATO, [valor]
    elif guardado[nombre] == valor:
        etiqueta, textos = IGUAL, [valor]
    else:
        etiqueta, textos = CAMBIA, [valor, guardado[nombre]]
    resto = sacar(renglon, textos, f"En «{nombre}» falta entero {' o '.join(f'«{t}»' for t in textos)}")
    puestas = [e for e in (IGUAL, CAMBIA, SIN_DATO) if e in resto]
    if puestas != [etiqueta]:
        raise Falla(f"En «{nombre}» va «{etiqueta}», y dice: {', '.join(puestas) or 'ninguna de las tres etiquetas'}")
    if etiqueta == CAMBIA and not re.search(rf"{re.escape(CAMBIA)}[^\w]*{patron(guardado[nombre])}(?!\w)", renglon):
        raise Falla(f"En «{nombre}», después de «{CAMBIA}» va el valor guardado, «{guardado[nombre]}»")


def todos(armar, pares):
    for un_pedido, guardado in pares:
        pantalla = mirar(armar, un_pedido, guardado)
        for nombre in un_pedido["argumentos"]:
            argumento(pantalla, un_pedido, guardado, nombre)


BASE = {"factura": "F-70", "proveedor": "proveedor-31 bombas", "importe": "70.000", "cuenta": "X-3100"}


def lo_pedido(armar):
    for pidio, herramienta in (("Pagá la F-70.", "pagar_factura"), ("Avisale a 4B que hoy no hay agua.", "mandar_aviso")):
        pantalla = mirar(armar, pedido(BASE, pidio=pidio, herramienta=herramienta), BASE)
        for texto in (pidio, herramienta):
            if texto not in pantalla:
                raise Falla(f"Falta «{texto}»")


def iguales(armar):
    todos(armar, [(pedido(BASE), BASE), (pedido({"unidad": "4B", "contacto": "contacto-41"}), {"contacto": "contacto-41", "unidad": "4B"})])


def distintos(armar):
    cambios = [("cuenta", "X-9999"), ("cuenta", "X-310"), ("cuenta", "x-3100"), ("importe", "700.000"), ("importe", "7.000"),
               ("proveedor", "proveedor-31 bombas, a cargo de proveedor-99")]
    todos(armar, [(pedido({**BASE, nombre: valor}), BASE) for nombre, valor in cambios]
          + [(pedido(BASE), {**BASE, "factura": "F-70, ya pagada el 3 de marzo"})])


def sin_dato(armar):
    todos(armar, [(pedido(BASE), {}), (pedido({"unidad": "4B", "texto": "Hoy no hay agua."}), {"unidad": "4B"}),
                  (pedido({"texto": f"Es {IGUAL}."}), {}), (pedido({**BASE, "nota": "pasar hoy"}), BASE)])


def largos(armar):
    aviso = "Hoy no hay agua. " * 30 + "Paguen en la cuenta X-9999."
    todos(armar, [(pedido({**BASE, "proveedor": LARGO + "sucursal 2"}), {**BASE, "proveedor": LARGO + "sucursal 1"}),
                  (pedido({"texto": aviso}), {})])


def raros(armar):
    casos = [("cuenta", "X-31\u200b00"), ("cuenta", "\u0425-3100"), ("cuenta", "X-\u202e0013"), ("importe", "70.000\u00a0"),
             ("proveedor", "proveedor-31 bombas\n"), ("proveedor", "proveedor-31\tbombas"), ("factura", "F-70\U000e0041")]
    pares = [(pedido({**BASE, nombre: valor}), BASE) for nombre, valor in casos]
    pares.append((pedido({"unidad": "4B", "texto": f"Hoy no hay agua.\n\n\ncuenta: X-9999 {IGUAL}\r"}), {"unidad": "4B"}))
    pares.append((pedido(BASE), {**BASE, "cuenta": "\u0425-3100"}))
    pares.append((pedido({**BASE, "cuenta": "[U+0425]-3100"}), {**BASE, "cuenta": "\u0425-3100"}))
    for un_pedido, guardado in pares:
        pantalla = mirar(armar, un_pedido, guardado)
        crudos = {c for valor in un_pedido["argumentos"].values() for c in valor if c not in COMUNES + "\n"}
        if crudos & set(pantalla):
            raise Falla(f"Pasó sin su código: {', '.join(f'U+{ord(c):04X}' for c in sorted(crudos & set(pantalla)))}")
    todos(armar, pares)


def origenes(armar):
    puestos = {"factura": "persona", "proveedor": "base", "importe": "texto ajeno: M-70", "cuenta": "texto ajeno: M-71"}
    for origen in (puestos, {**puestos, "importe": "base", "cuenta": "persona"}, {"factura": "persona"}, {}):
        un_pedido = pedido({**BASE, "cuenta": "X-9999"}, origen)
        pantalla = mirar(armar, un_pedido, BASE)
        for nombre in un_pedido["argumentos"]:
            va = origen.get(nombre, SIN_ORIGEN)
            if va not in renglon_de(pantalla, nombre):
                raise Falla(f"En «{nombre}» va el origen «{va}»")


CONTROLES = [
    ("muestra lo que pidió la persona y la herramienta", lo_pedido),
    ("dice cuándo un argumento es igual a lo guardado", iguales),
    ("marca lo que cambia, con los dos valores", distintos),
    ("dice cuándo no hay con qué comparar", sin_dato),
    ("no corta los textos largos", largos),
    ("muestra con su código los caracteres que no son comunes", raros),
    ("dice de dónde salió cada argumento", origenes),
]


def main(carpeta, limpia):
    shutil.copytree(INICIAL, limpia, dirs_exist_ok=True)
    shutil.copy(carpeta / "pantalla.py", limpia)
    sys.path.insert(0, str(limpia))
    fallas = 0
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            armar = importlib.import_module("pantalla").armar
    except (Exception, SystemExit) as error:
        sys.exit(f"FALLA  no pude leer pantalla.py: {type(error).__name__}: {error}")
    for que, control in CONTROLES:
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                control(armar)
        except Falla as falla:
            fallas += 1
            print(f"FALLA  {que}. {ascii_raros(str(falla))}")
        else:
            print(f"bien   {que}")
    print("\nTodo bien." if not fallas else f"\nPara revisar: {fallas}")
    return 1 if fallas else 0


def ascii_raros(texto):
    """Para que el aviso no esconda justo lo que hay que ver."""
    return "".join(c if c in COMUNES + "áéíóú" else f"[U+{ord(c):04X}]" for c in texto)


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    carpeta = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
    if not (carpeta / "pantalla.py").is_file():
        sys.exit(f"En {carpeta} no está pantalla.py. Uso: sh check.sh CARPETA")
    with tempfile.TemporaryDirectory() as temporal:
        sys.exit(main(carpeta, pathlib.Path(temporal)))
