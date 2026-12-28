#!/usr/bin/env python3
"""Revisa lo que hay en trabajo/.

    python3 revisar.py tiempos        los cinco momentos y las cuatro esperas, en informe.txt
    python3 revisar.py momentos       que lo que citás para cada decisión ya se supiera a esa hora
    python3 revisar.py fallas         fallas.csv y dias_sin_registro
    python3 revisar.py propuestas     pasadas.csv: qué renglón cambia cada propuesta
    python3 revisar.py cambios        cambios.csv, y corre cada prueba sobre la carpeta de antes: tiene que fallar
    python3 revisar.py carpeta        corre las mismas pruebas sobre tu carpeta: tienen que pasar. Y busca las cuatro fallas
    python3 revisar.py situaciones    las dos situaciones, contra tu carpeta
    python3 revisar.py cierre         no_se_sabe y bitacora.csv

Sin nada más, revisa todo.
"""
import re
import sys
from datetime import date

from comun import (BITACORA, CAMBIOS, CARPETA, ESPERAS, FALLAS, MOMENTOS, PASADAS, TRABAJO, Aviso, corregida, correr_prueba, filas_csv, hora, leer_informe, leer_prueba, linea,
                   original, personas, publicado, simple, t, telefonos)

TIPOS = {"hecho": "hecho", "fact": "hecho", "decision": "decision", "accion": "accion", "action": "accion", "pregunta": "pregunta", "question": "pregunta"}
MOMENTO = {"comienzo": {5, 4}, "deteccion": {10}, "declaracion": {13}, "freno": {18}, "vuelta": {19}}  # 4 y 5 tienen la misma hora.
EN = {"comienzo": "start", "deteccion": "detection", "declaracion": "declaration", "freno": "containment", "vuelta": "return"}
PISTAS = {"comienzo": ("la primera hora en que la aplicación pudo leer o cambiar los pedidos", "the first time the app could read or change orders"),
          "deteccion": ("la primera hora en que alguien de la radio supo que algo andaba mal", "the first time someone at the radio knew something was wrong"),
          "declaracion": ("cuando alguien dijo que era un incidente y lo dirigió", "when someone said it was an incident and led it"),
          "freno": ("cuando las direcciones dejaron de cambiar", "when the addresses stopped changing"), "vuelta": ("cuando la tienda volvió a vender", "when the shop was selling again")}
# Por propuesta: los renglones donde se ve primero, y los de más adelante, que también cambian. Vacío: no cambia ninguno.
CAMBIAN = {"P1": ((), ()), "P2": ((2, 3, 4), tuple(range(5, 20))), "P3": ((11,), tuple(range(12, 20))), "P4": ((14,), (15, 17, 18, 19)), "P5": ((6, 16), ()), "P6": ((14,), (15, 17, 18, 19)), "P7": ((), ()), "P8": ((5,), tuple(range(6, 20)))}
PISTA_P = {"P1": ("¿qué se ve distinto en ese renglón, si la pantalla muestra lo mismo?", "what looks different in that row, if the screen shows the same thing?"),
           "P2": ("buscá dónde se usó esa pantalla con el pedido de la aplicación", "look for where that screen was used with the app's request"),
           "P3": ("buscá dónde hizo falta un teléfono", "look for where a phone number was needed"),
           "P4": ("buscá dónde se esperó a Marta", "look for where they waited for Marta"),
           "P5": ("buscá dónde se ve hasta qué día llega ese registro", "look for where you can see how far back that log goes"),
           "P6": ("buscá dónde se leyó la carpeta para saber quién podía pausarlo", "look for where the folder was read to find out who could pause it"),
           "P7": ("¿en qué renglón alguien usó esa contraseña?", "in which row did someone use that password?"),
           "P8": ("el mensaje sale cuando la aplicación queda conectada, y no antes", "the message goes out when the app is connected, and not before")}
JUICIO = r"\b(tendria|tenia) que\b|\b(deberia|debio|debia)\b|\bdescuid|\bdistra|\bimprudent|\bshould\b|\bought to\b|\bcareless|\bnegligen"
problemas = 0


def bien(texto):
    print(f"{t('bien', 'fine')}   {texto}")


def falla(texto):
    global problemas
    problemas += 1
    print(f"{t('FALLA', 'FAIL')}  {texto}")


def mira(texto):
    print(f"{t('mirá', 'look')}   {texto}")


def numeros(valor):
    return [int(n) for n in re.findall(r"\d+", valor)]


def frase(campo, valor, palabras=3):
    if len(valor.split()) < palabras:
        falla(t(f"{campo}: va una frase", f"{campo}: it takes a sentence"))
        return False
    return True


def minutos(valor):
    """«20 d 9 h 6 min», «20 días, 9 horas y 6 minutos», «1 h 45», «1:45», «105 min». Si no se entiende, None."""
    texto = re.sub(r"(?<=\d)[.,](?=\d{3}\b)", "", simple(valor))
    reloj = re.fullmatch(r"(?:(\d+) ?(?:d|dias?|days?)[ ,y+and]*)?(\d+):(\d\d)(?::00)?(?: ?(?:h|hs|horas|hours))?", texto)
    if reloj:
        return int(reloj[1] or 0) * 1440 + int(reloj[2]) * 60 + int(reloj[3])
    partes = re.fullmatch(r"(?:(\d+) ?(?:d|dias?|days?))?[ ,]*(?:(?:y|and) )?(?:(\d+) ?(?:h|hs|hrs?|horas?|hours?)\.?)?[ ,]*(?:(?:y|and) )?(?:(\d+) ?(?:min|mins|m|minutos?|minutes?)?\.?)?", texto)
    if not partes or not any(partes.groups()) or (partes[3] and not partes[1] and not partes[2] and not re.search(r"m", texto)):
        return None
    return int(partes[1] or 0) * 1440 + int(partes[2] or 0) * 60 + int(partes[3] or 0)


def que_espera(valor):
    """Cuál de las cuatro esperas nombra un texto."""
    texto = simple(valor).replace("_", " ")
    halladas = [e for e in ESPERAS if all(re.search(rf"\b({parte}|{EN[parte]})\b", texto) for parte in e.split("_a_"))]
    return halladas[0] if len(halladas) == 1 else None


def tiempos():
    informe, renglones, antes = leer_informe(), linea(), problemas
    for m in MOMENTOS:
        dicho = numeros(informe[m])
        if not dicho or len(dicho) > 2 or not set(dicho) <= MOMENTO[m]:
            falla(t(f"{m}: va el número del renglón. Es {PISTAS[m][0]}", f"{m} ({EN[m]}): it takes the row number. It is {PISTAS[m][1]}"))
    if problemas > antes:
        return
    bien(t("los cinco momentos", "the five moments"))
    horas = [renglones[min(MOMENTO[m])]["hecho"] for m in MOMENTOS]
    reales = {e: int((b - a).total_seconds()) // 60 for e, a, b in zip(ESPERAS, horas, horas[1:])}
    for e, real in reales.items():
        dicho = minutos(informe[e])
        if dicho is None:
            falla(t(f"{e}: va un tiempo, como 2 d 3 h 15 min", f"{e}: it takes a length of time, like 2 d 3 h 15 min"))
        elif dicho != real:
            falla(t(f"{e}: no da {informe[e]}. Restá la hora de un renglón a la del otro", f"{e}: it isn't {informe[e]}. Subtract the time of one row from the other's"))
        else:
            bien(f"{e}: {informe[e]}")
    if que_espera(informe["mas_larga"]) != max(reales, key=reales.get):
        falla(t("mas_larga: va el nombre de una de las cuatro esperas, la que más duró", "mas_larga (longest): it takes the name of one of the four waits, the one that lasted longest"))


def momentos():
    informe, renglones = leer_informe(), linea()
    for cual, numero in (("aprobacion", 4), ("espera", 14)):
        antes, limite = problemas, renglones[numero]["hecho"]
        citados = numeros(informe[f"{cual}_renglones"])
        if not citados:
            falla(t(f"{cual}_renglones: van los números de los renglones en los que te apoyás", f"{cual}_renglones: it takes the numbers of the rows you rely on"))
        for n in citados:
            if n not in renglones:
                falla(t(f"{cual}: no hay un renglón {n}", f"{cual}: there is no row {n}"))
            elif renglones[n]["supo"] > limite:
                supo = renglones[n]["hora_se_supo"]
                falla(t(f"{cual}: el renglón {n} se supo recién el {supo}, y la decisión es de {renglones[numero]['hora_hecho']}", f"{cual}: row {n} was only known at {supo}, and the decision is from {renglones[numero]['hora_hecho']}"))
        for parte in ("se_sabia", "no_se_sabia") + (("pantalla",) if cual == "aprobacion" else ()):
            campo = f"{cual}_{parte}"
            if frase(campo, informe[campo], 4) and re.search(JUICIO, simple(informe[campo])):
                mira(t(f"{campo}: ¿describe lo que había a esa hora, o dice lo que tendría que haber hecho?", f"{campo}: does it describe what was there at that time, or say what the person should have done?"))
        if problemas == antes:
            bien(t(f"{cual}: todo lo que citás se sabía a esa hora. Tus frases las comparás vos", f"{cual}: everything you cite was known by then. You compare your sentences yourself"))


def que_falla(fila):
    """De cuál de las cuatro habla una fila de fallas.csv."""
    archivo, donde, falta = simple(fila["archivo"]), simple(fila["fila"]), simple(fila["que_falta"])
    todo = f"{donde} {falta}"
    if "contactos" in archivo:
        return "telefonos"
    if "registros" in archivo:
        return "registro" if re.search(r"\b(tienda|shop)\b", todo) else None
    if "decisiones" in archivo:
        if re.search(r"apagar|shut", donde):
            return "apagar"
        if re.search(r"asistente.tienda", todo):
            return "pausar"
        if "programacion" not in donde and re.search(r"paus|\bagente?\b", todo):
            return "pausar"
        if re.search(r"apagar|shut", falta):
            return "apagar"
    return None


def fallas():
    vale = {"telefonos": ({11}, {9, 12, 13}), "apagar": ({14}, {17, 18}), "registro": ({6, 16}, set()), "pausar": ({14}, {17, 18})}
    nombres = {"telefonos": ("contactos.csv: buscá qué hizo falta y no estaba en el papel", "contactos.csv: look for what was needed and wasn't on paper"),
               "apagar": ("decisiones.csv: buscá una decisión con un solo nombre", "decisiones.csv: look for a decision with a single name"),
               "registro": ("registros.csv: compará los días que se guardan con lo que tardó el aviso", "registros.csv: compare the days kept with how long the report took"),
               "pausar": ("decisiones.csv: buscá una decisión que hizo falta y no figura", "decisiones.csv: look for a decision that was needed and isn't listed")}
    halladas = set()
    for i, fila in enumerate(filas_csv(TRABAJO / "fallas.csv", FALLAS), 1):
        cual = que_falla(fila)
        if not cual:
            mira(t(f"fila {i}: puede ser una mejora, y no es una de las cuatro. ¿En qué renglón hizo falta?", f"row {i}: it may be an improvement, and it isn't one of the four. In which row was it needed?"))
            continue
        frase(t(f"fila {i}, que_falta", f"row {i}, que_falta"), fila["que_falta"])
        dicho, (primero, despues) = set(numeros(fila["renglon"])), vale[cual]
        if not dicho or not dicho <= primero | despues:
            falla(t(f"fila {i}: en renglon va dónde se notó esa falla. Con «{fila['renglon']}» no se ve", f"row {i}: renglon takes where that fault showed. It doesn't show with “{fila['renglon']}”"))
        elif not dicho & primero:
            mira(t(f"fila {i}: ¿no se nota ya en otro renglón, cuando alguien abrió la carpeta?", f"row {i}: doesn't it already show in another row, when someone opened the folder?"))
        halladas.add(cual)
    for cual, pista in nombres.items():
        if cual not in halladas:
            falla(t(f"falta una falla. {pista[0]}", f"a fault is missing. {pista[1]}"))
    if len(halladas) == 4:
        bien(t("las cuatro fallas de la carpeta", "the four faults in the folder"))
    if numeros(leer_informe()["dias_sin_registro"])[:1] != [13]:
        falla(t("dias_sin_registro: contá los archivos que faltan desde el día del comienzo hasta el primero que hay", "dias_sin_registro (days without a log): count the files missing from the day of the start to the first one there is"))


def ninguno(valor):
    return bool(re.fullmatch(r"(en )?(ningun[oa]?|ningun renglon|none|no row|no|0|-)\.?", simple(valor)))


def pasar(propuesta, renglon, donde):
    """Compara el renglón de una propuesta de la lista. Devuelve si cambia alguno."""
    primero, despues = CAMBIAN[propuesta]
    dicho, pista = set(numeros(renglon)), t(*PISTA_P[propuesta])
    if ninguno(renglon):
        if primero:
            falla(f"{donde}: {pista}")
        return False
    if not dicho:
        falla(t(f"{donde}: va el número de un renglón, o «ninguno»", f"{donde}: it takes a row number, or “none”"))
    elif not primero or not dicho <= set(primero + despues):
        falla(f"{donde}: {pista}")
    elif not dicho & set(primero):
        mira(t(f"{donde}: sí, y ¿no cambia ya un renglón de más arriba?", f"{donde}: yes, and doesn't a row further up change already?"))
    return True


def propuestas():
    vistas, antes = set(), problemas
    for fila in filas_csv(TRABAJO / "pasadas.csv", PASADAS):
        p = fila["propuesta"].upper().strip()
        if p not in CAMBIAN or p in vistas:
            falla(t(f"pasadas.csv: va una fila por propuesta, de P1 a P8. Esta dice «{fila['propuesta']}»", f"pasadas.csv: there is one row per proposal, P1 to P8. This one says “{fila['propuesta']}”"))
            continue
        vistas.add(p)
        pasar(p, fila["renglon"], p)
        frase(f"{p}, que_cambia", fila["que_cambia"])
    for p in CAMBIAN.keys() - vistas:
        falla(t(f"pasadas.csv: falta {p}", f"pasadas.csv: {p} is missing"))
    if problemas == antes:
        bien(t("las ocho propuestas", "the eight proposals"))


def elegidos():
    """Los tres cambios, con su prueba leída. Lo que no se entiende es un Aviso."""
    filas = filas_csv(TRABAJO / "cambios.csv", CAMBIOS)
    if len(filas) != 3:
        raise Aviso(t(f"cambios.csv: van tres cambios, y hay {len(filas)}", f"cambios.csv: it takes three changes, and there are {len(filas)}"))
    salida = []
    for i, fila in enumerate(filas, 1):
        nombre = fila["propuesta"].upper() or str(i)
        try:
            salida.append((nombre, fila, leer_prueba(fila["prueba"])))
        except Aviso as aviso:
            raise Aviso(f"{nombre}: {aviso}")
    if len({n for n, _, _ in salida}) < 3:
        raise Aviso(t("cambios.csv: hay una propuesta repetida. Las tuyas van como N1, N2…", "cambios.csv: a proposal is repeated. Yours go as N1, N2…"))
    return salida


def cambios():
    contactos, ultimo = original("contactos.csv"), max(linea())
    for nombre, fila, prueba in elegidos():
        antes = problemas
        frase(f"{nombre}, cambio", fila["cambio"])
        if nombre in CAMBIAN:
            if not pasar(nombre, fila["renglon"], nombre) and problemas == antes:
                falla(t(f"{nombre}: no cambia ningún renglón. Elegí otra", f"{nombre}: it doesn't change any row. Choose another"))
        elif not numeros(fila["renglon"]) or not all(1 <= n <= ultimo for n in numeros(fila["renglon"])):
            falla(t(f"{nombre}: en renglon va cuál hubiera cambiado, de 1 a {ultimo}", f"{nombre}: renglon takes which one would have changed, from 1 to {ultimo}"))
        else:
            mira(t(f"{nombre} es tuya: ¿qué diría ese renglón con el cambio hecho?", f"{nombre} is yours: what would that row say with the change made?"))
        if len(personas(fila["responsable"], contactos)) != 1:
            falla(t(f"{nombre}: responsable es una sola persona de la radio", f"{nombre}: responsable (person responsible) is a single person from the radio"))
        try:
            pasado = date.fromisoformat(fila["fecha"]) < date(2027, 11, 22)
            if pasado:
                falla(t(f"{nombre}: la fecha es anterior a la revisión, que es del 2027-11-22", f"{nombre}: the date is before the review, which is on 2027-11-22"))
        except ValueError:
            falla(t(f"{nombre}: la fecha va así, 2027-12-10", f"{nombre}: the date goes like this, 2027-12-10"))
        frase(f"{nombre}, que_no_prueba", fila["que_no_prueba"])
        pasa, vio = correr_prueba(prueba, original)
        if pasa:
            falla(t(f"{nombre}: la prueba ya pasa con la carpeta de antes ({vio}). Así no muestra ningún cambio", f"{nombre}: the test already passes with the folder from before ({vio}). That way it doesn't show any change"))
        elif problemas == antes:
            bien(t(f"{nombre}: antes del cambio la prueba falla, porque {vio}. ¿Es por eso que querías que fallara?", f"{nombre}: before the change the test fails, because {vio}. Is that why you wanted it to fail?"))


def carpeta():
    for nombre, _, prueba in elegidos():
        pasa, vio = correr_prueba(prueba, corregida)
        if pasa:
            bien(t(f"{nombre}: después del cambio la prueba pasa: {vio}", f"{nombre}: after the change the test passes: {vio}"))
        else:
            falla(t(f"{nombre}: la prueba sigue fallando, porque {vio}", f"{nombre}: the test still fails, because {vio}"))
    for archivo in CARPETA:
        quedan = {simple(next(iter(f.values()))) for f in corregida(archivo)}
        for clave in (simple(next(iter(f.values()))) for f in original(archivo)):
            if clave not in quedan:
                falla(t(f"{archivo}: falta la fila «{clave}», que ya estaba", f"{archivo}: the row “{clave}”, which was already there, is missing"))
    antes, contactos = problemas, corregida("contactos.csv")
    reales = {personas(r.partition(":")[0], contactos)[0]: telefonos(r) for r in publicado("telefonos.txt").read_text(encoding="utf-8").splitlines() if ":" in r and personas(r.partition(":")[0], contactos)}
    for c in contactos:
        quien = (personas(c["quien"], contactos) or [""])[0]
        suyos = telefonos(c["telefono"] + " " + c["otro_medio"])
        if not suyos:
            falla(t(f"contactos.csv, {quien}: no hay un teléfono escrito en el papel", f"contactos.csv, {quien}: there is no phone number written on paper"))
        elif quien in reales and not suyos <= reales[quien]:
            falla(t(f"contactos.csv, {quien}: un número no es de los de telefonos.txt", f"contactos.csv, {quien}: a number isn't one of those in telefonos.txt"))
        elif len(suyos) < 2:
            mira(t(f"contactos.csv, {quien}: tiene un solo teléfono. ¿Y si no contesta?", f"contactos.csv, {quien}: there is only one phone number. What if nobody answers?"))
    decisiones = corregida("decisiones.csv")
    for d in decisiones:
        titular, otro = personas(d["autoriza"], contactos), personas(d["reemplazo"], contactos)
        if not titular or not set(otro) - set(titular):
            falla(t(f"decisiones.csv, {d['decision']}: van quien autoriza y otra persona de reemplazo, las dos de contactos.csv", f"decisiones.csv, {d['decision']}: it takes who authorises and another person as stand-in, both from contactos.csv"))
    if not pausa(decisiones):
        falla(t("decisiones.csv: falta quién puede pausar a asistente-tienda", "decisiones.csv: who can pause asistente-tienda is missing"))
    dias = dias_de_tienda()
    if dias < 20:
        falla(t(f"registros.csv, tienda: con {dias} días, el 20 de noviembre no hubiera estado el archivo del 31 de octubre", f"registros.csv, tienda: with {dias} days, on 20 November the file for 31 October wouldn't have been there"))
    elif dias < 90:
        mira(t(f"registros.csv, tienda: {dias} días alcanzan para este caso. El NCSC sugiere tres meses como mínimo: ¿por qué elegiste {dias}?", f"registros.csv, tienda: {dias} days are enough for this case. The NCSC suggests at least three months: why did you choose {dias}?"))
    if problemas == antes:
        bien(t("las cuatro fallas están corregidas en el papel", "the four faults are corrected on paper"))


def pausa(decisiones):
    return next((d for d in decisiones if "paus" in simple(d["decision"]) and "tienda" in simple(d["decision"])), None)


def dias_de_tienda():
    fila = next((f for f in corregida("registros.csv") if simple(f["registro"]) == "tienda"), {"dias": ""})
    dicho = numeros(fila["dias"])
    if len(dicho) != 1:
        raise Aviso(t("registros.csv, tienda: en dias va un número solo, sin meses ni años", "registros.csv, tienda: dias (days) takes a single number, not months or years"))
    return dicho[0]


def situaciones():
    informe, contactos, decisiones = leer_informe(), corregida("contactos.csv"), corregida("decisiones.csv")
    apagar = next((d for d in decisiones if simple(d["decision"]) == "apagar-tienda"), None)
    for s, fila, no_esta in (("s1", pausa(decisiones), "ivan"), ("s2", apagar, "marta")):
        pueden = set(personas(fila["autoriza"] + " " + fila["reemplazo"], contactos)) - {no_esta} if fila else set()
        if not pueden:
            falla(t(f"{s}: con tu carpeta, Omar no encuentra a nadie que pueda autorizarlo", f"{s}: with your folder, Omar finds nobody who can authorise it"))
            continue
        dicho = personas(informe[f"{s}_quien"], contactos)
        if len(dicho) != 1 or dicho[0] not in pueden:
            falla(t(f"{s}_quien: va una persona que tu carpeta autorice para eso y que esté disponible", f"{s}_quien (who): it takes one person your folder authorises for that and who is available"))
            continue
        suyos = next(telefonos(c["telefono"] + " " + c["otro_medio"]) for c in contactos if dicho[0] in personas(c["quien"], contactos))
        marcado = telefonos(informe[f"{s}_telefono"])
        if not marcado or not marcado <= suyos:
            falla(t(f"{s}_telefono: va el número de {dicho[0]} que figura en tu contactos.csv", f"{s}_telefono (phone): it takes {dicho[0]}'s number as it appears in your contactos.csv"))
        else:
            bien(t(f"{s}: Omar llama a {dicho[0]}", f"{s}: Omar calls {dicho[0]}"))
    # El 30 de diciembre están el archivo de ese día y los de los días anteriores que se guardan: el del 10 es el vigésimo.
    palabra = (re.findall(r"\w+", simple(informe["s2_archivo_del_10"])) or [""])[0]
    if palabra not in ("si", "yes", "no") or (palabra != "no") != (dias_de_tienda() >= 20):
        falla(t("s2_archivo_del_10: va si o no. Contá con los días de tu registros.csv", "s2_archivo_del_10 (file for the 10th): it takes yes or no. Count with the days in your registros.csv"))
    else:
        bien(t(f"s2: con {dias_de_tienda()} días, el archivo del 10 {'está' if palabra != 'no' else 'no está'}", f"s2: with {dias_de_tienda()} days, the file for the 10th {'is' if palabra != 'no' else 'is not'} there"))


def cierre():
    antes = problemas
    frase("no_se_sabe", leer_informe()["no_se_sabe"], 5)
    tipos, corregidas = {}, set()
    for i, fila in enumerate(filas_csv(TRABAJO / "bitacora.csv", BITACORA), 1):
        hecho, anotado, tipo = hora(fila["hora_hecho"]), hora(fila["hora_anotado"]), TIPOS.get(simple(fila["tipo"]))
        donde = t(f"bitácora, entrada {i}: ", f"log, entry {i}: ")
        if fila["numero"] != str(i):
            falla(donde + t(f"tiene el número «{fila['numero']}». Van 1, 2, 3…", f"it has the number “{fila['numero']}”. They go 1, 2, 3…"))
        if not hecho or not anotado:
            falla(donde + t("las horas van así, 2027-11-22T14:00:00Z", "times go like this, 2027-11-22T14:00:00Z"))
        elif anotado < hecho:
            falla(donde + t("se anotó antes de que pasara", "it was noted before it happened"))
        if not tipo:
            falla(donde + t("el tipo es hecho, decision, accion o pregunta", "the type is hecho (fact), decision, accion (action) or pregunta (question)"))
        if not fila["quien"] or not fila["que"]:
            falla(donde + t("falta quien o que", "quien (who) or que (what) is missing"))
        if tipo == "decision" and not fila["motivo"]:
            falla(donde + t("una decisión lleva su motivo", "a decision takes its reason"))
        if tipo in ("hecho", "accion") and not fila["evidencia"]:
            falla(donde + t("falta la evidencia: dónde se puede comprobar", "evidencia is missing: where it can be checked"))
        if fila["corrige"]:
            if fila["corrige"].isdigit() and 0 < int(fila["corrige"]) < i:
                corregidas.add(int(fila["corrige"]))
            else:
                falla(donde + t("en corrige va el número de una entrada anterior", "corrige (corrects) takes the number of an earlier entry"))
        tipos[i] = tipo
    for tipo, en in (("decision", "decision"), ("pregunta", "question")):
        if tipo not in [x for i, x in tipos.items() if i not in corregidas]:
            falla(t(f"bitácora: falta una entrada de tipo {tipo}", f"log: an entry of type {tipo} ({en}) is missing"))
    if problemas == antes:
        bien(t("la bitácora está completa. Si tus frases afirman de más, eso lo mirás vos con la solución", "the log is complete. Whether your sentences claim too much is for you to look at with the solution"))


PARTES = {"tiempos": tiempos, "momentos": momentos, "fallas": fallas, "propuestas": propuestas, "cambios": cambios, "carpeta": carpeta, "situaciones": situaciones, "cierre": cierre}

if __name__ == "__main__":
    pedidas = sys.argv[1:] or list(PARTES)
    if any(p not in PARTES for p in pedidas):
        sys.exit(__doc__)
    for parte in pedidas:
        try:
            PARTES[parte]()
        except Aviso as aviso:
            falla(str(aviso))
    if problemas:
        sys.exit(t(f"\nHay {problemas} para arreglar.", f"\nThere are {problemas} to fix."))
    print(t("\nNo falta nada.", "\nNothing is missing.") if len(pedidas) == len(PARTES) else t("\nEsta parte está.", "\nThis part is done."))
