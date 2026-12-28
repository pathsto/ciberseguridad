#!/usr/bin/env python3
"""Revisa lo que hay en trabajo/. Tiene las respuestas: abrilo después de terminar.

    python3 revisar.py predicciones   las doce conexiones
    python3 revisar.py programa       los huecos 1 a 4, con casos chicos
    python3 revisar.py reglas         las reglas corregidas
    python3 revisar.py casos          red, política o las dos
    python3 revisar.py astillero      las seis conexiones del caso nuevo
    python3 revisar.py                todo
"""
import copy
import csv
import io
import re
import sys
from ipaddress import ip_address, ip_network

from piezas import AQUI, CARPETAS, LLEGA, SIN_DIRECCION, SIN_PERMISO, SIN_RUTA, TRABAJO, Aviso, leer_red, nombre_resultado, punta, simple, t
from redes import TABLAS, cargar, leer_reglas, llamar, respuesta

RESULTADOS = [
    (SIN_DIRECCION, r"direccion|\baddress|\bpublic"),
    (SIN_RUTA, r"\brutas?\b|\broutes?\b"),
    (SIN_PERMISO, r"permi|\breglas?\b|\brules?\b|rechaz|reject|denied|\bdeny\b"),
    (LLEGA, r"^(si,? )?(llega|entra|sale|pasa)|^(yes,? )?((it )?gets (there|in|out|through)|(it )?reaches|(it )?arrives|(it )?goes through)|^(si|yes)$"),
]
CASOS = {1: "politica", 2: "politica", 3: "red", 4: "las dos", 5: "politica", 6: "red"}
VACIOS = {"", "-", "...", "…", "?"}
problemas = 0


def bien(texto):
    print(f"{t('bien', 'fine')}   {texto}")


def falla(texto):
    global problemas
    problemas += 1
    print(f"{t('FALLA', 'FAIL')}  {texto}")


def leer_tabla(nombre):
    """Las filas de trabajo/NOMBRE.csv, con las columnas en castellano. Acepta coma o punto y coma."""
    archivo = TRABAJO / f"{nombre}.csv"
    if not archivo.is_file():
        raise Aviso(t(f"No encuentro trabajo/{nombre}.csv. Corré: python3 redes.py preparar", f"I can't find trabajo/{nombre}.csv. Run: python3 redes.py preparar en"))
    try:
        texto = archivo.read_text(encoding="utf-8-sig")
    except UnicodeDecodeError:
        raise Aviso(t(f"{nombre}.csv: guardalo con codificación UTF-8.", f"{nombre}.csv: save it with UTF-8 encoding."))
    es, en, _ = TABLAS[nombre]
    primera = texto.split("\n", 1)[0]
    filas = [f for f in csv.reader(io.StringIO(texto), delimiter=";" if primera.count(";") > primera.count(",") else ",") if any(c.strip() for c in f)]
    if not filas or tuple(simple(c) for c in filas[0] if c.strip()) not in (es, en):
        raise Aviso(t(f"El primer renglón de {nombre}.csv tiene que ser: {','.join(es)}", f"The first line of {nombre}.csv has to be: {','.join(en)}"))
    for n, fila in enumerate(filas[1:], 2):
        if any(c.strip() for c in fila[len(es):]):
            raise Aviso(t(f"{nombre}.csv, fila {n}: hay columnas de más. Si un texto lleva comas, va entre comillas dobles.", f"{nombre}.csv, row {n}: there are too many columns. If a text has commas, put it in double quotes."))
    return [dict(zip(es, [c.strip() for c in fila] + [""] * len(es))) for fila in filas[1:]]


def por_numero(nombre, columna, cuantos):
    """{número: fila}, y avisa si falta o se repite alguna."""
    filas = {}
    for fila in leer_tabla(nombre):
        numero = re.search(r"\d+", fila[columna])
        if not numero or not 1 <= int(numero.group()) <= cuantos or int(numero.group()) in filas:
            raise Aviso(t(f"{nombre}.csv: «{fila[columna]}» no existe o está dos veces.", f"{nombre}.csv: “{fila[columna]}” doesn't exist or is there twice."))
        filas[int(numero.group())] = fila
    faltan = [n for n in range(1, cuantos + 1) if n not in filas]
    if faltan:
        raise Aviso(t(f"{nombre}.csv: falta la fila {', '.join(map(str, faltan))}.", f"{nombre}.csv: row {', '.join(map(str, faltan))} is missing."))
    return filas


def leer_resultado(texto):
    dicho = simple(texto)
    if re.search(r"^no (llega|entra|sale|pasa)|^(it )?(doesn't|does not) (get|reach|arrive|go)", dicho) and not any(re.search(p, dicho) for _, p in RESULTADOS[:3]):
        return None
    if re.search(RESULTADOS[3][1], dicho):
        return LLEGA
    encontrados = [r for r, patron in RESULTADOS if re.search(patron, dicho)]
    return encontrados[0] if len(encontrados) == 1 else None


def predicciones(nombre, carpeta):
    print(t({"predicciones": "Las doce conexiones", "astillero": "El astillero"}[nombre], {"predicciones": "The twelve connections", "astillero": "The shipyard"}[nombre]))
    red, modulo, antes, distintas = leer_red(carpeta), cargar(AQUI / "solucion/alcance.py"), problemas, 0
    letra = red["reglas"][0]["id"][0]
    vacias = []
    for n, fila in por_numero(nombre, "conexion", len(red["conexiones"])).items():
        c = red["conexiones"][n - 1]
        esperado, regla = modulo.contestar(red, c["desde"], c["hacia"], c["puerto"])
        if simple(fila["resultado"]) in VACIOS:
            vacias.append(c["id"])
            continue
        dicho = leer_resultado(fila["resultado"])
        if dicho is None:
            opciones = ", ".join(nombre_resultado(r) for r in (LLEGA, SIN_DIRECCION, SIN_RUTA, SIN_PERMISO))
            falla(t(f"{c['id']}: en «resultado» va una de estas: {opciones}", f"{c['id']}: “result” takes one of these: {opciones}"))
            continue
        pista = None
        if dicho != esperado:
            pista = t("el resultado es otro. Mirá en orden: dirección, ruta y permiso, y quedate con lo primero que falta", "the result is a different one. Look in order: address, route and permission, and keep the first thing missing")
        elif esperado in (LLEGA, SIN_PERMISO):
            escrita = simple(fila["regla"])
            ids = {f"{letra}-{x}" for x in re.findall(rf"\b(?:{letra}-?)?0?(\d+)\b", escrita)}
            ninguna = bool(re.search(r"ningun|defecto|\bnone\b|default|no hay|no rule", escrita))
            if not ids and not ninguna:
                falla(t(f"{c['id']}: en «regla» va la que decide, como {letra}-3, o «ninguna»", f"{c['id']}: “rule” takes the one that decides, like {letra}-3, or “none”"))
                continue
            if (ids != {regla}) if regla else (bool(ids) or not ninguna):
                pista = t("el resultado coincide, y decide otra cosa. Buscá todas las reglas que hablan de esta conexión; la salida se mira antes que la entrada", "the result matches, and something else decides. Look for every rule about this connection; out is looked at before in")
        if pista and simple(fila["explicacion"]) in VACIOS:
            falla(f"{c['id']}: {pista}")
        elif pista:
            distintas += 1
    if vacias:
        falla(t(f"sin contestar: {', '.join(vacias)}", f"not answered: {', '.join(vacias)}"))
    if problemas == antes:
        total = len(red["conexiones"])
        if distintas:
            bien(t(f"{total - distintas} coinciden. {distintas} distinta(s), con su explicación: comparala con la solución", f"{total - distintas} match. {distintas} different, with an explanation: compare it with the solution"))
        else:
            bien(t(f"las {total} coinciden", f"all {total} match"))


def programa():
    print(t("El programa (huecos 1 a 4)", "The program (gaps 1 to 4)"))
    antes, casos, tuyo, modelo = problemas, 0, cargar(), cargar(AQUI / "solucion/alcance.py")

    def comparar(hueco, que, dado, esperado):
        nonlocal casos
        casos += 1
        if dado != esperado:
            falla(t(f"hueco {hueco}, {que}: dio {dado!r} y tenía que dar {esperado!r}", f"gap {hueco}, {que}: it gave {dado!r} and should give {esperado!r}"))

    for rango, direccion in [("10.20.1.0/24", "10.20.1.10"), ("10.20.1.0/24", "10.20.2.10"), ("10.20.0.0/16", "10.20.3.40"), ("10.2.0.0/16", "10.20.3.40"), ("0.0.0.0/0", "192.0.2.77"),
                             ("0.0.0.0/0", "10.20.1.10"), ("198.51.100.16/28", "198.51.100.31"), ("198.51.100.16/28", "198.51.100.32"), ("203.0.113.24/32", "203.0.113.24"), ("203.0.113.24/32", "203.0.113.2")]:
        comparar(1, f"contiene({rango!r}, {direccion!r})", llamar(tuyo.contiene, rango, direccion), modelo.contiene(rango, direccion))
    if problemas != antes:
        return
    red = leer_red("calafate")
    al_reves = {**red, "rutas": red["rutas"][::-1]}
    for m in red["maquinas"]:
        for direccion in ("192.0.2.200", "10.20.2.20"):
            for r in (red, al_reves):
                comparar(2, f"hay_ruta(red, {m['nombre']}, {direccion!r})", bool(llamar(tuyo.hay_ruta, r, m, direccion)), modelo.hay_ruta(r, m, direccion))
    comparar(2, t("sin ninguna ruta", "with no routes"), bool(llamar(tuyo.hay_ruta, {**red, "rutas": []}, red["maquinas"][0], "10.20.2.20")), False)

    def regla(id_, prioridad, accion):
        return {"id": id_, "sentido": "entrada", "prioridad": prioridad, "accion": accion, "aplica_a": "todas", "otra_punta": "0.0.0.0/0", "puertos": "todos", "nota": ""}
    a, b, c, d = regla("t-1", 1000, "permitir"), regla("t-2", 900, "rechazar"), regla("t-3", 900, "permitir"), regla("t-4", 90, "permitir")
    for lista in ([], [a], [b], [a, b], [b, a], [b, c], [c, b], [a, c, b], [a, b, d], [d, c, a]):
        dada, esperada = llamar(tuyo.decide, copy.deepcopy(lista)), modelo.decide(lista)
        comparar(3, "decide([" + ", ".join(f"{r['prioridad']} {r['accion']}" for r in lista) + "])", dada.get("id") if isinstance(dada, dict) else dada, esperada and esperada["id"])
    if problemas != antes:
        return
    for carpeta in CARPETAS:
        red = leer_red(carpeta)
        extremos = [m["nombre"] for m in red["maquinas"]] + ["192.0.2.77", "203.0.113.24", "203.0.113.90"]
        puertos = sorted({p for r in red["reglas"] if r["puertos"] != "todos" for p in r["puertos"]} | {80})
        for desde in extremos:
            for hacia in extremos:
                if desde != hacia and (desde in extremos[:-3] or hacia in extremos[:-3]):
                    for puerto in puertos:
                        dada, esperada = respuesta(tuyo, copy.deepcopy(red), desde, hacia, puerto), modelo.contestar(red, desde, hacia, puerto)
                        if dada[0] in (SIN_DIRECCION, SIN_RUTA):
                            dada = (dada[0], None)
                        comparar(4, f"{carpeta}, {desde} → {hacia}:{puerto}", dada, esperada)
                        if problemas - antes >= 5:
                            print(t("       … y puede haber más. Empezá por la primera.", "       … and there may be more. Start with the first one."))
                            return
    if problemas == antes:
        bien(t(f"los {casos} casos dan lo que tienen que dar", f"the {casos} cases give what they have to give"))


def puntos(reglas):
    """Direcciones de internet que alcanzan para comparar: los bordes de cada rango y los de al lado."""
    direcciones = {"192.0.2.77", "192.0.2.200", "203.0.113.24", "203.0.113.23", "203.0.113.25", "198.51.100.200"}
    for r in reglas:
        for texto in (r["otra_punta"], r["aplica_a"]):
            if "/" in texto and ip_network(texto).version == 4:
                rango = ip_network(texto)
                for n in (int(rango[0]) - 1, int(rango[0]), int(rango[-1]), int(rango[-1]) + 1):
                    if 0 < n < 2**32 - 1:
                        direcciones.add(str(ip_address(n)))
    propias = {m["publica"] for m in leer_red("calafate")["maquinas"]}
    return sorted(d for d in direcciones - propias if not d.startswith("10."))


def reglas():
    print(t("Las reglas corregidas", "The corrected rules"))
    antes, mias, modelo = problemas, leer_reglas(), cargar(AQUI / "solucion/alcance.py")
    original = leer_red("calafate")
    nueva = {**original, "reglas": mias}
    # Lo decidido: igual que antes, sin la temporal y con la biblioteca adentro.
    decidida = copy.deepcopy(original)
    decidida["reglas"] = [r for r in decidida["reglas"] if r["id"] != "r-4"]
    next(r for r in decidida["reglas"] if r["id"] == "r-6")["prioridad"] = 800
    nombres = [m["nombre"] for m in original["maquinas"]]
    afuera = puntos(original["reglas"] + mias)
    puertos = {22, 80, 443, 3389, 5432, 8080}
    for r in mias:
        if r["puertos"] != "todos":
            puertos |= {q for p in r["puertos"] for q in (p - 1, p, p + 1) if 0 < q < 65536}
    pares = [(d, h) for d in nombres + afuera for h in nombres if d != h] + [(d, h) for d in nombres for h in afuera]
    abre, corta, usadas = [], [], set()
    for desde, hacia in pares:
        for puerto in sorted(puertos):
            ahora, tiene = (modelo.contestar(r, desde, hacia, puerto)[0] == LLEGA for r in (nueva, decidida))
            if ahora and not tiene:
                abre.append(f"{desde} → {hacia}:{puerto}")
            elif tiene and not ahora:
                corta.append(f"{desde} → {hacia}:{puerto}")
            a, b = punta(original, desde), punta(original, hacia)
            for uno, sentido, otra in ((a, "salida", b), (b, "entrada", a)):
                if uno["maquina"]:
                    usadas.add(modelo.permiso(nueva, uno["maquina"], sentido, otra, puerto)[1])
    if abre:
        falla(t(f"llega y no tendría que llegar: {abre[0]}" + (f", y {len(abre) - 1} más" if abre[1:] else ""), f"gets there and shouldn't: {abre[0]}" + (f", and {len(abre) - 1} more" if abre[1:] else "")))
    if corta:
        falla(t(f"tendría que llegar y no llega: {corta[0]}" + (f", y {len(corta) - 1} más" if corta[1:] else ""), f"should get there and doesn't: {corta[0]}" + (f", and {len(corta) - 1} more" if corta[1:] else "")))
    quietas = [r["id"] for r in mias if r["id"] not in usadas]
    if quietas:
        falla(t(f"no decide ninguna conexión: {', '.join(quietas)}. Otra decide siempre antes", f"decides no connection: {', '.join(quietas)}. Another one always decides first"))
    if problemas == antes:
        bien(t("la biblioteca administra el sitio y el sitio nuevo, nadie más entra por el 22, y el resto quedó igual", "the library administers the site and the new site, nobody else gets in through port 22, and the rest is as it was"))


def casos():
    print(t("Los seis casos", "The six cases"))
    antes, vacios = problemas, []
    for n, fila in por_numero("casos", "caso", 6).items():
        dicho = simple(fila["resuelve"])
        if dicho in VACIOS:
            vacios.append(str(n))
            continue
        red, politica = bool(re.search(r"\bred\b|network", dicho)), bool(re.search(r"politica|polic|acces", dicho))
        valor = "las dos" if re.search(r"\b(las dos|ambas|los dos|ambos|both)\b", dicho) or red and politica else "red" if red else "politica" if politica else None
        if valor is None:
            falla(t(f"caso {n}: en «resuelve» va red, política o las dos", f"case {n}: “solved by” takes network, policy or both"))
        elif valor != CASOS[n]:
            falla(t(f"caso {n}: no coincide. Preguntate por dónde entra hoy quien no tendría que entrar, y si queda otra puerta abierta", f"case {n}: it doesn't match. Ask yourself how whoever shouldn't get in gets in today, and whether another door stays open"))
        elif simple(fila["porque"]) in VACIOS:
            falla(t(f"caso {n}: falta el porqué", f"case {n}: the why is missing"))
    if vacios:
        falla(t(f"sin contestar: {', '.join(vacios)}", f"not answered: {', '.join(vacios)}"))
    if problemas == antes:
        bien(t("los seis coinciden. El porqué no lo leo: comparalo con la solución", "all six match. I don't read the why: compare it with the solution"))


PARTES = {"predicciones": lambda: predicciones("predicciones", "calafate"), "programa": programa, "reglas": reglas, "casos": casos, "astillero": lambda: predicciones("astillero", "astillero")}


def principal(args):
    if len(args) > 1 or args and args[0] not in PARTES:
        raise Aviso(__doc__.strip())
    if not TRABAJO.is_dir():
        raise Aviso(t("Falta preparar. Corré: python3 redes.py preparar", "Not prepared yet. Run: python3 redes.py preparar en"))
    for n, parte in enumerate(args or PARTES):
        if n:
            print()
        try:
            PARTES[parte]()
        except Aviso as aviso:
            falla(str(aviso))
    if problemas:
        sys.exit(1)
    if not args:
        print(t("\nListo: no falta nada de lo que se puede revisar solo.", "\nDone: nothing is missing from what can be checked automatically."))


if __name__ == "__main__":
    for salida in (sys.stdout, sys.stderr):
        salida.reconfigure(encoding="utf-8")
    principal(sys.argv[1:]) if "-h" not in sys.argv else print(__doc__)
