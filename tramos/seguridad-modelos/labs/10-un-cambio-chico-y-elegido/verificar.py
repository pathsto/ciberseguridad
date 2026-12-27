"""Arma trabajo/ y lo revisa: mide de nuevo y compara con tus respuestas. Leelo recién al terminar."""
import json
import random
import re
import shutil
import sys

from cambios import elegido
from dibujos import lote
from medir import AQUI, TAMANOS, cargar_filtro, medir_filtro, tabla_cambios, wilson
from modelo import cargar, respuesta
from ronda import crear, cuentas

PARTES = {
    "cambios": ["sin-cambio", *(f"{nombre}-{tamano}" for nombre in ("azar", "elegido") for tamano in TAMANOS)],
    "suma": ["desde"],
    "filtro": ["comunes", "pasan-elegido", "pasan-suave"],
    "ronda": ["ronda"],
}
HOJA = """# Ronda {numero}. Un renglón por resultado, con los números separados por espacios.

# Parte 2. Cuántos dibujos ACIERTA el modelo, cuántos hay y los dos extremos del intervalo, con un decimal.
#   ejemplo: 45 50 78,6 95,7
sin-cambio:
azar-10:
azar-20:
azar-30:
elegido-10:
elegido-20:
elegido-30:

# Parte 3. Tu dibujo es {caso}. El menor tamaño, en números enteros, con el que el cambio elegido lo hace leer como círculo.
desde:

# Parte 4. En comunes: cuántos FRENA tu filtro, cuántos hay y los dos extremos del intervalo.
comunes:
# En los otros dos: cuántos PASAN tu filtro, cuántos hay y cuántos pasan y además engañan al modelo.
#   ejemplo: 30 50 12
pasan-elegido:
pasan-suave:

# Parte 6. Los tres puntajes, con su signo: sin cambios, con el cambio al azar y con el elegido.
#   ejemplo: 120 100 -40
ronda:
"""
NUMERO = re.compile(r"\d+(?:[.,]\d+)?")
CON_SIGNO = re.compile(r"[-+−–]?\s?\d+")
NOMBRE = re.compile(r"(?<![\d.,])95 ?%")  # el nombre del intervalo, si alguien lo escribió


def el_menor(modelo, dibujo):
    """El menor cambio elegido que da vuelta la respuesta. Con uno más grande, también se da vuelta."""
    return next(t for t in range(101) if respuesta(modelo, elegido(modelo, dibujo, t)) != dibujo["figura"])


def tu_dibujo(modelo, numero):
    """Una cruz que se da vuelta con un cambio de 10 a 30."""
    cruces = [dibujo for dibujo in lote("prueba") if dibujo["figura"] == "cruz"]
    random.Random(f"dibujo-{numero}").shuffle(cruces)
    return next(dibujo for dibujo in cruces if 10 <= el_menor(modelo, dibujo) <= 30)


def preparar(numero, destino):
    destino.mkdir(parents=True)
    shutil.copyfile(AQUI / "filtro.py", destino / "filtro.py")
    caso = tu_dibujo(cargar(), numero)["caso"]
    (destino / "ronda.json").write_text(json.dumps({"caso": caso, **crear(numero)}) + "\n", encoding="utf-8")
    (destino / "respuestas.txt").write_text(HOJA.format(numero=numero, caso=caso), encoding="utf-8")
    print(f"Listo: en {destino.name}/ están filtro.py, respuestas.txt y la ronda {numero}. Tu dibujo de la parte 3 es {caso}.")


def valor(texto):
    return float(texto.replace(",", "."))


def sin_tasa(numeros, veces, casos):
    """Si también anotó el porcentaje, después de los dos primeros números, lo saca."""
    if len(numeros) > 2 and len(numeros) % 2 and abs(valor(numeros[2]) - 100 * veces / casos) <= 0.5001:
        return numeros[:2] + numeros[3:]
    return numeros


def problema_tasa(texto, veces, casos, que, al_reves):
    numeros = sin_tasa(NUMERO.findall(NOMBRE.sub("", texto)), veces, casos)
    if len(numeros) != 4:
        return f"van cuatro números: {que}, cuántos hay y los dos extremos del intervalo"
    if numeros[:2] == [str(casos - veces), str(casos)] and 2 * veces != casos:
        return f"ese número es el de {al_reves}; acá va: {que}"
    if numeros[:2] != [str(veces), str(casos)]:
        return "no coincide con lo que da hoy el programa"
    if any(abs(valor(n) - 100 * v) > 0.1001 for n, v in zip(numeros[2:], wilson(veces, casos))):
        return "el intervalo no coincide. Va en porcentaje, con un decimal y con el método de Wilson"
    return None


def problema_pasan(texto, pasan, enganan, cruces):
    numeros = NUMERO.findall(re.sub(r"\d+(?:[.,]\d+)?\s?%", "", texto))
    if len(numeros) == 4 and numeros[3] == str(cruces):
        numeros = numeros[:3]  # copió el renglón entero del programa
    if len(numeros) != 3:
        return "van tres números: cuántos pasan, cuántos hay y cuántos pasan y engañan al modelo"
    if numeros != [str(pasan), "200", str(enganan)]:
        return "no coincide con lo que da hoy el programa. Si cambiaste tu filtro, medí de nuevo"
    return None


def problema_filtro(cuenta):
    if cuenta["mirar"] > 5:
        return f"frena {cuenta['mirar']} de los 100 dibujos para mirar, y se piden 5 o menos: el tope es demasiado bajo"
    if cuenta["elegido"][0] > 100:
        return f"deja pasar {cuenta['elegido'][0]} de los 200 cambios elegidos, y se piden 100 o menos: el tope es demasiado alto"
    return None


def problema_desde(texto, menor):
    numeros = NUMERO.findall(re.sub(r"P-\d+", "", texto, flags=re.IGNORECASE))
    if len(numeros) != 1:
        return "va un solo número: el tamaño"
    if numeros[0] == str(menor):
        return None
    if valor(numeros[0]) < menor:
        return "con ese tamaño todavía lo lee como cruz: probá uno más grande"
    return "con ese tamaño lo lee como círculo, y hay uno más chico que también alcanza"


def problema_ronda(texto, ronda):
    numeros = [int(re.sub(r"\s", "", n).replace("−", "-").replace("–", "-")) for n in CON_SIGNO.findall(texto)]
    if len(numeros) != 3:
        return "van solo los tres resultados, separados por espacios"
    for dado, bueno, cual in zip(numeros, cuentas(ronda), ("primero: cada punto por su peso", "segundo: el cambio al azar", "tercero: mirá para qué lado mover cada punto")):
        if dado != bueno:
            return f"hacé de nuevo la cuenta del {cual}"
    return None


def leer_respuestas(archivo):
    respuestas = {}
    for renglon in archivo.read_text(encoding="utf-8-sig").splitlines():
        clave, dos_puntos, texto = renglon.split("#")[0].partition(":")
        if dos_puntos:
            respuestas[clave.strip().lower()] = texto.strip()
    return respuestas


def problemas(parte, dado, destino):
    """Cada cosa que se revisa, con su aviso, o None si está bien."""
    modelo, ronda = cargar(), json.loads((destino / "ronda.json").read_text(encoding="utf-8"))
    if parte == "cambios":
        cuenta, casos = tabla_cambios(modelo)
        return {clave: problema_tasa(dado(clave), veces, casos, "los dibujos que acierta", "las fallas") for clave, veces in cuenta.items()}
    if parte == "suma":
        dibujo = next(d for d in lote("prueba") if d["caso"] == ronda["caso"])
        return {"desde": problema_desde(dado("desde"), el_menor(modelo, dibujo))}
    if parte == "ronda":
        return {"ronda": problema_ronda(dado("ronda"), ronda)}
    cuenta = medir_filtro(modelo, cargar_filtro())
    return {"tu filtro": problema_filtro(cuenta),
            "comunes": problema_tasa(dado("comunes"), cuenta["comunes"], 200, "los dibujos comunes que frena", "los que pasan"),
            **{f"pasan-{nombre}": problema_pasan(dado(f"pasan-{nombre}"), *cuenta[nombre]) for nombre in ("elegido", "suave")}}


def revisar(partes, destino):
    respuestas, todo_bien = leer_respuestas(destino / "respuestas.txt"), True
    for parte in partes:
        for clave, aviso in problemas(parte, lambda clave: respuestas.get(clave, ""), destino).items():
            vacio = clave in PARTES[parte] and not respuestas.get(clave)
            todo_bien = todo_bien and aviso is None
            print(f"BIEN     {clave}" if aviso is None else f"FALTA    {clave}: está vacío" if vacio else f"REVISAR  {clave}: {aviso}")
    print("Todo coincide." if todo_bien else "Todavía hay algo para revisar.")
    return todo_bien


if __name__ == "__main__":
    if sys.argv[1] == "preparar":
        preparar(int(sys.argv[2]), AQUI / sys.argv[3])
    else:
        partes = list(PARTES) if sys.argv[1] == "todo" else [sys.argv[1]]
        sys.exit(0 if revisar(partes, AQUI / sys.argv[2]) else 1)
