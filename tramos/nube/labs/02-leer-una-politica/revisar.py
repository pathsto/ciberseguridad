#!/usr/bin/env python3
"""Revisa lo que hay en trabajo/. Tiene los casos con su respuesta: abrilo después de terminar.

    python3 revisar.py evaluador    tu programa, con casos chicos
    python3 revisar.py tablas       tus tres tablas: que cada diferencia esté explicada
    python3 revisar.py              todo
"""
import sys

from evaluar import CARPETAS, VACIOS, Falta, cargar_evaluador, comparar, correr
from piezas import CUENTA, NO_SE, PERMITIDO, PROHIBIDO, SIN_PERMISO, Aviso, decir, simple, t

ANA, BETO = f"arn:aws:iam::{CUENTA}:user/ana", f"arn:aws:iam::{CUENTA}:user/beto"
CAJA = "arn:aws:s3:::caja"
problemas = 0


def bien(texto):
    print(f"{t('bien', 'fine')}   {texto}")


def falla(texto):
    global problemas
    problemas += 1
    print(f"{t('FALLA', 'FAIL')}  {texto}")


def s(sid, efecto="Allow", accion="s3:GetObject", recurso=CAJA + "/*", quien=None, cuando=None, **otros):
    """Una sentencia. Con quien, es de la política de un depósito."""
    hecha = {"Sid": sid, "Effect": efecto, "Action": accion, "Resource": recurso, **otros}
    if quien:
        hecha["Principal"] = quien if quien == "*" else {"AWS": quien}
    if cuando:
        hecha["Condition"] = cuando
    return {k: v for k, v in hecha.items() if v is not None}


def pol(*lista, del_recurso=False):
    return {"nombre": "deposito" if del_recurso else "identidad", "del_recurso": del_recurso, "documento": {"Version": "2012-10-17", "Statement": list(lista)}}


def ped(recurso="/a.txt", accion="s3:GetObject", quien=ANA, **datos):
    return {"id": "-", "quien": quien, "accion": accion, "recurso": CAJA + recurso, "datos": datos}


def cuando(operador, valor, clave="color"):
    return {operador: {clave: valor}}


def casos():
    """Qué se prueba, el pedido, las políticas, el resultado y las líneas que valen."""
    si, no = s("Si"), s("No", "Deny")
    nada = lambda *a, **k: s("Raro", *a, **k)
    return [
        (t("sin políticas", "no policies"), ped(), [], SIN_PERMISO, ()),
        (t("un Allow que coincide", "a matching Allow"), ped(), [pol(si)], PERMITIDO, ("Si",)),
        (t("un Allow para otra acción", "an Allow for another action"), ped(accion="s3:PutObject"), [pol(si)], SIN_PERMISO, ()),
        (t("un Deny después del Allow", "a Deny after the Allow"), ped(), [pol(si, no)], PROHIBIDO, ("No",)),
        (t("un Deny antes del Allow", "a Deny before the Allow"), ped(), [pol(no, si)], PROHIBIDO, ("No",)),
        (t("un Deny en la política del depósito", "a Deny in the bucket policy"), ped(), [pol(si), pol(s("No", "Deny", quien="*"), del_recurso=True)], PROHIBIDO, ("No",)),
        (t("un Deny solo, sin ningún Allow", "a Deny alone, with no Allow"), ped(), [pol(no)], PROHIBIDO, ("No",)),
        (t("un Allow solo en la política del depósito", "an Allow only in the bucket policy"), ped(), [pol(s("Si", quien=[BETO, ANA]), del_recurso=True)], PERMITIDO, ("Si",)),
        (t("la política del depósito nombra a otra persona", "the bucket policy names another person"), ped(), [pol(s("Si", quien=BETO), del_recurso=True)], SIN_PERMISO, ()),
        (t("dos Allow que coinciden", "two matching Allows"), ped(), [pol(si, s("Tambien"))], PERMITIDO, ("Si", "Tambien")),
        (t("hueco 1: el segundo recurso de una lista", "gap 1: the second resource in a list"), ped(), [pol(s("Si", recurso=[CAJA, CAJA + "/*"]))], PERMITIDO, ("Si",)),
        (t("hueco 1: el depósito no es lo que tiene adentro", "gap 1: the bucket is not what is inside it"), ped(""), [pol(s("Si", accion="s3:*"))], SIN_PERMISO, ()),
        (t("hueco 1: un nombre que empieza igual", "gap 1: a name that starts the same"), ped("-vieja/a.txt"), [pol(si)], SIN_PERMISO, ()),
        (t("hueco 1: un comodín que alcanza a ese nombre", "gap 1: a wildcard that reaches that name"), ped("-vieja/a.txt"), [pol(s("Si", recurso=CAJA + "*"))], PERMITIDO, ("Si",)),
        (t("hueco 1: ? es un carácter", "gap 1: ? is one character"), ped("/2026/a"), [pol(s("Si", recurso=CAJA + "/202?/*"))], PERMITIDO, ("Si",)),
        (t("hueco 1: ? no es dos caracteres", "gap 1: ? is not two characters"), ped("/20267/a"), [pol(s("Si", recurso=CAJA + "/202?/*"))], SIN_PERMISO, ()),
        (t("hueco 1: las mayúsculas del recurso", "gap 1: upper and lower case in the resource"), ped("/A.txt"), [pol(s("Si", recurso=CAJA + "/a.txt"))], SIN_PERMISO, ()),
        (t("hueco 2: NotAction", "gap 2: NotAction"), ped(), [pol(nada(accion=None, NotAction="s3:DeleteObject"))], NO_SE, None),
        (t("hueco 2: NotResource", "gap 2: NotResource"), ped(), [pol(nada(recurso=None, NotResource=CAJA + "/b*"))], NO_SE, None),
        (t("hueco 2: NotPrincipal", "gap 2: NotPrincipal"), ped(), [pol(nada("Deny", NotPrincipal={"AWS": BETO}), del_recurso=True)], NO_SE, None),
        (t("hueco 2: una condición de fecha", "gap 2: a date condition"), ped(), [pol(nada(cuando=cuando("DateLessThan", "2027-01-01T00:00:00Z", "aws:CurrentTime")))], NO_SE, None),
        (t("hueco 2: un operador que empieza como uno conocido", "gap 2: an operator that starts like a known one"), ped(), [pol(nada(cuando=cuando("StringEqualsIfExists", "azul")))], NO_SE, None),
        (t("hueco 2: StringNotLike", "gap 2: StringNotLike"), ped(), [pol(nada(cuando=cuando("StringNotLike", "a*")))], NO_SE, None),
        (t("hueco 2: algo desconocido al lado de un Allow que coincide", "gap 2: something unknown next to a matching Allow"), ped(), [pol(si, nada("Deny", accion=None, NotAction="s3:PutObject"))], NO_SE, None),
        (t("hueco 3: StringEquals, igual", "gap 3: StringEquals, equal"), ped(color="azul"), [pol(s("Si", cuando=cuando("StringEquals", "azul")))], PERMITIDO, ("Si",)),
        (t("hueco 3: StringEquals, distinto", "gap 3: StringEquals, different"), ped(color="rojo"), [pol(s("Si", cuando=cuando("StringEquals", "azul")))], SIN_PERMISO, ()),
        (t("hueco 3: StringEquals, el pedido no trae el dato", "gap 3: StringEquals, the request doesn't carry the value"), ped(), [pol(s("Si", cuando=cuando("StringEquals", "azul")))], SIN_PERMISO, ()),
        (t("hueco 3: StringEquals no usa comodines", "gap 3: StringEquals doesn't use wildcards"), ped(color="azul"), [pol(s("Si", cuando=cuando("StringEquals", "a*")))], SIN_PERMISO, ()),
        (t("hueco 3: StringEquals con dos valores", "gap 3: StringEquals with two values"), ped(color="rojo"), [pol(s("Si", cuando=cuando("StringEquals", ["azul", "rojo"])))], PERMITIDO, ("Si",)),
        (t("hueco 3: StringLike con comodín", "gap 3: StringLike with a wildcard"), ped(color="azul"), [pol(s("Si", cuando=cuando("StringLike", ["ver*", "a?ul"])))], PERMITIDO, ("Si",)),
        (t("hueco 3: StringLike, el pedido no trae el dato", "gap 3: StringLike, the request doesn't carry the value"), ped(), [pol(s("Si", cuando=cuando("StringLike", "*")))], SIN_PERMISO, ()),
        (t("hueco 3: StringNotEquals, igual", "gap 3: StringNotEquals, equal"), ped(color="azul"), [pol(s("Si", cuando=cuando("StringNotEquals", "azul")))], SIN_PERMISO, ()),
        (t("hueco 3: StringNotEquals, distinto", "gap 3: StringNotEquals, different"), ped(color="rojo"), [pol(s("Si", cuando=cuando("StringNotEquals", "azul")))], PERMITIDO, ("Si",)),
        (t("hueco 3: StringNotEquals, el pedido no trae el dato", "gap 3: StringNotEquals, the request doesn't carry the value"), ped(), [pol(s("Si", cuando=cuando("StringNotEquals", "azul")))], PERMITIDO, ("Si",)),
        (t("hueco 3: StringNotEquals con dos valores", "gap 3: StringNotEquals with two values"), ped(color="rojo"), [pol(s("Si", cuando=cuando("StringNotEquals", ["azul", "rojo"])))], SIN_PERMISO, ()),
        (t("dos condiciones, y se cumple una sola", "two conditions, and only one is met"), ped(color="azul"), [pol(s("Si", cuando={"StringEquals": {"color": "azul"}, "StringLike": {"forma": "r*"}}))], SIN_PERMISO, ()),
    ]


def evaluador():
    print(t("Evaluador", "Evaluator"))
    modulo, antes, lista = cargar_evaluador(), problemas, casos()
    for que, pedido, politicas, esperado, lineas in lista:
        try:
            resultado, linea = correr(modulo, pedido, politicas)
        except Falta:
            raise
        except Aviso as aviso:
            falla(f"{que}. {aviso}")
            continue
        if resultado != esperado:
            falla(t(f"{que}: se esperaba «{decir(esperado)}» y dio «{decir(resultado)}»", f"{que}: expected “{decir(esperado)}” and got “{decir(resultado)}”"))
        elif lineas and linea not in lineas:
            falla(t(f"{que}: el resultado está bien, pero nombra otra línea ({linea})", f"{que}: the result is right, but it names another line ({linea})"))
        elif lineas == () and linea and simple(str(linea)) in ("si", "no", "tambien"):
            falla(t(f"{que}: si ninguna línea coincide, no hay línea que nombrar", f"{que}: if no line matches, there is no line to name"))
    if problemas == antes:
        bien(t(f"los {len(lista)} casos dan lo que tienen que dar", f"the {len(lista)} cases give what they have to give"))


def tablas():
    print(t("Tablas", "Tables"))
    modulo = cargar_evaluador()
    for nombre in CARPETAS:
        try:
            filas = comparar(nombre, modulo)
        except Falta:
            raise
        except Aviso as aviso:
            falla(str(aviso))
            continue
        distintas = [f for f in filas if f[4]]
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
    partes = {"evaluador": [evaluador], "tablas": [tablas]}
    if len(sys.argv) > 2 or (len(sys.argv) == 2 and sys.argv[1] not in partes):
        sys.exit(__doc__.strip())
    try:
        for parte in partes.get("".join(sys.argv[1:]), [evaluador, tablas]):
            parte()
    except Aviso as aviso:
        sys.exit(str(aviso))
    if problemas:
        sys.exit(t(f"Quedan {problemas} por arreglar.", f"{problemas} left to fix."))
    print(t("Listo: no falta nada.", "Done: nothing is missing.") if len(sys.argv) == 1 else t("Bien esta parte.", "This part is fine."))
