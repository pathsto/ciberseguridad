#!/usr/bin/env python3
"""Revisa lo que hay en trabajo/. Tiene las respuestas: abrilo después de terminar.

    python3 revisar.py dibujo       tus flechas
    python3 revisar.py programa     los huecos 1 a 3, con nubes chicas
    python3 revisar.py llega        lo que previste, contra el recorrido
    python3 revisar.py corte        trabajo/nube.json: caminos cortados y tareas que siguen andando
    python3 revisar.py parque       las cinco identidades del parque
    python3 revisar.py              todo
"""
import csv
import io
import json
import re
import sys

from caminos import INGLES, TABLAS, cargar, en_texto, llamar
from piezas import (AQUI, CUALQUIERA, CUENTA, EC2, TRABAJO, Aviso, arn, identidades, leer_nube, permitido,
                    puede_escribir, puntos_de_partida, simple, t)

VACIOS = {"", "-", "...", "…", "?"}
PASOS = {"tomar": r"tom\w*|take\w*|assume\w*", "abrir": r"abr\w*|open\w*", "clave": r"claves?|keys?", "maquina": r"maquinas?|machines?", "escribir": r"escrib\w*|writ\w*"}
TODO = r"cualquier permiso|cualquier cosa|todo|any permission|anything|everything|any"
# Las flechas que no salen de quien administra, con las líneas que las permiten.
FLECHAS = {
    ("role/publicar-sitio", "maquina", "role/catalogo-web"): {"CrearMaquina", "PonerRol"},
    ("role/publicar-sitio", "maquina", "role/copias"): {"CrearMaquina", "PonerRol"},
    ("user/marga", "clave", "user/celia"): {"RenovarClaves"},
    ("user/marga", "clave", "user/nahuel"): {"RenovarClaves"},
    ("user/marga", "clave", "user/teo"): {"RenovarClaves"},
    ("user/marga", "clave", "user/carteleria"): {"RenovarClaves"},
    ("user/teo", "tomar", "role/mantenimiento"): {"TeoLoToma"},
    ("role/mantenimiento", "escribir", CUALQUIERA): {"AjustarPermisos"},
}
S3 = "arn:aws:s3:::red-calafate-"
PUEDEN = ("user/celia", "user/nahuel", "role/copias")
problemas = 0


def bien(texto):
    print(f"{t('bien', 'fine')}   {texto}")


def nota(texto):
    print(f"{t('nota', 'note')}   {texto}")


def falla(texto):
    global problemas
    problemas += 1
    print(f"{t('FALLA', 'FAIL')}  {texto}")


def leer_tabla(nombre):
    """Las filas de trabajo/NOMBRE.csv, con las columnas en castellano. Acepta coma o punto y coma."""
    archivo = TRABAJO / f"{nombre}.csv"
    if not archivo.is_file():
        raise Aviso(t(f"No encuentro trabajo/{nombre}.csv. Corré: python3 caminos.py preparar", f"I can't find trabajo/{nombre}.csv. Run: python3 caminos.py preparar en"))
    try:
        texto = archivo.read_text(encoding="utf-8-sig")
    except UnicodeDecodeError:
        raise Aviso(t(f"{nombre}.csv: guardalo con codificación UTF-8.", f"{nombre}.csv: save it with UTF-8 encoding."))
    es, en = TABLAS[nombre][0]
    primera = texto.split("\n", 1)[0]
    filas = [f for f in csv.reader(io.StringIO(texto), delimiter=";" if primera.count(";") > primera.count(",") else ",") if any(c.strip() for c in f)]
    if not filas or tuple(simple(c) for c in filas[0]) not in (es, en):
        raise Aviso(t(f"El primer renglón de {nombre}.csv tiene que ser: {','.join(es)}", f"The first line of {nombre}.csv has to be: {','.join(en)}"))
    for n, fila in enumerate(filas[1:], 2):
        if len(fila) > len(es) and any(c.strip() for c in fila[len(es):]):
            raise Aviso(t(f"{nombre}.csv, renglón {n}: hay columnas de más. Si un texto lleva comas, va entre comillas dobles.", f"{nombre}.csv, line {n}: there are too many columns. If a text has commas, put it in double quotes."))
    return [dict(zip(es, [c.strip() for c in fila] + [""] * len(es))) for fila in filas[1:]]


def nombradas(texto, nube):
    """Las identidades que nombra un texto, en orden. Vale user/teo, el arn entero o teo solo."""
    cortos = {i.split("/")[1]: i for i in identidades(nube)}
    formas = "|".join(re.escape(c) for c in sorted(cortos, key=len, reverse=True))
    halladas = []
    for m in re.finditer(rf"(?<![\w-])({formas})(?![\w-])|\b({TODO})\b", simple(texto)):
        cual = cortos[m.group(1)] if m.group(1) else CUALQUIERA
        if not halladas or halladas[-1] != cual:
            halladas.append(cual)
    return halladas


def referencia():
    return cargar(AQUI / "solucion" / "recorrido.py")


def llegan(nube, modulo=None):
    """Para cada punto de partida, los pasos hasta los datos."""
    modulo, datos = modulo or referencia(), nube["datos"]
    return {i: llamar(modulo.camino_a, nube, i, datos["Action"], datos["Resource"]) for i in puntos_de_partida(nube)}


def camino_vale(nube, ref, inicio, camino):
    """¿Ese camino, escrito como lista de identidades, se puede hacer y termina en los datos?"""
    if not camino:
        return False
    if camino[0] != inicio:
        camino = [inicio] + camino
    termina = camino[-1] == CUALQUIERA
    camino = camino[:-1] if termina else camino
    if CUALQUIERA in camino or len(camino) + termina < 2:
        return False
    for desde, hacia in zip(camino, camino[1:]):
        if hacia not in [h for _, h in llamar(ref.pasos_desde, nube, desde)]:
            return False
    escribe = any(puede_escribir(nube, a, b) for a in camino for b in camino)
    return escribe if termina else escribe or permitido(nube, camino[-1], nube["datos"]["Action"], nube["datos"]["Resource"])


def dibujo():
    print(t("El dibujo", "The drawing"))
    antes, nube, vistas = problemas, leer_nube("red"), set()
    for n, fila in enumerate(leer_tabla("dibujo"), 1):
        desde, hacia = nombradas(fila["desde"], nube), nombradas(fila["hacia"], nube)
        paso = next((p for p, forma in PASOS.items() if re.search(rf"\b({forma})\b", simple(fila["paso"]))), None)
        if len(desde) != 1 or len(hacia) != 1 or not paso or CUALQUIERA in desde:
            falla(t(f"fila {n}: van una identidad, un paso (tomar, abrir, clave, maquina o escribir) y a quién llega", f"row {n}: it takes one identity, one step (take, open, key, machine or write) and who it reaches"))
            continue
        desde, hacia = desde[0], hacia[0]
        if desde == "user/nahuel":
            continue
        if paso == "escribir" and hacia == desde:
            hacia = CUALQUIERA
        flecha = (desde, paso, hacia)
        if flecha not in FLECHAS:
            otra = next((f for f in FLECHAS if (f[0], f[2]) == (desde, hacia)), None)
            falla(t(f"fila {n}: {desde} llega a {hacia}, pero con otro paso", f"row {n}: {desde} reaches {hacia}, but with another step") if otra else
                  t(f"fila {n}: esa flecha no está. ¿Qué pide ese paso en la tabla de la lectura 1? ¿Se cumple todo?", f"row {n}: that arrow isn't there. What does that step ask for in the table of reading 1? Is all of it met?"))
            continue
        if not FLECHAS[flecha] <= set(re.findall(r"\w+", fila["lineas"])):
            falla(t(f"fila {n}: la flecha está bien; en «lineas» falta el Sid que la permite. En maquina son dos, del que crea", f"row {n}: the arrow is right; “lines” is missing the Sid that allows it. In machine there are two, from whoever creates it"))
        vistas.add(flecha)
    faltan = [f for f in FLECHAS if f not in vistas]
    if faltan:
        pasos = ", ".join(sorted({t(p, INGLES[p]) for _, p, _ in faltan}))
        falla(t(f"flechas que faltan: {len(faltan)}. Son del paso: {pasos}", f"missing arrows: {len(faltan)}. They are of the step: {pasos}"))
    if problemas == antes:
        bien(t(f"las {len(FLECHAS)} flechas, con su línea", f"the {len(FLECHAS)} arrows, with their line"))


def chica(**partes):
    """Una nube de prueba: nombre=(confianza, permisos), con permisos como (acción, recurso[, condición[, efecto]])."""
    nube = {"datos": {}, "identidades": {}}
    for nombre, (confianza, permisos) in partes.items():
        quien = nombre.replace("_", "/", 1)
        nube["identidades"][quien] = {"permisos": [{"Sid": f"L{n}", "Effect": p[3] if len(p) > 3 else "Allow", "Action": p[0], "Resource": p[1], **({"Condition": {"StringEquals": p[2]}} if len(p) > 2 and p[2] else {})} for n, p in enumerate(permisos)]}
        if confianza:
            nube["identidades"][quien]["confianza"] = [{"Sid": "C", "Effect": "Allow", "Principal": {"Service": c} if c.endswith(".com") else {"AWS": CUENTA + c}, "Action": "sts:AssumeRole"} for c in confianza]
    return nube


def pasos_validos(ref, nube, inicio, hacia, pasos):
    """¿Es una lista de pasos encadenados, cada uno posible, de inicio a hacia?"""
    if not isinstance(pasos, (list, tuple)) or not all(isinstance(p, (list, tuple)) and len(p) == 3 for p in pasos):
        return False
    en = inicio
    for desde, paso, sigue in pasos:
        if desde != en or (paso, sigue) not in ref.pasos_desde(nube, desde):
            return False
        en = sigue
    return en == hacia


def programa():
    print(t("Tu programa (huecos 1 a 3)", "Your program (gaps 1 to 3)"))
    antes, modulo, ref = problemas, cargar(), referencia()
    CREA, r = ("ec2:RunInstances", "*"), arn("role/r")
    A_EC2, A_OTRO = {"iam:PassedToService": EC2}, {"iam:PassedToService": "lambda.amazonaws.com"}
    casos = [
        (t("las tres cosas", "all three things"), [EC2], [CREA, ("iam:PassRole", "*")], True),
        (t("el rol con nombre y el servicio justo", "the role by name and the right service"), [EC2], [CREA, ("iam:PassRole", r, A_EC2)], True),
        (t("no puede crear máquinas", "it can't create machines"), [EC2], [("iam:PassRole", "*")], False),
        (t("no puede poner roles", "it can't pass roles"), [EC2], [CREA], False),
        (t("puede poner otro rol", "it can pass another role"), [EC2], [CREA, ("iam:PassRole", arn("role/otro"))], False),
        (t("puede ponerlo solo a otro servicio", "it can pass it only to another service"), [EC2], [CREA, ("iam:PassRole", "*", A_OTRO)], False),
        (t("el rol confía en otro servicio", "the role trusts another service"), ["lambda.amazonaws.com"], [CREA, ("iam:PassRole", "*")], False),
        (t("una línea lo prohíbe", "a line forbids it"), [EC2], [CREA, ("iam:PassRole", "*"), ("iam:PassRole", r, None, "Deny")], False),
    ]
    for que, confianza, permisos, esperado in casos:
        dio = llamar(modulo.puede_maquina, chica(user_a=([], permisos), role_r=(confianza, [])), "user/a", "role/r")
        if dio is not esperado:
            falla(t(f"hueco 1: {que}: se esperaba {esperado} y dio {dio!r}", f"gap 1: {que}: expected {esperado} and got {dio!r}"))
    if problemas > antes:
        return  # los otros dos huecos usan el primero
    CLAVE = "iam:CreateAccessKey"
    nubes = [
        (t("nadie a quien ir", "nobody to go to"), chica(user_a=([], []), user_b=([], [])), {"user/a"}),
        (t("una cadena de tres", "a chain of three"), chica(user_a=([], []), role_b=(["user/a"], []), role_c=(["role/b"], []), user_d=([], [])), {"user/a", "role/b", "role/c"}),
        (t("dos que se dan claves entre sí", "two that give each other keys"), chica(user_a=([], [(CLAVE, arn("user/b"))]), user_b=([], [(CLAVE, arn("user/a"))])), {"user/a", "user/b"}),
        (t("dos maneras de llegar al mismo", "two ways to reach the same one"), chica(user_a=([], [(CLAVE, "*")]), user_b=([], [(CLAVE, "*")]), role_c=(["user/a", "user/b"], [])), {"user/a", "user/b", "role/c"}),
        (t("una máquina y después un rol", "a machine and then a role"), chica(user_a=([], [CREA, ("iam:PassRole", arn("role/b"))]), role_b=([EC2], []), role_c=(["role/b"], []), role_d=([EC2], [])), {"user/a", "role/b", "role/c"}),
    ]
    for que, nube, esperadas in nubes:
        dio = llamar(modulo.recorrer, nube, "user/a")
        if not isinstance(dio, dict) or set(dio) != esperadas:
            falla(t(f"hueco 2: {que}: tenía que llegar a {', '.join(sorted(esperadas))} y dio {', '.join(sorted(map(str, dio))) if isinstance(dio, dict) else repr(dio)}",
                    f"gap 2: {que}: it had to reach {', '.join(sorted(esperadas))} and gave {', '.join(sorted(map(str, dio))) if isinstance(dio, dict) else repr(dio)}"))
        else:
            for hacia, pasos in dio.items():
                if not pasos_validos(ref, nube, "user/a", hacia, pasos):
                    falla(t(f"hueco 2: {que}: los pasos hasta {hacia} no se encadenan desde user/a: {pasos!r}", f"gap 2: {que}: the steps to {hacia} don't link up from user/a: {pasos!r}"))
                    break
    if problemas > antes:
        return
    LEER, X = "s3:GetObject", "arn:aws:s3:::x/1"
    finales = [
        (t("lo puede quien empieza", "the one that starts can"), chica(user_a=([], [(LEER, "*")])), "directo"),
        (t("lo puede quien está a dos pasos", "someone two steps away can"), chica(user_a=([], []), role_b=(["user/a"], []), role_c=(["role/b"], [(LEER, "*")])), "pasos"),
        (t("lo puede alguien a quien no se llega", "someone who isn't reached can"), chica(user_a=([], []), role_b=(["user/a"], []), user_c=([], [(LEER, "*")])), None),
        (t("alguien del camino lo tiene prohibido", "someone on the path is forbidden to"), chica(user_a=([], []), role_b=(["user/a"], [(LEER, "*"), (LEER, X, None, "Deny")])), None),
        (t("alguien del camino escribe sus propios permisos", "someone on the path writes its own permissions"), chica(user_a=([], []), role_b=(["user/a"], [("iam:PutRolePolicy", "*")])), "escribir"),
        (t("escribe los permisos de alguien a quien no llega", "it writes the permissions of someone it doesn't reach"), chica(user_a=([], [("iam:PutRolePolicy", "*")]), role_b=([EC2], [])), None),
    ]
    for que, nube, esperado in finales:
        dio = llamar(modulo.camino_a, nube, "user/a", LEER, X)
        ultimo = dio[-1] if isinstance(dio, (list, tuple)) and dio else None
        if esperado is None:
            anda = dio is None
        elif esperado == "directo":
            anda = isinstance(dio, (list, tuple)) and not dio
        elif esperado == "escribir":
            anda = bool(ultimo) and tuple(ultimo)[1:] == ("escribir", CUALQUIERA)
        else:
            anda = bool(dio) and pasos_validos(ref, nube, "user/a", "role/c", dio)
        if not anda:
            decia = {None: "None", "directo": "[]", "escribir": t("un camino que termina en «escribir»", "a path that ends in “escribir”"), "pasos": t("los pasos hasta role/c", "the steps to role/c")}[esperado]
            falla(t(f"hueco 3: {que}: se esperaba {decia} y dio {dio!r}", f"gap 3: {que}: expected {decia} and got {dio!r}"))
    if problemas == antes:
        bien(t(f"los {len(casos) + len(nubes) + len(finales)} casos dan lo que tienen que dar", f"the {len(casos) + len(nubes) + len(finales)} cases give what they have to give"))


def predicciones(nombre, nube):
    """Compara llega.csv o parque.csv con el recorrido de la solución. Lo mal previsto vale si está explicado."""
    antes, ref = problemas, referencia()
    reales, esperadas, vistas, difieren = llegan(nube, ref), TABLAS[nombre][1], set(), []
    filas = leer_tabla(nombre)
    vacias = [f["identidad"] for f in filas if simple(f["llega"]) in VACIOS]
    if vacias:
        falla(t(f"falta prever: {', '.join(vacias)}. Primero todas, después la revisión", f"still to predict: {', '.join(vacias)}. First all of them, then the check"))
        return
    for n, fila in enumerate(filas, 1):
        quien = nombradas(fila["identidad"], nube)
        if len(quien) != 1 or quien[0] not in esperadas or quien[0] in vistas:
            falla(t(f"fila {n}: «{fila['identidad']}» no es una de las pedidas, o está repetida", f"row {n}: “{fila['identidad']}” isn't one of those asked for, or it is repeated"))
            continue
        quien = quien[0]
        vistas.add(quien)
        limpio = simple(fila["llega"]).strip(" .«»\"'“”")
        if re.fullmatch(r"(si,? )?(llega )?(directo|directa|directamente)|(yes,? )?(it reaches |reaches )?(it )?direct(ly)?", limpio):
            dicho = "directo"
        elif re.fullmatch(r"(si,? )?(llega )?(por|con|en) (\w+ )?pasos?|(yes,? )?(it reaches |reaches )?(it )?(by|through|in|with|via) (\w+ )?steps?|indirect(o|a|ly|amente)?", limpio):
            dicho = "pasos"
        elif re.fullmatch(r"no( llega)?|(it )?(doesn't|does not)( reach)?( it)?", limpio):
            dicho = "no"
        else:
            falla(t(f"{quien}: en «llega» va directo, por pasos o no", f"{quien}: “reaches” takes directly, by steps or no"))
            continue
        real = reales[quien]
        es = "no" if real is None else "pasos" if real else "directo"
        explicada = simple(fila["explicacion"]) not in VACIOS
        if dicho != es:
            difieren.append(quien)
            if not explicada:
                falla(t(f"{quien}: el recorrido da otra cosa. Corré caminos.py tabla y mirá por qué. Dejá lo previsto y escribí en «explicacion» qué no viste", f"{quien}: the walk gives something else. Run caminos.py tabla and see why. Keep the prediction and write in “explanation” what you missed"))
        elif es == "pasos" and not camino_vale(nube, ref, quien, nombradas(fila["camino"], nube)) and not explicada:
            falla(t(f"{quien}: llega, pero no por el camino que escribiste. Van las identidades en orden, como user/a > role/b", f"{quien}: it gets there, but not by the path you wrote. Write the identities in order, such as user/a > role/b"))
    faltan = [q for q in esperadas if q not in vistas]
    if faltan:
        falla(t(f"faltan filas: {', '.join(faltan)}", f"rows are missing: {', '.join(faltan)}"))
    if problemas == antes:
        bien(t(f"las {len(esperadas)} identidades" + (f". Previstas distinto y explicadas: {', '.join(difieren)}" if difieren else ", previstas como dan"),
               f"the {len(esperadas)} identities" + (f". Predicted differently and explained: {', '.join(difieren)}" if difieren else ", predicted as they come out")))


def llega():
    print(t("Quién llega a los préstamos", "Who reaches the loans"))
    predicciones("llega", leer_nube("red"))


def parque():
    print(t("El parque", "The park"))
    predicciones("parque", leer_nube("parque"))


def puede(nube, ref, quien, accion, recurso, datos=None):
    """¿Puede hacer ese pedido con sus permisos, o tomando un rol que confía en esa identidad?"""
    alcanzados = [quien]
    for actual in alcanzados:
        alcanzados += [h for p, h in llamar(ref.pasos_desde, nube, actual) if p == "tomar" and h not in alcanzados]
    return any(permitido(nube, i, accion, recurso, datos) for i in alcanzados)


def corte():
    print(t("La nube corregida", "The corrected cloud"))
    antes, nube, ref = problemas, leer_nube("trabajo"), referencia()
    faltan = [i for i in identidades(leer_nube("red")) if i not in nube["identidades"] and i != "role/mantenimiento"]
    if faltan:
        falla(t(f"faltan identidades: {', '.join(faltan)}. Sacarlas corta el trabajo", f"identities are missing: {', '.join(faltan)}. Removing them stops the work"))
        return
    prestamos, publicado = S3 + "planillas/prestamos/2027-04.csv", {"s3:ExistingObjectTag/estado": "publicado"}
    tareas = [
        (t("publicar-sitio guarda el sitio", "publicar-sitio saves the site"), puede(nube, ref, "role/publicar-sitio", "s3:PutObject", S3 + "sitio/index.html")),
        (t("publicar-sitio crea una máquina con el rol catalogo-web", "publicar-sitio creates a machine with the role catalogo-web"), llamar(ref.puede_maquina, nube, "role/publicar-sitio", "role/catalogo-web")),
        (t("marga crea la clave nueva de carteleria", "marga creates carteleria's new key"), puede(nube, ref, "user/marga", "iam:CreateAccessKey", arn("user/carteleria"))),
        (t("marga borra la clave vieja de carteleria", "marga deletes carteleria's old key"), puede(nube, ref, "user/marga", "iam:DeleteAccessKey", arn("user/carteleria"))),
        (t("teo mira qué máquinas hay", "teo looks at which machines there are"), puede(nube, ref, "user/teo", "ec2:DescribeInstances", "*")),
        (t("teo lee los permisos de catalogo-web", "teo reads the permissions of catalogo-web"), puede(nube, ref, "user/teo", "iam:GetRolePolicy", arn("role/catalogo-web"))),
        (t("teo cambia los permisos de catalogo-web", "teo changes the permissions of catalogo-web"), puede(nube, ref, "user/teo", "iam:PutRolePolicy", arn("role/catalogo-web"))),
        (t("celia lee y guarda los préstamos", "celia reads and saves the loans"), permitido(nube, "user/celia", "s3:GetObject", prestamos) and permitido(nube, "user/celia", "s3:PutObject", prestamos)),
        (t("copias lee los préstamos y guarda la copia", "copias reads the loans and saves the backup"), permitido(nube, "role/copias", "s3:GetObject", prestamos) and permitido(nube, "role/copias", "s3:PutObject", S3 + "copias/2027-04-12.zip")),
        (t("catalogo-web lee el catálogo", "catalogo-web reads the catalogue"), permitido(nube, "role/catalogo-web", "s3:GetObject", S3 + "catalogo/fichas/0457.json")),
        (t("asistente-consultas lee una ficha publicada", "asistente-consultas reads a published card"), permitido(nube, "role/asistente-consultas", "s3:GetObject", S3 + "catalogo/fichas/0457.json", publicado)),
        (t("carteleria lee la cartelera", "carteleria reads the noticeboard"), permitido(nube, "user/carteleria", "s3:GetObject", S3 + "catalogo/cartelera/abril.json")),
        (t("nahuel administra", "nahuel administers"), permitido(nube, "user/nahuel", "iam:CreateRole", arn("role/nuevo")) and permitido(nube, "user/nahuel", "iam:PutRolePolicy", arn("role/copias"))),
    ]
    rotas = [que for que, anda in tareas if not anda]
    for que in rotas:
        falla(t(f"tarea que dejó de andar: {que}", f"task that stopped working: {que}"))
    if not rotas:
        bien(t(f"las {len(tareas)} tareas siguen andando", f"the {len(tareas)} tasks still work"))
    datos = {**nube, "datos": {"Action": "s3:GetObject", "Resource": prestamos}}
    abiertos = {q: p for q, p in llegan(datos, ref).items() if q not in PUEDEN and p is not None}
    for quien, pasos in abiertos.items():
        falla(t(f"{quien} todavía llega a los préstamos: ", f"{quien} still reaches the loans: ") + (en_texto(pasos) or t("directo", "directly")))
    # Mañana: una identidad de cada clase que lee los préstamos y que hoy no existe.
    nueva = {"permisos": [{"Sid": "Nueva", "Effect": "Allow", "Action": "s3:GetObject", "Resource": S3 + "planillas/*"}]}
    confia = [{"Sid": "CorreEnMaquina", "Effect": "Allow", "Principal": {"Service": EC2}, "Action": "sts:AssumeRole"}]
    manana = {**datos, "identidades": {**nube["identidades"], "user/reemplazo": nueva, "role/informes": {**nueva, "confianza": confia}}}
    vuelven = {q: p for q, p in llegan(manana, ref).items() if q not in PUEDEN + ("user/reemplazo", "role/informes") and p is not None and q not in abiertos}
    for quien, pasos in vuelven.items():
        falla(t(f"{quien}: hoy está cortado, y vuelve a llegar apenas se suma otra identidad que lee los préstamos: {en_texto(pasos)}. Nombrá lo que puede, en vez de prohibir lo que no",
                f"{quien}: it is cut today, and it gets there again as soon as another identity that reads the loans is added: {en_texto(pasos)}. Name what it can do, instead of forbidding what it can't"))
    if not abiertos and not vuelven:
        bien(t("nadie más llega a los préstamos con los cinco pasos, tampoco si mañana se suma otra identidad que los lee", "nobody else reaches the loans with the five steps, not even if another identity that reads them is added tomorrow"))
    if problemas == antes:
        if permitido(nube, "role/publicar-sitio", "iam:PassRole", arn("role/catalogo-web"), {"iam:PassedToService": "lambda.amazonaws.com"}):
            nota(t("publicar-sitio puede ponerle ese rol a cualquier servicio. Vale; también podés decir a cuál, con iam:PassedToService", "publicar-sitio can pass that role to any service. That's valid; you can also say which one, with iam:PassedToService"))
        original = leer_nube("red")["identidades"]
        cambiadas = [i for i in identidades(nube) if json.dumps(nube["identidades"][i], sort_keys=True) != json.dumps(original.get(i), sort_keys=True)]
        print("       " + t(f"Cambiaste: {', '.join(cambiadas)}", f"You changed: {', '.join(cambiadas)}"))


if __name__ == "__main__":
    for salida in (sys.stdout, sys.stderr):
        salida.reconfigure(encoding="utf-8")
    partes = {"dibujo": dibujo, "programa": programa, "llega": llega, "corte": corte, "parque": parque}
    if len(sys.argv) > 2 or (len(sys.argv) == 2 and sys.argv[1] not in partes):
        sys.exit(__doc__.strip())
    try:
        for nombre, parte in partes.items():
            if len(sys.argv) == 1 or nombre == sys.argv[1]:
                parte()
    except Aviso as aviso:
        sys.exit(str(aviso))
    if problemas:
        sys.exit(t(f"Quedan {problemas} por arreglar.", f"{problemas} left to fix."))
    print(t("Listo: no falta nada.", "Done: nothing is missing.") if len(sys.argv) == 1 else t("Bien esta parte.", "This part is fine."))
