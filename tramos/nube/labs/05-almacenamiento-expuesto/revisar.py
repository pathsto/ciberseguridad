#!/usr/bin/env python3
"""Revisa lo que hay en trabajo/. Tiene los casos con su respuesta: abrilo después de terminar.

    python3 revisar.py publico     los huecos 1 a 3, con casos chicos
    python3 revisar.py arreglo     los depósitos que corregiste en trabajo/depositos/
    python3 revisar.py enlaces     los huecos 4 y 5, con casos chicos
    python3 revisar.py tablas      tus tres tablas: que cada diferencia esté explicada
    python3 revisar.py             todo
"""
import hashlib
import hmac
import sys

from evaluar import TABLAS, VACIOS, Falta, a_quien, cargar_enlaces, cargar_publico, comparar, firma_de, que_pasa
from piezas import (BLOQUEO, CLAVE, CON_CUENTA, CUALQUIERA, ENTRA, ETIQUETA, FIRMA, GRUPO_CON_CUENTA, GRUPO_TODOS, LISTA, NADIE, NO_SE,
                    ORGANIZACION, VENCIDO, Aviso, como_lista, decir, forma_rara, habla_de, leer_deposito, permisos_de_lista, sentencias, simple, t)

ANA = {"AWS": "arn:aws:iam::111122223333:user/ana"}
problemas = 0


def bien(texto):
    print(f"{t('bien', 'fine')}   {texto}")


def falla(texto):
    global problemas
    problemas += 1
    print(f"{t('FALLA', 'FAIL')}  {texto}")


def linea(sid, efecto="Allow", quien="*", cuando=None, **otros):
    hecha = {"Sid": sid, "Effect": efecto, "Principal": quien, "Action": "s3:GetObject", "Resource": "arn:aws:s3:::caja/*", **otros}
    if cuando:
        hecha["Condition"] = cuando
    return hecha


def caja(*lineas, lista=(), **etiquetas):
    permisos = [{"Grantee": {"Type": "CanonicalUser", "ID": "ana"}, "Permission": "FULL_CONTROL"}]
    permisos += [{"Grantee": {"Type": "Group", "URI": grupo}, "Permission": permiso} for grupo, permiso in lista]
    return {"nombre": "caja", "cuenta": "ana", "archivo": "a.txt", "etiquetas": etiquetas,
            "politica": {"Version": "2012-10-17", "Statement": list(lineas)}, "lista": {"Grants": permisos}}


def casos():
    """Qué se prueba, el depósito, el bloqueo, a quién le llega y las reglas que valen."""
    abre, cierra, de_ana = linea("Abre"), linea("Cierra", "Deny"), linea("DeAna", quien=ANA)
    todos, con_cuenta = (GRUPO_TODOS, "READ"), (GRUPO_CON_CUENTA, "READ")
    si = {"StringEquals": {ETIQUETA + "estado": "si"}}
    return [
        (t("nada lo abre", "nothing opens it"), caja(de_ana), False, NADIE, (None,)),
        (t("nada lo abre, con el bloqueo prendido", "nothing opens it, with the block on"), caja(de_ana), True, NADIE, (None,)),
        (t("una línea para cualquiera", "a line for anyone"), caja(de_ana, abre), False, CUALQUIERA, ("Abre",)),
        (t("la misma línea, con el bloqueo prendido", "the same line, with the block on"), caja(de_ana, abre), True, NADIE, (BLOQUEO,)),
        (t('hueco 1: {"AWS": "*"}', 'gap 1: {"AWS": "*"}'), caja(linea("Abre", quien={"AWS": "*"})), False, CUALQUIERA, ("Abre",)),
        (t("hueco 1: el asterisco en una lista", "gap 1: the asterisk in a list"), caja(linea("Abre", quien={"AWS": [ANA["AWS"], "*"]})), False, CUALQUIERA, ("Abre",)),
        (t("hueco 1: una lista de dos personas", "gap 1: a list of two people"), caja(linea("DeDos", quien={"AWS": [ANA["AWS"], "arn:aws:iam::111122223333:user/beto"]})), False, NADIE, (None,)),
        (t("hueco 2: la lista, para todos", "gap 2: the list, for everyone"), caja(de_ana, lista=[todos]), False, CUALQUIERA, (LISTA,)),
        (t("hueco 2: la lista, para quien tenga cuenta", "gap 2: the list, for whoever has an account"), caja(de_ana, lista=[con_cuenta]), False, CON_CUENTA, (LISTA,)),
        (t("hueco 2: los dos grupos, en un orden", "gap 2: both groups, in one order"), caja(de_ana, lista=[con_cuenta, todos]), False, CUALQUIERA, (LISTA,)),
        (t("hueco 2: los dos grupos, en el otro orden", "gap 2: both groups, in the other order"), caja(de_ana, lista=[todos, con_cuenta]), False, CUALQUIERA, (LISTA,)),
        (t("hueco 2: FULL_CONTROL incluye leer", "gap 2: FULL_CONTROL includes reading"), caja(de_ana, lista=[(GRUPO_TODOS, "FULL_CONTROL")]), False, CUALQUIERA, (LISTA,)),
        (t("hueco 2: READ_ACP deja ver la lista, no el archivo", "gap 2: READ_ACP lets them see the list, not the file"), caja(de_ana, lista=[(GRUPO_TODOS, "READ_ACP")]), False, NADIE, (None,)),
        (t("hueco 3: la lista abre y el bloqueo está prendido", "gap 3: the list opens and the block is on"), caja(de_ana, lista=[con_cuenta]), True, NADIE, (BLOQUEO,)),
        (t("hueco 3: un Deny después de lo que abre", "gap 3: a Deny after what opens"), caja(abre, cierra), False, NADIE, ("Cierra",)),
        (t("hueco 3: un Deny y la lista para todos", "gap 3: a Deny and the list for everyone"), caja(cierra, lista=[todos]), False, NADIE, ("Cierra",)),
        (t("hueco 3: la línea abre a todos y la lista, a quien tenga cuenta", "gap 3: the line opens to everyone and the list, to whoever has an account"), caja(abre, lista=[con_cuenta]), False, CUALQUIERA, ("Abre",)),
        (t("una condición que se cumple", "a condition that is met"), caja(linea("Abre", cuando=si), estado="si"), False, CUALQUIERA, ("Abre",)),
        (t("una condición que no se cumple, con el bloqueo prendido", "a condition that is not met, with the block on"), caja(linea("Abre", cuando=si)), True, NADIE, (None,)),
        (t("un Deny que no alcanza a este archivo", "a Deny that doesn't reach this file"), caja(abre, linea("Cierra", "Deny", cuando=si)), False, CUALQUIERA, ("Abre",)),
        (t("algo que no está en el recorte", "something outside the subset"), caja(linea("Raro", cuando={"IpAddress": {"aws:SourceIp": "203.0.113.0/24"}})), False, NO_SE, ("IpAddress",)),
    ]


def publico():
    print(t("Quién llega (huecos 1 a 3)", "Who it reaches (gaps 1 to 3)"))
    modulo, antes, lista = cargar_publico(), problemas, casos()
    for que, deposito, bloqueo, esperado, reglas in lista:
        try:
            quien, regla = a_quien(modulo, deposito, bloqueo)
        except Falta:
            raise
        except Aviso as aviso:
            falla(f"{que}. {aviso}")
            continue
        if quien != esperado:
            falla(t(f"{que}: se esperaba «{decir(esperado)}» y dio «{decir(quien)}»", f"{que}: expected “{decir(esperado)}” and got “{decir(quien)}”"))
        elif regla not in reglas:
            falla(t(f"{que}: a quién le llega está bien, pero la regla que decide es otra (dio {regla!r})", f"{que}: who it reaches is right, but the rule that decides is another (it gave {regla!r})"))
    if problemas == antes:
        bien(t(f"los {len(lista)} casos dan lo que tienen que dar", f"the {len(lista)} cases give what they have to give"))


def llega(deposito, bloqueo, identidad=None, accion="s3:GetObject"):
    """Un criterio propio, aparte de tu programa. Sin identidad, es alguien de afuera."""
    raro = forma_rara(deposito)
    if raro:
        raise Aviso(t(f"{deposito['nombre']}: no lo puedo evaluar, por {raro}. Usá solo lo que lee la clase.", f"{deposito['nombre']}: I can't evaluate it, because of {raro}. Use only what the class reads."))
    datos = {ETIQUETA + n: v for n, v in deposito["etiquetas"].items()}
    if identidad:
        datos["aws:PrincipalOrgID"] = ORGANIZACION
    efectos = set()
    for _, sentencia in sentencias(deposito):
        principal = sentencia["Principal"]
        nombres = como_lista(principal["AWS"] if isinstance(principal, dict) else principal)
        if ("*" in nombres or identidad in nombres) and habla_de(sentencia, accion, f"arn:aws:s3:::{deposito['nombre']}/{deposito['archivo']}", datos):
            efectos.add(sentencia["Effect"])
    por_lista = accion == "s3:GetObject" and any(g in (GRUPO_TODOS, GRUPO_CON_CUENTA) and p in ("READ", "FULL_CONTROL") for g, p in permisos_de_lista(deposito))
    return "Deny" not in efectos and ("Allow" in efectos or por_lista) and bool(identidad or not bloqueo)


def arreglo():
    print(t("Arreglo (trabajo/depositos/)", "Fix (trabajo/depositos/)"))
    antes = problemas
    afuera, coordina, celia, copias = None, "arn:aws:iam::444455556666:role/coordinacion", "arn:aws:iam::111122223333:user/celia", "arn:aws:iam::111122223333:role/copias"
    otra = "arn:aws:iam::444455556666:role/voluntarios"
    nada, publicado, borrador = {}, {"estado": "publicado"}, {"estado": "borrador"}
    # Depósito, archivo (None: el del caso), etiquetas (None: las del caso), quién, si tiene que llegar.
    pruebas = [
        ("pagina", None, None, afuera, True), ("pagina", "nueva.html", nada, afuera, False),
        ("fotos", None, None, afuera, False), ("fotos", "feria/0461.jpg", publicado, afuera, True), ("fotos", "feria/0462.jpg", borrador, afuera, False), ("fotos", "feria/0463.jpg", nada, afuera, False),
        ("actas", None, None, afuera, False), ("actas", None, None, coordina, True), ("actas", None, None, otra, False),
        ("talleres", None, None, afuera, False), ("talleres", None, None, coordina, True), ("talleres", None, None, otra, False),
        ("socios", None, None, afuera, False), ("socios", None, None, coordina, True), ("socios", None, None, otra, False),
        ("boletin", None, None, afuera, False), ("boletin", None, None, coordina, True),
        ("planillas", None, None, afuera, False), ("planillas", None, None, celia, True), ("planillas", None, None, copias, False), ("planillas", "turnos/2027-03.csv", nada, afuera, False),
        ("copias", None, None, afuera, False), ("copias", None, None, copias, True),
    ]
    rotos = set()
    for corto, archivo, etiquetas, quien, tiene_que in pruebas:
        nombre = f"red-calafate-{corto}"
        try:
            deposito, bloqueo = leer_deposito("trabajo", nombre)
            if archivo:
                # La lista de acceso es de cada archivo: uno nuevo no hereda los permisos del otro.
                deposito.update(archivo=archivo, etiquetas=etiquetas, lista={"Grants": []})
            # A lo público se llega con el bloqueo de hoy. Lo que se cierra tiene que seguir cerrado sin él.
            dio = llega(deposito, bloqueo if tiene_que else False, quien)
        except Aviso as aviso:
            if nombre not in rotos:
                falla(str(aviso))
            rotos.add(nombre)
            continue
        if dio != tiene_que:
            persona = quien.split(":")[-1] if quien else t("alguien de afuera", "someone outside")
            marca = ", ".join(f"{k}={v}" for k, v in deposito["etiquetas"].items()) or t("sin etiqueta", "no tag")
            falla(t(f"{nombre}/{deposito['archivo']} ({marca}): {persona} {'tiene que poder leerlo y no puede' if tiene_que else 'lo puede leer sin el bloqueo general, y no tiene que poder'}",
                    f"{nombre}/{deposito['archivo']} ({marca}): {persona} {'has to be able to read it and can not' if tiene_que else 'can read it without the general block, and must not'}"))
    if problemas == antes:
        bien(t(f"los {len(pruebas)} pedidos dan lo que la Red quiere, también sin el bloqueo general", f"the {len(pruebas)} requests give what the Red wants, also without the general block"))


def enlaces():
    print(t("Enlaces firmados (huecos 4 y 5)", "Signed URLs (gaps 4 and 5)"))
    modulo, antes = cargar_enlaces(), problemas
    base = {"ruta": "caja/a.txt", "clave": "k1", "vence": "2027-01-10T12:00:00Z"}
    claves, ahora = {"k1": "uno", "k2": "dos"}, "2027-01-10T11:00:00Z"

    def buena(pedido, secreto):
        return {**pedido, "firma": hmac.new(secreto.encode(), "\n".join(["GET", pedido["ruta"], pedido["clave"], pedido["vence"]]).encode(), hashlib.sha256).hexdigest()}

    if firma_de(modulo, "uno", base) != buena(base, "uno")["firma"]:
        falla(t("hueco 4: la firma no es el HMAC con SHA-256 de texto_a_firmar(pedido) con ese secreto", "gap 4: the signature is not the HMAC with SHA-256 of texto_a_firmar(pedido) with that secret"))
    ok = buena(base, "uno")
    lista = [
        (t("un enlace vigente", "a link in force"), ok, claves, ahora, (ENTRA,)),
        (t("el mismo enlace, por segunda vez", "the same link, a second time"), ok, claves, ahora, (ENTRA,)),
        (t("firmado con la otra clave vigente", "signed with the other key in force"), buena({**base, "clave": "k2"}, "dos"), claves, ahora, (ENTRA,)),
        (t("cambiaron la ruta", "the path was changed"), {**ok, "ruta": "caja/b.txt"}, claves, ahora, (FIRMA,)),
        (t("cambiaron el vencimiento", "the expiry was changed"), {**ok, "vence": "2028-01-10T12:00:00Z"}, claves, "2027-01-10T13:00:00Z", (FIRMA,)),
        (t("cambiaron un carácter de la firma", "one character of the signature was changed"), {**ok, "firma": ("0" if ok["firma"][0] != "0" else "1") + ok["firma"][1:]}, claves, ahora, (FIRMA,)),
        (t("la firma está vacía", "the signature is empty"), {**ok, "firma": ""}, claves, ahora, (FIRMA,)),
        (t("firmado con un secreto que no es", "signed with the wrong secret"), buena(base, "tres"), claves, ahora, (FIRMA,)),
        (t("dice otra clave vigente", "it names another key in force"), {**ok, "clave": "k2"}, claves, ahora, (FIRMA,)),
        (t("un enlace vencido", "an expired link"), ok, claves, "2027-01-10T12:00:01Z", (VENCIDO,)),
        (t("un enlace vencido hace un año", "a link that expired a year ago"), ok, claves, "2028-01-09T01:00:00Z", (VENCIDO,)),
        (t("la clave ya se retiró", "the key has been retired"), ok, {"k2": "dos"}, ahora, (CLAVE,)),
        (t("no queda ninguna clave", "there are no keys left"), ok, {}, ahora, (CLAVE,)),
        (t("vencido y con la clave retirada", "expired and with the key retired"), ok, {}, "2028-01-09T01:00:00Z", (CLAVE, VENCIDO)),
    ]
    for que, pedido, vigentes, momento, valen in lista:
        try:
            dio = que_pasa(modulo, dict(pedido), dict(vigentes), momento)
        except Falta:
            raise
        except Aviso as aviso:
            falla(f"{t('hueco 5', 'gap 5')}: {que}. {aviso}")
            continue
        if dio not in valen:
            falla(t(f"hueco 5: {que}: se esperaba «{decir(valen[0])}» y dio «{decir(dio)}»", f"gap 5: {que}: expected “{decir(valen[0])}” and got “{decir(dio)}”"))
    if problemas == antes:
        bien(t(f"la firma y los {len(lista)} enlaces dan lo que tienen que dar", f"the signature and the {len(lista)} links give what they have to give"))


def tablas():
    print(t("Tablas", "Tables"))
    for nombre in TABLAS:
        try:
            filas = comparar(nombre)
        except Falta:
            raise
        except Aviso as aviso:
            falla(str(aviso))
            continue
        distintas = [f for f in filas if f[-1]]
        sin_explicar = [f[0] for f in distintas if simple(f[1]["explicacion"]) in VACIOS]
        if sin_explicar:
            falla(t(f"{nombre}.csv: falta explicar la diferencia en {', '.join(sin_explicar)}. No cambies lo previsto: escribí qué no miraste.",
                    f"{nombre}.csv: the difference in {', '.join(sin_explicar)} is not explained. Don't change your prediction: write what you missed."))
        elif distintas:
            bien(t(f"{nombre}.csv: difieren {', '.join(f[0] for f in distintas)}, con explicación. No la leo: comparala con la solución",
                   f"{nombre}.csv: {', '.join(f[0] for f in distintas)} differ, with an explanation. I don't read it: compare it with the solution"))
        else:
            bien(t(f"{nombre}.csv: coincide todo", f"{nombre}.csv: everything matches"))


if __name__ == "__main__":
    for salida in (sys.stdout, sys.stderr):
        salida.reconfigure(encoding="utf-8")
    partes = {"publico": publico, "arreglo": arreglo, "enlaces": enlaces, "tablas": tablas}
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
