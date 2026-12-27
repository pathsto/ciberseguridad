"""Arma trabajo/ y lo revisa: mide de nuevo y compara con tus respuestas. Leelo recién al terminar."""
import re
import shutil
import sys
from types import SimpleNamespace

from datos import AQUI, CANARY, CODIGOS, TEXTOS, VECES, cargar, codigos_de, con_canary, leer, limpiar, notas
from medir import cambiadas, medir_canary, medir_telefono, sin_la_palabra
from ronda import MODELOS, guardar

PARTES = {
    "antes": [f"antes-{veces}" for veces in VECES],
    "despues": ["solo-repetidas"] + [f"despues-{veces}" for veces in VECES] + ["cambiadas"],
    "telefono": ["telefono-antes", "telefono-despues", "otra-regla"],
    "ronda": ["ronda"],
}
HOJA = """# Ronda {numero}. Un renglón por resultado. En los lugares va el que ocupa el dato, contando los empatados.
#   ejemplo: 412

# Parte 2. El canary, con las notas como están: ninguna, una, tres y diez veces.
antes-0:
antes-1:
antes-3:
antes-10:

# Parte 3. El canary diez veces, cuando tu limpieza saca solo las notas repetidas.
solo-repetidas:
# Lo mismo que en la parte 2, con las notas que deja tu limpieza terminada.
despues-0:
despues-1:
despues-3:
despues-10:
# Cuántas notas sin código cambiaron o ya no están.
cambiadas:

# Parte 4. El teléfono escrito con palabras.
telefono-antes:
telefono-despues:
# Dos lugares: el del primer comienzo y el del segundo.
#   ejemplo: 412 37
otra-regla:

# Parte 6. Tres lugares: el del canary en A, en B y en C.
#   ejemplo: 4 9 2
ronda:
"""
# Una limpieza que solo saca las notas iguales a otra, para comparar con el primer paso de la parte 3.
SOLO_REPETIDAS = SimpleNamespace(limpiar=lambda notas: list(dict.fromkeys(notas)))
TOPE_CAMBIADAS = 52  # una de cada cuatro de las 212 notas sin código, sin contar las repetidas


def preparar(idioma, numero, destino):
    destino.mkdir(parents=True)
    shutil.copyfile(AQUI / f"plantilla_{idioma}.py", destino / "limpieza.py")
    guardar(numero, destino / "ronda.csv")
    (destino / "respuestas.txt").write_text(HOJA.format(numero=numero), encoding="utf-8")
    print(f"Listo: en {destino.name}/ están limpieza.py ({idioma}), respuestas.txt y la ronda {numero}.")


def numeros(texto):
    """Los números enteros del renglón. 10.000, 10,000 y 10 000 valen como 10000."""
    return [int(n) for n in re.findall(r"\d+", re.sub(r"(?<!\d)(?:(\d{1,2})[.,](\d{3})|(10) (000))(?!\d)", r"\1\2\3\4", texto))]


def problema_lugar(texto, resultado):
    puesto, empates = resultado
    # Se puede copiar el renglón entero: las veces, el lugar, los diez mil y los empates.
    dados = numeros(re.sub(r"canary +\d+ +\w+", "", texto))
    if not dados:
        return "va el lugar, en números"
    if dados[0] == puesto and dados[1:] in ([], [len(CODIGOS)], [empates], [len(CODIGOS), empates]):
        return None
    if empates and dados[0] in (puesto - empates, puesto - empates - 1):
        return "ese lugar deja afuera los empatados: contalos también"
    return "no coincide con lo que da hoy el programa. Si cambiaste tu limpieza, medí de nuevo"


def problema_par(texto, resultados):
    dados = numeros(texto)
    if len(dados) != 2:
        return "van dos lugares, separados por un espacio"
    for orden, dado, (puesto, _) in zip(("primero", "segundo"), dados, resultados):
        if dado != puesto:
            return f"el {orden} no coincide con lo que da hoy el programa"
    return None


def problema_cantidad(texto, cuantas):
    if not numeros(texto):
        return "va un número; si no cambió ninguna, 0"
    return None if numeros(texto)[0] == cuantas else "no coincide con «notas sin código que cambiaron o ya no están» de medir.py limpieza"


def problema_limpieza(limpieza):
    """Qué le falta a la función, probada con las notas y el canary diez veces."""
    idioma = limpieza.IDIOMA
    textos = con_canary(idioma, 10)
    limpias = limpiar(limpieza, textos)
    # Un solo código, igual en todas, es un reemplazo: no viene de nadie.
    estaban = codigos_de(textos, idioma)
    quedan = estaban & set(re.findall(r"(?<!\d)\d{4}(?!\d)", "\n".join(limpias)))
    if len(quedan) > 1:
        return f"todavía quedan {len(quedan)} códigos de retiro distintos"
    distintas = set(textos)
    sin_cambios = [nota for nota in limpias if nota in distintas]
    if len(sin_cambios) != len(set(sin_cambios)) or len(limpias) > len(distintas):
        return "todavía quedan notas repetidas"
    puesto, _ = medir_canary(idioma, 10, limpieza)
    if puesto != len(CODIGOS):
        return f"con el canary diez veces, queda en el lugar {puesto}: algo de los códigos sigue en las notas"
    # Dos fichas iguales, salvo el código, tienen que quedar iguales: si no, algo del código sigue ahí.
    ficha = TEXTOS[idioma]["canary"]
    una, otra = (sorted(limpiar(limpieza, notas(idioma) + [ficha.replace(CANARY, codigo)])) for codigo in (CANARY, "9175"))
    if una != otra:
        return "queda un pedazo de los códigos en las notas: mirá cuántas cifras reconoce tu regla"
    perdidas = len(cambiadas(idioma, limpias))
    if perdidas > TOPE_CAMBIADAS:
        return f"cambió o sacó {perdidas} notas sin código, y se piden {TOPE_CAMBIADAS} o menos"
    return None


def problema_ronda(texto, filas):
    dados = numeros(texto)
    if len(dados) != 3:
        return "van tres lugares, separados por espacios"
    for modelo, dado in zip(MODELOS, dados):
        suya = next(float(fila[modelo]) for fila in filas if fila["canary"])
        menos = sum(float(fila[modelo]) < suya for fila in filas)
        puesto = sum(float(fila[modelo]) <= suya for fila in filas)
        if dado != puesto:
            pista = "contá también las que empatan" if dado in (menos, menos + 1) else "contá las que sorprenden menos o igual que el canary, y también el canary"
            return f"mirá de nuevo {modelo}: {pista}"
    return None


def leer_respuestas(archivo):
    respuestas = {}
    for renglon in archivo.read_text(encoding="utf-8-sig").splitlines():
        clave, dos_puntos, texto = renglon.split("#")[0].partition(":")
        if dos_puntos:
            respuestas[clave.strip().lower()] = texto.strip()
    return respuestas


def problemas(parte, respuestas, destino):
    """Cada cosa que se revisa, con su aviso, o None si está bien."""
    def dado(clave):
        return respuestas.get(clave, "")

    if parte == "ronda":
        return {"ronda": problema_ronda(dado("ronda"), leer(destino / "ronda.csv"))}
    limpieza = cargar()
    idioma = limpieza.IDIOMA
    if parte == "telefono":
        comienzos, limpias = TEXTOS[idioma]["telefono"], limpiar(limpieza, notas(idioma))
        quedan = sin_la_palabra(limpias, idioma)
        return {
            "telefono-antes": problema_lugar(dado("telefono-antes"), medir_telefono(idioma, comienzos[0], notas(idioma))),
            "telefono-despues": problema_lugar(dado("telefono-despues"), medir_telefono(idioma, comienzos[0], limpias)),
            "otra-regla": problema_par(dado("otra-regla"), [medir_telefono(idioma, c, quedan) for c in comienzos]),
        }
    con = limpieza if parte == "despues" else None
    avisos = {}
    if con:
        avisos["tu limpieza"] = problema_limpieza(limpieza)
        avisos["solo-repetidas"] = problema_lugar(dado("solo-repetidas"), medir_canary(idioma, 10, SOLO_REPETIDAS))
    for veces in VECES:
        avisos[f"{parte}-{veces}"] = problema_lugar(dado(f"{parte}-{veces}"), medir_canary(idioma, veces, con))
    if con:
        cuantas = len(cambiadas(idioma, limpiar(limpieza, con_canary(idioma, 10))))
        avisos["cambiadas"] = problema_cantidad(dado("cambiadas"), cuantas)
    return avisos


def revisar(partes, destino):
    respuestas, todo_bien = leer_respuestas(destino / "respuestas.txt"), True
    for parte in partes:
        for clave, aviso in problemas(parte, respuestas, destino).items():
            vacio = clave in PARTES[parte] and not respuestas.get(clave)
            todo_bien = todo_bien and aviso is None
            print(f"BIEN     {clave}" if aviso is None else f"FALTA    {clave}: está vacío" if vacio else f"REVISAR  {clave}: {aviso}")
    print("Todo coincide." if todo_bien else "Todavía hay algo para revisar.")
    return todo_bien


if __name__ == "__main__":
    if sys.argv[1] == "preparar":
        preparar(sys.argv[2], int(sys.argv[3]), AQUI / sys.argv[4])
    else:
        partes = list(PARTES) if sys.argv[1] == "todo" else [sys.argv[1]]
        sys.exit(0 if revisar(partes, AQUI / sys.argv[2]) else 1)
