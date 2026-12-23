"""Revisa los casos, la regla y las pruebas. Sabe las respuestas: abrilo después de la parte 4."""
import json
import os
import random
import subprocess
import sys
import tempfile
from pathlib import Path

from apoyo import LAB, TRABAJO, Problema, agregar, avisos, base_vacia, leer_casos, leer_regla

REFERENCIA = """
SELECT e.id FROM eventos AS e
WHERE e.fuente = 'base' AND e.accion = 'exportar' AND e.objeto = 'socios' AND e.resultado = 'éxito'
  AND e.repite IS NULL
  AND e.actor IS NOT 'copias'
  AND EXISTS (SELECT 1 FROM eventos AS s
              WHERE s.fuente = 'ingresos' AND s.accion = 'sudo' AND s.resultado = 'éxito'
                AND s.equipo = e.equipo
                AND strftime('%s', e.hora) - strftime('%s', s.hora) BETWEEN 0 AND 600)
"""
SUDO = dict(id="S1", hora="14:00:00", fuente="ingresos", equipo="servidor", actor="irene",
            accion="sudo", resultado="éxito")
SALIDA = dict(id="E1", hora="14:05:00", fuente="base", equipo="servidor", actor="tomas",
              accion="exportar", objeto="socios", resultado="éxito")


def base(*eventos):
    con = base_vacia()
    for evento in eventos:
        agregar(con, **evento)
    return con


def segundos(hora):
    h, m, s = map(int, hora[11:19].split(":"))
    return h * 3600 + m * 60 + s


def cierre(fallas, bien):
    for falla in fallas:
        print("FALTA  " + falla)
    print(bien if not fallas else "Todavía no: revisá lo que dice FALTA.")
    return not fallas


def casos():
    lista = leer_casos()
    fallas, vistos = [], {}
    avisan = callan = borde = vacio = 0
    for caso in lista:
        evento = {k: caso[k] for k in ("hora", "equipo", "actor", "accion", "objeto", "resultado")}
        clave = tuple(evento.values())
        if clave in vistos:
            fallas.append(f"«{caso['nombre']}» es el mismo evento que «{vistos[clave]}»: cambiá uno")
            continue
        vistos[clave] = caso["nombre"]
        con = base(SUDO, dict(evento, id="E1", fuente="base"))
        debe = bool(avisos(con, REFERENCIA))
        if debe != caso["avisa"]:
            fallas.append(f"«{caso['nombre']}» dice {'sí' if caso['avisa'] else 'no'}, y con la hipótesis sale lo "
                          "contrario: releela con ese evento adelante")
        diferencia = segundos(caso["hora"]) - segundos("..........T14:00:00Z")
        avisan += caso["avisa"]
        callan += not caso["avisa"]
        borde += diferencia in (-1, 0, 600, 601)
        vacio += not caso["actor"]
        cambia = [diferencia < 0 or diferencia > 600, caso["equipo"] != "servidor", caso["actor"] == "copias",
                  caso["accion"] != "exportar", caso["objeto"] != "socios", caso["resultado"] != "éxito"]
        if not caso["avisa"] and sum(cambia) > 1:
            print(f"ojo    «{caso['nombre']}» cambia {sum(cambia)} cosas a la vez: si la regla calla, no vas a saber "
                  "por cuál. No es un error.")
    if len(vistos) < 8:
        fallas.append(f"van por lo menos 8 eventos distintos, y hasta ahora tenés {len(vistos)}")
    if avisan < 2:
        fallas.append("van por lo menos dos que tienen que avisar")
    if callan < 3:
        fallas.append("van por lo menos tres parecidos que no tienen que avisar")
    if not borde:
        fallas.append("va uno justo en el borde del plazo")
    if not vacio:
        fallas.append("va uno con el actor vacío: dos comas seguidas")
    return cierre(fallas, f"Los {len(vistos)} casos coinciden con la hipótesis.")


def situaciones():
    """Nombre y eventos de cada situación fija. La respuesta la da REFERENCIA."""
    def salida(**cambios):
        return dict(SALIDA, **cambios)

    def sudo(**cambios):
        return dict(SUDO, **cambios)

    yield "cinco minutos después", [SUDO, SALIDA]
    yield "600 segundos después", [SUDO, salida(hora="14:10:00")]
    yield "601 segundos después", [SUDO, salida(hora="14:10:01")]
    yield "en el mismo segundo", [SUDO, salida(hora="14:00:00")]
    yield "la exportación, antes que el sudo", [SUDO, salida(hora="13:58:00")]
    yield "cruza el cambio de hora", [sudo(hora="13:55:00"), salida(hora="14:03:00")]
    yield "actor vacío", [SUDO, salida(actor=None)]
    yield "actor copias", [SUDO, salida(actor="copias")]
    yield "sudo de copias y exporta otra cuenta", [sudo(actor="copias"), SALIDA]
    yield "sudo sin actor", [sudo(actor=None), SALIDA]
    yield "sudo en otro equipo", [sudo(equipo="pc-camion"), SALIDA]
    yield "los dos en otro equipo", [sudo(equipo="pc-camion"), salida(equipo="pc-camion")]
    yield "otra lista", [SUDO, salida(objeto="libros")]
    yield "otra acción", [SUDO, salida(accion="cambiar")]
    yield "exportación que falló", [SUDO, salida(resultado="fallo")]
    yield "exportación con resultado desconocido", [SUDO, salida(resultado="desconocido")]
    yield "sudo que falló", [sudo(resultado="fallo"), SALIDA]
    yield "un ingreso en lugar de sudo", [sudo(accion="ingreso"), SALIDA]
    yield "sin ningún sudo", [SALIDA]
    yield "línea repetida", [SUDO, SALIDA, salida(id="E2", hora_llegada="15:00:00", repite="E1")]
    yield "dos exportaciones distintas", [SUDO, SALIDA, salida(id="E2", hora="14:06:00")]
    yield "dos sudo antes de una exportación", [SUDO, sudo(id="S2", hora="14:02:00"), SALIDA]


def al_azar(azar):
    """Un rato inventado, con muchos valores cerca de los bordes."""
    eventos = []
    for n in range(azar.randint(1, 4)):
        t = 14 * 3600 + azar.choice((0, 0, 1, 300, 900))
        eventos.append(dict(SUDO, id=f"S{n}", hora=reloj(t), equipo=azar.choice(("servidor", "servidor", "pc-camion")),
                            actor=azar.choice(("irene", "copias", "mostrador", None)),
                            accion=azar.choice(("sudo", "sudo", "sudo", "ingreso")),
                            resultado=azar.choice(("éxito", "éxito", "éxito", "fallo", "desconocido"))))
    for n in range(azar.randint(1, 5)):
        t = 14 * 3600 + azar.choice((-1, 0, 1, 299, 300, 599, 600, 601, 899, 900, 901, 1500, 1501))
        evento = dict(SALIDA, id=f"E{n}", hora=reloj(t), equipo=azar.choice(("servidor", "servidor", "pc-camion")),
                      actor=azar.choice(("tomas", "copias", "asistente-catalogo", None)),
                      objeto=azar.choice(("socios", "socios", "socios", "libros")),
                      resultado=azar.choice(("éxito", "éxito", "éxito", "fallo", "desconocido")))
        eventos.append(evento)
        if azar.random() < 0.3:
            eventos.append(dict(evento, id=f"R{n}", hora_llegada=reloj(t + 1800), repite=evento["id"]))
    return eventos


def reloj(t):
    return f"{t // 3600:02}:{t // 60 % 60:02}:{t % 60:02}"


def diferencia(sql, eventos):
    con = base(*eventos)
    sale, debe = avisos(con, sql), avisos(con, REFERENCIA)
    con.close()
    if sale == debe:
        return None
    if set(debe) - set(sale):
        return "tenía que avisar y calló"
    if set(sale) - set(debe):
        return "avisó y no tenía que avisar"
    return "avisó más de una vez por la misma exportación"


def regla(sql=None):
    sql = sql or leer_regla()
    if any("____" in renglon.split("--")[0] for renglon in sql.splitlines()):
        raise Problema("a trabajo/regla.sql le quedan ____ por completar")
    fallas = []
    for nombre, eventos in situaciones():
        que = diferencia(sql, eventos)
        if que:
            fallas.append(f"«{nombre}»: {que}")
    azar = random.Random(6)
    for _ in range(0 if fallas else 400):
        eventos = al_azar(azar)
        que = diferencia(sql, eventos)
        if que:
            detalle = "; ".join(" ".join(str(e.get(c) or "-") for c in
                                         ("id", "hora", "equipo", "actor", "accion", "objeto", "resultado", "repite"))
                                for e in eventos)
            fallas.append(f"en una mezcla de eventos, {que}: {detalle}")
            break
    return cierre(fallas, "La regla cumple la hipótesis en todas las situaciones probadas.")


CORREDOR = """
import json, os, sys, unittest
sys.path.insert(0, ".")
def corto(caso, texto):
    nombre = "caso «%s»" % caso._message if hasattr(caso, "_message") else str(caso.id()).split(".")[-1]
    return [nombre, texto.strip().splitlines()[-1]]
salida = []
for regla in sys.argv[1:]:
    os.environ["REGLA"] = regla
    r = unittest.TestResult()
    unittest.defaultTestLoader.loadTestsFromName("test_regla").run(r)
    salida.append({"corridas": r.testsRun, "malas": [corto(*x) for x in r.errors + r.failures]})
print(json.dumps(salida))
"""


def correr_pruebas(*reglas):
    """Corre trabajo/test_regla.py en un proceso aparte, una vez con cada regla."""
    if not (TRABAJO / "test_regla.py").exists():
        raise Problema("no encuentro trabajo/test_regla.py")
    entorno = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", PYTHONIOENCODING="utf-8")
    try:
        proceso = subprocess.run([sys.executable, "-c", CORREDOR, *map(str, reglas)], cwd=TRABAJO, env=entorno, timeout=60,
                                 stdout=subprocess.PIPE, stderr=subprocess.PIPE, encoding="utf-8")
    except subprocess.TimeoutExpired:
        raise Problema("tus pruebas tardaron más de un minuto: buscá un bucle que no termina") from None
    try:
        return json.loads(proceso.stdout.splitlines()[-1])
    except (IndexError, ValueError):
        ultimo = (proceso.stderr.strip().splitlines() or ["no dijo nada"])[-1]
        raise Problema(f"no pude correr trabajo/test_regla.py: {ultimo}") from None


def rotas():
    versiones = sorted((LAB / "rotas").glob("*.sql"))
    with tempfile.TemporaryDirectory() as carpeta:
        sana, repite = Path(carpeta, "sana.sql"), Path(carpeta, "repite.sql")
        sana.write_text(REFERENCIA, encoding="utf-8")
        repite.write_text(REFERENCIA.replace("AND e.repite IS NULL", ""), encoding="utf-8")
        con_sana, *con_rotas, con_repite = correr_pruebas(sana, *versiones, repite)
    if not con_sana["corridas"]:
        raise Problema("test_regla.py no tiene ninguna prueba: el nombre tiene que empezar con test_")
    if con_sana["malas"]:
        print("Tus pruebas fallan con una regla que cumple la hipótesis. Corregí primero la prueba:")
        return cierre([f"{nombre}: {texto}" for nombre, texto in con_sana["malas"]], "")
    print(f"bien   una regla que cumple la hipótesis pasa tus pruebas (métodos test_: {con_sana['corridas']})")
    fallas = []
    for archivo, resultado in zip(versiones, con_rotas):
        if resultado["malas"]:
            print(f"bien   {archivo.stem} falla en: {', '.join(dict.fromkeys(m[0] for m in resultado['malas']))}")
        else:
            fallas.append(f"{archivo.stem} pasa todas tus pruebas: abrila, buscá qué cambia y agregá un caso")
    if con_repite["malas"]:
        print("bien   una regla que cuenta las líneas repetidas falla en tu prueba")
    else:
        fallas.append("una regla que cuenta las líneas repetidas pasa todas tus pruebas: falta test_repetida")
    return cierre(fallas, "Tus pruebas descubren las cuatro versiones rotas y la de la línea repetida.")


def main(que):
    if not TRABAJO.is_dir():
        raise Problema("No hay trabajo/. Empezá con: bash preparar.sh")
    partes = {"casos": casos, "regla": regla, "rotas": rotas}
    bien = True
    for nombre in partes if que == "todo" else [que]:
        print(f"== {nombre}")
        try:
            bien = partes[nombre]() and bien
        except Problema as error:
            print(f"FALTA  {error}")
            bien = False
    return 0 if bien else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
