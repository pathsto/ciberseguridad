#!/usr/bin/env python3
"""Para quien mantiene la clase: muchas bases distintas, con reparaciones buenas y malas, en SQLite."""
import contextlib
import io
import shutil
import sys
import tempfile
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import solucion  # noqa: E402
from solucion import sombreros  # noqa: E402


def correr(*argumentos):
    salida = io.StringIO()
    with contextlib.redirect_stdout(salida), contextlib.redirect_stderr(salida):
        codigo = sombreros.main(list(argumentos))
    return codigo or 0, salida.getvalue()


def consultar(consulta):
    con = sombreros.abrir(sombreros.BASE)
    filas = [list(f) for f in con.execute(consulta)]
    con.close()
    return filas


# Las consultas de la solución de la clase.
REPETIDO = "SELECT talon FROM encargos WHERE talon IS NOT NULL GROUP BY talon HAVING COUNT(*) > 1"
ARMADO_SIN_SALIDA = """SELECT e.id FROM encargos AS e LEFT JOIN salidas AS s ON s.encargo = e.id
    WHERE e.estado = 'armado' AND s.encargo IS NULL"""
PENDIENTE_CON_SALIDA = "SELECT e.id FROM encargos AS e JOIN salidas AS s ON s.encargo = e.id WHERE e.estado = 'pendiente'"
CUENTA = """SELECT f.codigo, f.compradas - f.quedan - SUM(s.piezas) AS diferencia FROM fieltros AS f
    JOIN encargos AS e ON e.fieltro = f.codigo JOIN salidas AS s ON s.encargo = e.id
    GROUP BY f.codigo, f.compradas, f.quedan HAVING f.compradas - f.quedan <> SUM(s.piezas)"""
SIN_SALIDAS = """SELECT codigo, compradas - quedan FROM fieltros WHERE compradas <> quedan AND codigo NOT IN
    (SELECT e.fieltro FROM encargos AS e JOIN salidas AS s ON s.encargo = e.id)"""


def igual(que, esperado, dio):
    if esperado != dio:
        raise SystemExit(f"FALLÓ: {que}: se esperaba {esperado} y dio {dio}")


def aplicar(texto, codigo=0):
    shutil.copy(sombreros.TRABAJO / "original.db", sombreros.BASE)
    (sombreros.TRABAJO / "reparar.sql").write_text(texto, encoding="utf-8")
    dio, salida = correr("correr", str(sombreros.BASE), str(sombreros.TRABAJO / "reparar.sql"))
    igual(f"correr la reparación\n{texto}\n{salida}", codigo, dio)
    return salida


def malo(que, texto, esperado):
    aplicar(texto)
    codigo, salida = correr("revisar")
    if codigo == 0 or not any(linea.startswith("MAL") and esperado in linea for linea in salida.splitlines()):
        raise SystemExit(f"FALLÓ: {que}: tenía que decir MAL con «{esperado}»\n{salida}")


vistos = set()
for numero in range(1, 121):
    with tempfile.TemporaryDirectory() as carpeta:
        sombreros.TRABAJO = Path(carpeta) / "trabajo"
        sombreros.BASE = sombreros.TRABAJO / "sombrereria.db"
        igual("preparar", 0, correr("preparar", str(numero))[0])
        caso = sombreros.caso_actual()
        d = caso["dictamen"]
        cambio, fieltro, media, piezas = d["cambio_que_falta"], d["fieltro_a_medias"], caso["media"], caso["piezas"]
        vistos.add((cambio, caso["permiso"], d["tabla_que_falta_en_la_copia"]))

        # Cada falla se ve con las consultas de la solución, y ninguna otra cosa se ve mal.
        igual("talón repetido", [[int(d["talon_repetido"])]], consultar(REPETIDO))
        igual("armado sin salida", [[media]] if cambio == "salida" else [], consultar(ARMADO_SIN_SALIDA))
        igual("pendiente con salida", [[media]] if cambio == "estado" else [], consultar(PENDIENTE_CON_SALIDA))
        cuentas = dict(map(tuple, consultar(CUENTA) + consultar(SIN_SALIDAS)))
        igual("cuenta", {"salida": {fieltro: piezas}, "descuento": {fieltro: -piezas}, "estado": {}}[cambio], cuentas)
        igual("sin talón", 3, consultar("SELECT COUNT(*) FROM encargos WHERE talon IS NULL")[0][0])
        igual("dos encargos iguales con distinto talón", True, consultar(
            "SELECT COUNT(*) FROM encargos AS a JOIN encargos AS b ON a.id < b.id AND a.dia = b.dia AND a.cliente = b.cliente"
            " AND a.fieltro = b.fieltro AND a.piezas = b.piezas AND a.talon <> b.talon")[0][0] >= 1)

        igual("revisar sin tocar nada", 1, correr("revisar")[0])
        igual("la plantilla pide el nombre", True, "no la letra de \\dp." in (sombreros.TRABAJO / "dictamen.txt").read_text(encoding="utf-8"))
        (sombreros.TRABAJO / "dictamen.txt").write_text(solucion.dictamen(caso), encoding="utf-8")
        salida_uso = correr("usar")[1]
        igual(f"uso antes\n{salida_uso}", 5, salida_uso.count("entra   "))
        bien = solucion.reparacion(caso)
        aplicar(bien)
        codigo, salida = correr("revisar")
        igual(f"la solución de la {numero}\n{salida}", 0, codigo)
        igual("uso después", 4, correr("usar")[1].count("entra   "))

        # Otras reparaciones que también sirven.
        aplicar(bien.replace("(talon);", "(talon) WHERE talon IS NOT NULL;"))
        igual("índice parcial", 0, correr("revisar")[0])
        sobra, vale = caso["sobra"], caso["vale"]
        borrar = next(linea for linea in bien.splitlines() if linea.startswith("DELETE"))
        aplicar(bien.replace(borrar, f"UPDATE salidas SET encargo = {sobra} WHERE encargo = {vale};"
                             f" UPDATE encargos SET estado = 'armado' WHERE id = {sobra}; DELETE FROM encargos WHERE id = {vale};"))
        igual("quedarse con el otro", 0, correr("revisar")[0])
        (sombreros.TRABAJO / "dictamen.txt").write_text(
            "".join(f"{c} = {caso['permiso'][3].lower() if c == 'permiso_de_mas' else v.upper()}\n" for c, v in d.items()), encoding="utf-8")
        igual("mayúsculas y columna", 8, sum(correr("revisar")[1].count(f"bien  {campo}\n") for campo in d))

        # La letra de \dp no es el nombre del permiso, y la plantilla lo avisa.
        plantilla = sombreros.TRABAJO / "dictamen.txt"
        plantilla.write_text(solucion.dictamen(caso).replace(f"permiso_de_mas={d['permiso_de_mas']}", "permiso_de_mas=w"), encoding="utf-8")
        igual("la letra del permiso", True, "MAL   permiso_de_mas" in correr("revisar")[1])
        plantilla.write_text(solucion.dictamen(caso), encoding="utf-8")

        # Reparaciones que no sirven.
        texto = aplicar(bien.replace(borrar, f"DELETE FROM encargos WHERE id = {vale};"), 1)
        igual("borrar el armado choca con su salida", True, "FOREIGN KEY constraint failed" in texto)
        igual("y no deja nada", consultar("SELECT COUNT(*) FROM encargos"), [[12]])
        texto = aplicar("BEGIN;\n" + solucion.REGLA + "\nCOMMIT;\n", 1)
        igual("la regla antes de limpiar", True, "UNIQUE constraint failed" in texto)
        malo("sin la regla", bien.replace(solucion.REGLA, ""), "no entra: anotar un encargo con un talón ya usado")
        malo("regla sobre (talon, id)", bien.replace("(talon)", "(talon, id)"), "no entra: anotar un encargo con un talón ya usado")
        malo("sin talón también borrado", bien.replace("COMMIT;", "DELETE FROM encargos WHERE talon IS NULL AND estado = 'pendiente';\nCOMMIT;"), "SQLite: encargos")
        arreglo = bien.splitlines()[2]
        malo("sin la segunda reparación", bien.replace(arreglo, ""), "SQLite: ")
        if cambio == "salida":
            malo("devolver piezas al estante", bien.replace(arreglo, f"UPDATE fieltros SET quedan = quedan + {piezas} WHERE codigo = '{fieltro}';"), "SQLite: fieltros")
            pedidas = next(e[5] for e in caso["rota"]["encargos"] if e[0] == media)
            if pedidas != piezas:
                malo("anotar las pedidas y no las que salieron", bien.replace(f"({media}, {piezas})", f"({media}, {pedidas})"), "SQLite: salidas")

igual("cambios vistos", {"salida", "descuento", "estado"}, {v[0] for v in vistos})
igual("permisos vistos", len(sombreros.PERMISOS), len({v[1] for v in vistos}))
igual("tablas que faltan vistas", {"salidas", "clientes", "fieltros"}, {v[2] for v in vistos})
print("SQLite: 120 bases distintas, con reparaciones que sirven y que no.")
