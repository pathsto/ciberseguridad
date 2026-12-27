#!/usr/bin/env python3
"""Prueba el laboratorio y lo que publica la clase. Lo llama probar.sh.

    python3 probar.py COPIA CLASE ordenes     miles de órdenes de cambio contra un criterio escrito aparte
    python3 probar.py COPIA CLASE publicado   lo que publica la clase y entregas válidas completas
    python3 probar.py COPIA CLASE respuestas  lo que hay que rechazar y otras maneras de escribir

Cada parte usa su propia copia: se pueden correr a la vez.
"""
import itertools
import random
import re
import shutil
import subprocess
import sys
from pathlib import Path

copia, clase = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
parte = sys.argv[3]
trabajo = copia / "trabajo"
hechas = 0


def correr(*args, codigo=0, dice=(), no_dice=()):
    global hechas
    r = subprocess.run([sys.executable, "-B", *args], capture_output=True, text=True, encoding="utf-8", cwd=copia)
    salida = (r.stdout + r.stderr).rstrip()
    assert "Traceback" not in salida, salida
    assert r.returncode == codigo, f"{args}: salió con {r.returncode} y no con {codigo}\n{salida}"
    for d in dice:
        assert d in salida, f"{args}: falta «{d}»\n{salida}"
    for d in no_dice:
        assert d not in salida, f"{args}: sobra «{d}»\n{salida}"
    hechas += 1
    return salida


def poner(archivo, texto):
    (trabajo / archivo).write_text(texto, encoding="utf-8")


def publicado(nombre, lengua="es"):
    base, tipo = nombre.split(".")
    return (copia / f"solucion/{base}{'.en' if lengua == 'en' else ''}.{tipo}").read_text(encoding="utf-8")


def de_nuevo(lengua="es"):
    shutil.rmtree(trabajo, ignore_errors=True)
    correr("simular.py", "preparar", *(["en"] if lengua == "en" else []))
    for nombre in ("alcance.csv", "fallas.txt", "plan.txt", "bitacora.csv", "informe.txt"):
        poner(nombre, publicado(nombre, lengua))


FALLAS = ["FALLA", "FAIL", "mirá", "look  "]

# 1. La solución publicada, entera, y lo que muestra la clase.
def publicada():
    bloques = 0
    for lengua, sufijo in (("es", ""), ("en", ".en")):
        de_nuevo(lengua)
        salidas = [correr("simular.py", "correr", f"planes/falla-{n}{sufijo}.txt") for n in (1, 2, 3)]
        salidas.append(correr("simular.py", "correr"))
        salidas.append(correr("revisar.py", dice=["no falta nada" if lengua == "es" else "nothing is missing"], no_dice=FALLAS))
        salidas += [publicado(n, lengua) for n in ("plan.txt", "bitacora.csv", "alcance.csv")]
        # El plan del error plantado está en su propio archivo, escrito en la clase.
        error = (clase / f"error{sufijo}.md").read_text(encoding="utf-8")
        plan_error, salida_error = re.findall(r"^```text\n(.*?)^```", error, re.M | re.S)
        poner("plan.txt", plan_error)
        corrida = correr("simular.py", "correr")
        assert salida_error.rstrip() in corrida, f"error{sufijo}.md publica algo que el laboratorio no muestra:\n{corrida}"
        bloques += 1
        for archivo in ("practica", "solucion-practica"):
            for bloque in re.findall(r"^```text\n(.*?)^```", (clase / f"{archivo}{sufijo}.md").read_text(encoding="utf-8"), re.M | re.S):
                assert any(bloque.rstrip() in s for s in salidas), f"{archivo}{sufijo}.md publica algo que el laboratorio no muestra:\n{bloque}"
                bloques += 1
        # La tabla de la práctica es la del inventario.
        practica = (clase / f"practica{sufijo}.md").read_text(encoding="utf-8")
        inventario = (copia / f"inventario{sufijo}.csv").read_text(encoding="utf-8").splitlines()
        assert len(inventario) == 13
        for fila in inventario[1:]:
            cred, tipo, usa, abre, lee, nota = fila.split(",")
            assert f"| `{cred}` | {tipo} | {usa} | `{abre}` | {' '.join(f'`{x}`' for x in lee.split())} | {nota} |".replace("|  |", "| |") in practica, cred
    es, en = ([f.split(",") for f in (copia / n).read_text(encoding="utf-8").splitlines()[1:]] for n in ("inventario.csv", "inventario.en.csv"))
    assert [(f[0], f[3], f[4]) for f in es] == [(f[0], f[3], f[4]) for f in en]
    print(f"solución: bien. {bloques} bloques de la clase, iguales a la salida")


# 2. Los planes de seis cambios enteros, en cualquier orden: el criterio se escribe acá aparte y se compara con el simulador.
sys.path.insert(0, str(copia))
sys.dont_write_bytecode = True
from comun import INVENTARIO  # noqa: E402
from simular import EXPUESTAS, QUIENES, simular  # noqa: E402

BLOQUES = {"ssh-ivan": None, "clave-copias": None, "token-servicio": None, "token-agente": None}
BLOQUES = {c: [("crear", c), ("entregar", c), ("anular", c)] for c in BLOQUES}
BLOQUES["contrasena-lucia"] = [("cambiar", "contrasena-lucia")]
BLOQUES["sesion-lucia"] = [("cerrar", "sesion-lucia")]
assert set(EXPUESTAS) == set(BLOQUES)


def cierra(pasos):
    """Sin mirar el simulador: ningún token nuevo llega con ssh-ivan viva, y la sesión se cierra después de cambiar la contraseña."""
    donde = {p: i for i, p in enumerate(pasos)}
    return (all(donde["anular", "ssh-ivan"] < donde["entregar", c] for c in ("token-servicio", "token-agente"))
            and donde["cambiar", "contrasena-lucia"] < donde["cerrar", "sesion-lucia"])


def corte(pasos, cred):
    donde = {p: i for i, p in enumerate(pasos)}
    return 5 * max(0, donde["entregar", cred] - donde["anular", cred])


def comparar(pasos):
    r = simular({"pasos": pasos, "desde": "notebook-ivan", "aislado": True})
    assert (not any(r["accesos"].prueba().values())) == cierra(pasos), pasos
    assert all(r["accesos"].trabaja(c) and r["accesos"].usa[c] for c in QUIENES), pasos
    for c in ("token-servicio", "token-agente", "clave-copias", "ssh-ivan"):
        assert r["cortado"][c] == corte(pasos, c), pasos
    return cierra(pasos)


buenos = sum(comparar([p for c in orden for p in BLOQUES[c]]) for orden in itertools.permutations(BLOQUES))
assert buenos == 120, buenos
azar = random.Random(6)
validos = []
for _ in range(20000 if parte == "ordenes" else 400):
    pasos = [p for b in BLOQUES.values() for p in b]
    azar.shuffle(pasos)
    donde = {p: i for i, p in enumerate(pasos)}
    # Antes de entregar una nueva hay que crearla. Anular puede ir en cualquier lugar.
    for c in ("ssh-ivan", "clave-copias", "token-servicio", "token-agente"):
        i, j = donde["crear", c], donde["entregar", c]
        if i > j:
            pasos[i], pasos[j] = pasos[j], pasos[i]
    # Una nueva se crea antes que se anule, o la vieja se anula primero: las dos valen.
    if comparar(pasos):
        validos.append(pasos)
if parte == "ordenes":
    print(f"órdenes: 720 enteros, {buenos} no dejan nada abierto; 20000 mezclados, {len(validos)} no dejan nada abierto")
    sys.exit()
if parte == "publicado":
    publicada()

# 3. Planes válidos que pasan por el verificador completo, con sus cortes anotados.
CABEZA = "numero,hora_hecho,hora_anotado,quien,tipo,que,motivo,evidencia,corrige\n"


def entrega(pasos, decide="Marta", anota_corte=True, cortes_por="Marta", desde="notebook-ivan"):
    """Escribe plan, bitácora e informe de alguien que hace bien su parte."""
    r = simular({"pasos": pasos, "desde": "notebook-ivan", "aislado": True})
    filas = [f"2027-07-08T13:50:00Z,2027-07-08T13:55:00Z,{decide},decision,Cambiar las seis,Estaban al alcance de quien entró,inventario,"]
    for c in EXPUESTAS:
        n = max(i for i, (v, x) in enumerate(pasos, 1) if x == c and v in ("anular", "cambiar", "cerrar"))
        hora = f"{14 + (n - 1) * 5 // 60}:{(n - 1) * 5 % 60:02d}"
        filas.append(f"2027-07-08T{hora}:00Z,2027-07-08T{hora}:30Z,Iván,accion,Cambio de {c},,p{n:02d},")
    for c, nombre in (("token-servicio", "el servicio"), ("token-agente", "al agente")):
        if r["cortado"][c] and anota_corte:
            n = next(x["n"] for x in r["pasos"] if c in x["sin"])
            filas.append(f"2027-07-08T13:56:00Z,2027-07-08T13:57:00Z,{cortes_por},decision,Cortar {nombre} hasta darle el token nuevo,Prefiero que pare a que publique otra persona,p{n},")
    poner("bitacora.csv", CABEZA + "".join(f"{i},{f}\n" for i, f in enumerate(filas, 1)))
    poner("plan.txt", f"desde: {desde}\nespero: x\n" + "".join(f"{v} {c}\n" for v, c in pasos))
    poner("informe.txt", f"servicio_cortado_min: {r['cortado']['token-servicio']} min\nagente_cortado_min: {r['cortado']['token-agente']}\npor_que_esas: x\nborrar_no_alcanza: x\nno_se_sabe: x\n")
    return r


de_nuevo()
BIEN = [tuple(x.split()) for x in publicado("plan.txt").splitlines()[2:]]
for pasos in [] if parte != "publicado" else validos[:25] + [[p for c in orden for p in BLOQUES[c]] for orden in (("ssh-ivan", "contrasena-lucia", "sesion-lucia", "clave-copias", "token-agente", "token-servicio"), ("contrasena-lucia", "clave-copias", "ssh-ivan", "token-servicio", "sesion-lucia", "token-agente"))]:
    r = entrega(pasos)
    correr("simular.py", "correr")
    correr("revisar.py", no_dice=["FALLA"])
    if r["cortado"]["token-servicio"]:
        entrega(pasos, anota_corte=False)
        correr("revisar.py", "informe", codigo=1, dice=["falta una entrada decision que lo nombre"])
        entrega(pasos, cortes_por="Iván")
        correr("revisar.py", "informe", codigo=1, dice=["La autoriza Marta"])

if parte == "publicado":
    # El plan 3 que falla, si alguien lo elige y lo anota, vale. También con los dos cortes en una sola entrada.
    falla3 = [tuple(x.split()) for x in (copia / "planes/falla-3.txt").read_text(encoding="utf-8").splitlines() if re.match("crear|entregar|anular|cambiar|cerrar", x)]
    assert entrega(falla3)["cortado"]["token-servicio"] == 55
    correr("revisar.py", dice=["el corte está decidido", "¿Hacía falta?"], no_dice=["FALLA"])
    renglones = [r for r in (trabajo / "bitacora.csv").read_text(encoding="utf-8").splitlines() if "Cortar" not in r]
    poner("bitacora.csv", "\n".join(renglones) + "\n8,2027-07-08T13:56:00Z,2027-07-08T13:57:00Z,Marta,decision,Parar el servicio y el agente,Prefiero que paren,p01 y p02,\n")
    correr("revisar.py", no_dice=["FALLA"])

    # Un token leído se puede arreglar creando otro, como dice la solución.
    entrega([("crear", "token-agente"), ("entregar", "token-agente"), ("anular", "token-agente")] + BIEN)
    correr("revisar.py", dice=["p02: quien entró leyó la nueva, token-agente"], no_dice=["FALLA"])
    # La sesión cerrada dos veces, antes y después de la contraseña.
    entrega([("cerrar", "sesion-lucia")] + BIEN)
    correr("simular.py", "correr", dice=["quien entró abre otra sesión: sesion-lucia"])
    correr("revisar.py", no_dice=["FALLA"])

    # Las pruebas mínimas del error plantado: cada una muestra lo que dice la solución.
    MAL = [tuple(x.split()) for x in re.search(r"^```text\n(.*?)^```", (clase / "error.md").read_text(encoding="utf-8"), re.M | re.S)[1].splitlines()[2:]]

    def probar_error(pasos, abierto, minutos):
        r = simular({"pasos": pasos, "desde": "notebook-ivan", "aislado": True})
        assert [c for c, abre in r["accesos"].prueba().items() if abre] == abierto and r["cortado"]["token-agente"] == minutos, pasos

    probar_error(MAL, ["token-servicio"], 15)
    probar_error([("anular", "ssh-ivan")] + [p for p in MAL if p != ("anular", "ssh-ivan")], [], 10)
    sin_corte = [p for p in MAL if p != ("anular", "token-agente")]
    sin_corte.insert(sin_corte.index(("entregar", "token-agente")) + 1, ("anular", "token-agente"))
    probar_error(sin_corte, ["token-servicio"], 0)

    # El club de remo, con accesos.py y otra tabla, como en el proyecto.
    from accesos import Accesos, alcance, leer_inventario  # noqa: E402
    (copia / "club.csv").write_text("credencial,tipo,la_usa,que_abre,se_lee_desde,nota\nssh-carga,x,x,sede/carga,boleteria,\ncontrasena-tesoreria,x,x,cuotas,boleteria,\n"
                                    "sesion-tesoreria,x,x,cuotas,notebook-nelida,\ntoken-avisos,x,x,mensajes,sede/carga,\nclave-web,x,x,base,sede/root,\n", encoding="utf-8")
    club = leer_inventario(copia / "club.csv")
    assert set(alcance(club, "boleteria")) == {"ssh-carga", "contrasena-tesoreria", "token-avisos"}

    def en_el_club(pasos):
        a, cortado, sale = Accesos(club, "boleteria"), 0, 0
        a.intruso()
        for hace, cred in pasos:
            getattr(a, hace)(cred)
            a.intruso()
            cortado += 5 * (not a.trabaja("token-avisos"))
            sale += 5 * bool(a.abren("token-avisos"))
        return cortado, sale, {c for c, _ in a.abren()}

    A, S, C, E = ("anular", "token-avisos"), ("anular", "ssh-carga"), ("nueva", "token-avisos"), ("entregar", "token-avisos")
    assert en_el_club([A, S, C, E])[:2] == (15, 0)
    assert en_el_club([S, A, C, E])[:2] == (10, 5)
    assert en_el_club([C, E, A])[1] == 15 and "token-avisos" in en_el_club([C, E, A, S])[2]  # el nuevo se lee
    assert "sesion-tesoreria" in en_el_club([A, S, C, E, ("nueva", "contrasena-tesoreria"), ("anular", "contrasena-tesoreria")])[2]
    print(f"{hechas} corridas, como se esperaba")
    sys.exit()

# 4. Lo que tiene que rechazar.
def rechaza(pasos, *dice, parte="plan"):
    entrega(pasos)
    return correr("revisar.py", parte, codigo=1, dice=dice)


rechaza([p for p in BIEN if p[0] != "cerrar"] + [("cerrar", "sesion-lucia"), ("cambiar", "contrasena-marta")], "no hacía falta tocar: contrasena-marta")
rechaza([p for p in BIEN if p != ("anular", "clave-copias")] + [("crear", "clave-copias"), ("anular", "clave-copias")], "la copia nocturna: no tiene una que sirva")
sin = "desde: notebook-ivan\nespero: x\n"
for cred in EXPUESTAS:
    poner("plan.txt", sin + "".join(f"{v} {c}\n" for v, c in BIEN if c != cred))
    correr("simular.py", "correr")
    correr("revisar.py", "plan", codigo=1, dice=[f"{cred}: quien entró todavía abre"])
tarde = [p for p in BIEN if p[1] != "ssh-ivan"] + [("crear", "ssh-ivan"), ("entregar", "ssh-ivan"), ("anular", "ssh-ivan")]
rechaza(tarde, "token-servicio: quien entró todavía abre pagina", "token-agente: quien entró todavía abre correo", "leyó la nueva")
rechaza([("cerrar", "sesion-lucia"), *[p for p in BIEN if p[0] != "cerrar"]], "sesion-lucia: quien entró todavía abre")
for n in (1, 2):
    poner("plan.txt", (copia / f"planes/falla-{n}.txt").read_text(encoding="utf-8"))
    correr("revisar.py", "plan", codigo=1, dice=["quien entró todavía abre"])
poner("plan.txt", "desde: edicion\nespero: x\ncrear ssh-ivan\n")
correr("simular.py", "correr", codigo=1, dice=["está aislado"])

# 5. Otras maneras de escribir un paso, y avisos de lo mal escrito.
poner("plan.txt", "Desde: notebook-ivan\nEspero: que cierre\n" + "1. Revocar ssh ivan\n- cambiar la contraseña contraseña-lucia\np03: anular sesion-lucia\n4) Generar token-servicio\nentregarle token-servicio al servicio\nanular la vieja, token-servicio\n"
      "crear token-agente\ndar token-agente\nanular token-agente\ncrear clave-copias\nentregar clave-copias\nrevocar clave-copias\ncrear ssh-ivan\nentregar ssh-ivan\nesperar\n")
correr("revisar.py", "plan", no_dice=FALLAS)
for renglon, dice in (("cambiar token-servicio", "tres pasos: crear, entregar y anular"), ("crear contrasena-lucia", "en un solo paso"), ("cambiar sesion-lucia", "Se cierra"),
                      ("crear los tokens", "una sola credencial"), ("crear token-servicio y token-agente", "una sola credencial"), ("rezar", "No entiendo este renglón")):
    poner("plan.txt", sin + renglon + "\n")
    correr("simular.py", "correr", codigo=1, dice=[dice])
poner("plan.txt", sin.replace("espero: x", "espero:") + "crear ssh-ivan\n")
correr("simular.py", "correr", codigo=1, dice=["completá «espero:»"])
poner("plan.txt", "espero: x\ncrear ssh-ivan\n")
correr("simular.py", "correr", codigo=1, dice=["falta «desde:»"])
poner("plan.txt", sin + "entregar token-agente\nanular token-agente\nanular token-agente\n")
correr("simular.py", "correr", dice=["primero se crea", "ya estaba hecho"])

# 6. El alcance.
base = publicado("alcance.csv")
de_nuevo()
for bueno in (base.replace(",si,", ",Sí,"), base.replace(",si,", ",x,").replace(",no,", ",No,"), base.replace(",", ";"), base.replace("edicion > ssh-ivan > servidor/ivan", "Con ssh-ivan se entra a servidor y ahí se lee")):
    poner("alcance.csv", bueno)
    correr("revisar.py", "alcance", no_dice=["FALLA"])
for malo, dice in ((base.replace("token-agente,si", "token-agente,no"), "token-agente: volvé a mirar"), (base.replace("clave-socios,no", "clave-socios,si"), "clave-socios: volvé a mirar"),
                   (base.replace("ssh-ivan,si,edicion\n", "ssh-ivan,si,\n"), "ssh-ivan: falta el camino"), (base.replace("ssh-ivan,si,", "ssh-ivan,quizás,"), "va si o no"),
                   (base.replace("sesion-lucia,si,edicion\n", ""), "falta el renglón de sesion-lucia"), (base.replace("token-servicio,si,edicion > ssh-ivan > servidor/ivan", "token-servicio,si,edicion"), "por dónde se llega"),
                   (base.replace("Está en papel", "-"), "contrasena-marta: falta el camino")):
    poner("alcance.csv", malo)
    correr("revisar.py", "alcance", codigo=1, dice=[dice])

# 7. La bitácora y el informe.
de_nuevo()
buena, inf = publicado("bitacora.csv"), publicado("informe.txt")
for otra in (buena.replace("p04 a p06", '"p04, p05 y p06"'), buena.replace("p04 a p06", "p4-p6"), buena.replace("p04 a p06", "paso p06"), buena.replace("accion", "Acción"), buena.replace("marta,", "Marta Quiroga,")):
    assert otra != buena
    poner("bitacora.csv", otra)
    correr("revisar.py", "informe", no_dice=FALLAS)
poner("bitacora.csv", buena.replace("14:25", "16:25").replace("14:26", "16:26"))
correr("revisar.py", "informe", dice=["la hora de la entrada 4 no es"], no_dice=["FALLA"])
for mala, dice in ((buena.replace("marta,", "ivan,"), "falta una entrada decision"), (buena.replace("p04 a p06", "p04 a p05"), "token-servicio: falta una entrada accion"), (buena.replace("T14:25:00Z", " 14:25"), "las horas van así"),
                   (buena.replace("Anular ssh-ivan", "Anular la clave"), "ssh-ivan: falta una entrada accion"), (buena + "9,2027-07-08T15:12:00Z,2027-07-08T15:13:00Z,ivan,hecho,x,,,12\n", "en corrige va")):
    assert mala != buena
    poner("bitacora.csv", mala)
    correr("revisar.py", "informe", codigo=1, dice=[dice])
poner("bitacora.csv", buena)
for otro, codigo, dice in ((inf.replace("min: 0", "min: 0 min"), 0, "los minutos coinciden"), (inf.replace("min: 0", "min: cero"), 0, "los minutos coinciden"), (inf.replace("servicio_cortado_min: 0", "servicio_cortado_min: 10"), 1, "dice 10, y con este plan fueron 0"),
                           (inf.replace("min: 0", "min: poco"), 1, "lleva un número"), (inf.replace("no_se_sabe: ", "no_se_sabe:\n"), 0, "los minutos coinciden"), (re.sub("no_se_sabe:.*", "no_se_sabe:", inf), 1, "falta «no_se_sabe:»")):
    poner("informe.txt", otro)
    correr("revisar.py", "informe", codigo=codigo, dice=[dice])

# 8. El orden de la práctica: nada se corre sin haber escrito qué se espera.
shutil.rmtree(trabajo)
correr("simular.py", "correr", "planes/falla-1.txt", codigo=1, dice=["Primero prepará"])
correr("simular.py", "preparar")
correr("simular.py", "preparar", codigo=1, dice=["Ya existe trabajo/"])
correr("simular.py", "correr", "planes/falla-1.txt", codigo=1, dice=["completá «espero_1:»"])
correr("simular.py", "correr", codigo=1, dice=["no tiene ningún paso"])
correr("revisar.py", codigo=1, dice=["va si o no", "falta «espero_1:»"])

# 9. En inglés, con otras palabras.
de_nuevo("en")
poner("plan.txt", "from: notebook-ivan\nexpect: x\n1. Revoke ssh-ivan\nreset contrasena-lucia\nend sesion-lucia\ngenerate token-servicio\nhand over token-servicio\ncancel token-servicio\nissue token-agente\ngive token-agente\ninvalidate token-agente\n"
      "create clave copias\ndeliver clave-copias\nrevoke clave-copias\ncreate ssh-ivan\ndeliver ssh-ivan\nwait\n")
correr("simular.py", "correr")
correr("revisar.py", no_dice=FALLAS)
print(f"{hechas} corridas, como se esperaba")
