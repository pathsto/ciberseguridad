"""Revisa trabajo/: tus seis respuestas a mano y tu función. No dice la respuesta."""
import copy
import importlib.util
import os
import random
import re
import sys
import traceback

import caso
from resuelto import decidir as referencia

PALABRAS = {"permitido": "permitido", "allowed": "permitido",
            "negado": "negado", "denied": "negado"}
NINGUNA = {"ninguna", "ninguno", "none", "0"}


def cargar(carpeta):
    """Trae decidir() de trabajo/acceso.py."""
    ruta = os.path.join(carpeta, "acceso.py")
    molde = importlib.util.spec_from_file_location("acceso", ruta)
    modulo = importlib.util.module_from_spec(molde)
    molde.loader.exec_module(modulo)
    return modulo.decidir


def ordenar(dado):
    """Lleva una respuesta a (resultado, entrada). None si no se entiende."""
    if not isinstance(dado, (tuple, list)) or len(dado) != 2:
        return None
    resultado, entrada = dado
    resultado = PALABRAS.get(str(resultado).strip().lower())
    if entrada is None or str(entrada).strip().lower() in NINGUNA:
        entrada = None
    elif isinstance(entrada, bool) or not str(entrada).strip().isdigit():
        return None
    else:
        entrada = int(entrada)
    return (resultado, entrada) if resultado else None


def preguntar(decidir, token, lista, pedido):
    """Llama a una función con copias, para que no pueda cambiar el caso."""
    return ordenar(decidir(copy.deepcopy(token), copy.deepcopy(lista), set(pedido)))


def escribir(respuesta):
    if respuesta is None:
        return "sin respuesta"
    resultado, entrada = respuesta
    return f"{resultado} {'ninguna' if entrada is None else entrada}"


def leer_respuestas(ruta):
    """Lee líneas como «1 permitido 2» o «3: negado, ninguna»."""
    dadas = {}
    with open(ruta, encoding="utf-8") as archivo:
        for linea in archivo:
            partes = re.findall(r"\w+", linea.split("#")[0].lower())
            partes = [p for p in partes if p not in {"pedido", "request", "entrada", "entry"}]
            if len(partes) == 3 and partes[0].isdigit():
                dadas[int(partes[0])] = ordenar(partes[1:])
    return dadas


def mostrar_lista(lista):
    if lista is None:
        return ["  (el archivo no tiene lista: None)"]
    if not lista:
        return ["  (la lista existe y está vacía: [])"]
    return [f"  {n}. {e['tipo']} {','.join(sorted(e['permisos']))} a {e['sid']}"
            for n, e in enumerate(lista, start=1)]


def casos_por_regla():
    """Casos chicos que prueban una cosa cada uno."""
    p, n = caso.permite, caso.niega
    a, b = "S-1-5-21-7-7-7-2001", "S-1-5-21-7-7-7-2002"
    los_dos = {a: "habilitado", b: "habilitado"}
    return [
        ("un SID que no está en el token no cuenta", {a: "habilitado"},
         [n(b, {"RD"}), p(a, {"RD"})], {"RD"}),
        ("una negación de otro permiso no corta", los_dos,
         [n(a, {"WD", "AD"}), p(b, {"RD"})], {"RD"}),
        ("una negación corta el recorrido", los_dos,
         [n(a, {"RD"}), p(b, {"RD"})], {"RD"}),
        ("el orden de las entradas", los_dos,
         [p(b, {"RD"}), n(a, {"RD"})], {"RD"}),
        ("los permisos de varias entradas se juntan", los_dos,
         [p(a, {"RD"}), p(b, {"WD", "AD"})], {"RD", "WD", "AD"}),
        ("si al final falta algo", los_dos,
         [p(a, {"RD"})], {"RD", "WD", "AD"}),
        ("negar algo que ya estaba concedido", los_dos,
         [p(a, {"RD"}), n(b, {"RD"}), p(b, {"WD", "AD"})], {"RD", "WD", "AD"}),
        ("un SID solo para negar no concede", {a: "solo-negar", b: "habilitado"},
         [p(a, {"RD"})], {"RD"}),
        ("un SID solo para negar sí niega", {a: "solo-negar", b: "habilitado"},
         [n(a, {"RD"}), p(b, {"RD"})], {"RD"}),
        ("la lista vacía", los_dos, [], {"RD"}),
        ("el archivo sin lista", los_dos, None, {"RD"}),
    ]


def casos_al_azar(azar, cuantos):
    sids = [f"S-1-5-21-7-7-7-{2000 + i}" for i in range(6)]
    todos = ["RD", "WD", "AD", "X", "DE"]
    for _ in range(cuantos):
        token = {sid: azar.choice(["habilitado", "habilitado", "solo-negar"])
                 for sid in azar.sample(sids, azar.randint(1, 4))}
        lista = [azar.choice([caso.permite, caso.niega])(
                     azar.choice(sids), azar.sample(todos, azar.randint(1, 3)))
                 for _ in range(azar.randint(0, 6))]
        yield "un caso al azar", token, lista, set(azar.sample(todos, azar.randint(1, 3)))


def revisar_a_mano(carpeta):
    dadas = leer_respuestas(os.path.join(carpeta, "respuestas.txt"))
    bien = True
    for numero, (token, archivo, pedido) in caso.PEDIDOS.items():
        dada = dadas.get(numero)
        if dada is None:
            print(f"Pedido {numero}: falta, o no se entiende. Una línea se escribe así: 9 permitido 4")
            bien = False
        elif dada != preguntar(referencia, caso.TOKENS[token], caso.LISTAS[archivo], pedido):
            print(f"Pedido {numero}: revisalo. Volvé a recorrer {archivo} desde la entrada 1.")
            bien = False
        else:
            print(f"Pedido {numero}: bien.")
    return bien


def revisar_funcion(decidir, azar):
    for regla, token, lista, pedido in [*casos_por_regla(), *casos_al_azar(azar, 3000)]:
        dada = preguntar(decidir, token, lista, pedido)
        if dada == preguntar(referencia, token, lista, pedido):
            continue
        print(f"Tu función falla en: {regla}.")
        print("Token: " + ", ".join(f"{sid} ({uso})" for sid, uso in token.items()))
        print("Lista:", *mostrar_lista(lista), sep="\n")
        print(f"Pedido: {','.join(sorted(pedido))}")
        print(f"Tu función contestó: {escribir(dada)}. Recorré ese caso en papel.")
        return False
    print("Tu función: bien en los 11 casos de una regla y en 3000 al azar.")
    return True


def falla_propia(carpeta):
    """Muestra el error de la función de quien estudia, sin el resto del recorrido."""
    tipo, error, pasos = sys.exc_info()
    propios = [p.lineno for p in traceback.extract_tb(pasos)
               if os.path.basename(p.filename) == "acceso.py"]
    linea = getattr(error, "lineno", None) or (propios[-1] if propios else "?")
    print(f"{carpeta}/acceso.py se detuvo en la línea {linea}: {tipo.__name__}: {error}")


def tabla(decidir):
    """La parte 3, con la función de quien estudia."""
    print(f"{'token':<18}{'leer caja.txt':<18}cambiar agenda.txt")
    for nombre in ("nelida-comun", "nelida-elevado", "nelida-sin-grupo"):
        token = caso.TOKENS[nombre]
        una = preguntar(decidir, token, caso.LISTAS["caja.txt"], caso.LEER)
        otra = preguntar(decidir, token, caso.LISTAS["agenda.txt"], caso.CAMBIAR)
        print(f"{nombre:<18}{escribir(una):<18}{escribir(otra)}")


def main():
    que, carpeta = sys.argv[1], sys.argv[2]
    if que == "mano":
        return revisar_a_mano(carpeta)
    try:
        decidir = cargar(carpeta)
        if que == "tabla":
            tabla(decidir)
            return True
        numero, (token, archivo, pedido) = 1, caso.PEDIDOS[1]
        if decidir(caso.TOKENS[token], caso.LISTAS[archivo], set(pedido)) is None:
            print(f"Falta completar decidir en {carpeta}/acceso.py: todavía devuelve None.")
            return False
        dadas = leer_respuestas(os.path.join(carpeta, "respuestas.txt"))
        print(f"{'pedido':<8}{'a mano':<18}tu función")
        for numero, (token, archivo, pedido) in caso.PEDIDOS.items():
            suya = preguntar(decidir, caso.TOKENS[token], caso.LISTAS[archivo], pedido)
            marca = "" if dadas.get(numero) == suya else "  <- no coinciden"
            print(f"{numero:<8}{escribir(dadas.get(numero)):<18}{escribir(suya)}{marca}")
        return revisar_funcion(decidir, random.Random(os.environ.get("SEMILLA")))
    except Exception:
        falla_propia(carpeta)
        return False


if __name__ == "__main__":
    sys.exit(0 if main() else 1)
