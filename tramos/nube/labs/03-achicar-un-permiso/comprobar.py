"""Prueba tus políticas y tus tablas contra lo que dicen las dos fichas. No cambia ningún archivo."""
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent / "inicial"))
from evaluador import NO_SE, PERMITIDO, evaluar, leer  # noqa: E402
from tabla import LADOS, leer_tabla, probar  # noqa: E402

INTERNO, CATALOGO = "arn:aws:s3:::red-calafate-interno", "arn:aws:s3:::red-calafate-catalogo"
COPIAS = INTERNO + "/copias/"
DOCUMENTO = INTERNO + "/copias-documentos/socia-0412.pdf"
PRESTAMOS = INTERNO + "/prestamos/2026-11.csv"
PUBLICADO = CATALOGO + "/publicado/"
PRUEBAS = CATALOGO + "/publicado-pruebas/fichas.json"
NOCHES = ("2026-12-01", "2027-01-04", "2028-02-29")
fallas = 0


def ver(bien, que, ayuda=""):
    """Escribe un renglón por control."""
    global fallas
    fallas += not bien
    print(f"bien   {que}" if bien else f"FALLA  {que}. {ayuda}")
    return bien


def pedir(accion, recurso, prefijo=None):
    datos = {} if prefijo is None else {"s3:prefix": prefijo}
    return {"accion": accion, "recurso": recurso, "datos": datos}


def politica(regla_objetos, regla_lista=None):
    return {"Statement": [regla for regla in (regla_objetos, regla_lista) if regla]}


def permitir(accion, recurso, condicion=None):
    regla = {"Effect": "Allow", "Action": accion, "Resource": recurso}
    return {**regla, "Condition": {"StringLike": {"s3:prefix": condicion}}} if condicion else regla


# Lo que dice cada ficha: True, tiene que poder; False, no; None, la ficha no lo decide.
def ficha_copias(pedido):
    accion, recurso = pedido["accion"].lower(), pedido["recurso"]
    if accion in ("s3:putobject", "s3:getobject") and recurso.startswith(COPIAS):
        return True if re.fullmatch(r"base-\d{4}-\d\d-\d\d\.dump", recurso[len(COPIAS):]) else None
    if accion == "s3:listbucket" and recurso == INTERNO:
        prefijo = {clave.lower(): valor for clave, valor in pedido.get("datos", {}).items()}.get("s3:prefix", "")
        return True if prefijo == "copias/" else None if prefijo.startswith("copias/") else False
    return False


def ficha_asistente(pedido):
    nombre = pedido["recurso"][len(PUBLICADO):]
    return pedido["accion"].lower() == "s3:getobject" and pedido["recurso"].startswith(PUBLICADO) and bool(nombre)


OBJETOS = permitir(["s3:PutObject", "s3:GetObject"], COPIAS + "*")
LISTA = permitir("s3:ListBucket", INTERNO, "copias/")
CASOS = {
    "copias": {
        "ficha": ficha_copias, "acciones": {"s3:putobject", "s3:getobject", "s3:listbucket"},
        "puede": [
            ("guarda la copia de cualquier noche", [pedir("s3:PutObject", f"{COPIAS}base-{dia}.dump") for dia in NOCHES],
             "Mirá C1, si tu Resource sirve también para otro año y que la condición esté solo en la regla de la lista"),
            ("confirma que la copia quedó", [pedir("s3:ListBucket", INTERNO, "copias/")],
             "Mirá C2. ListBucket va sobre el depósito, sin nada después del nombre, y con el prefijo copias/"),
            ("baja una copia para restaurar", [pedir("s3:GetObject", f"{COPIAS}base-{dia}.dump") for dia in NOCHES],
             "Mirá C3: que no figure en el registro no quiere decir que la tarea no lo pida"),
        ],
        "no_puede": [
            ("no borra copias", [pedir("s3:DeleteObject", f"{COPIAS}base-{dia}.dump") for dia in NOCHES], "Mirá C4"),
            ("no cambia permisos ni borra el depósito", [
                pedir("s3:PutObjectAcl", COPIAS + "base-2026-12-01.dump"), pedir("s3:PutBucketPolicy", INTERNO),
                pedir("s3:DeleteBucket", INTERNO), pedir("s3:GetObjectAcl", COPIAS + "base-2026-12-01.dump")],
             "Dejá solo las acciones que nombra la ficha"),
            ("no toca copias-documentos/", [pedir(accion, DOCUMENTO) for accion in ("s3:GetObject", "s3:PutObject")],
             "Empieza igual que copias/. Mirá qué hay justo antes de tu comodín"),
            ("no toca los préstamos ni el catálogo", [
                pedir(accion, recurso) for accion in ("s3:GetObject", "s3:PutObject") for recurso in (
                    PRESTAMOS, INTERNO + "/prestamos/copias/base-2026-12-01.dump", PUBLICADO + "libros.json", PRUEBAS)],
             "Mirá hasta dónde llega tu Resource"),
            ("no lista nada fuera de copias/", [pedir("s3:ListBucket", INTERNO, prefijo) for prefijo in (
                None, "", "copias", "copias-documentos/", "prestamos/")] + [pedir("s3:ListBucket", CATALOGO, "copias/")],
             "La condición tiene que dejar afuera el pedido sin prefijo y los otros prefijos, también copias sin la barra"),
        ],
        "aberturas": [
            ("todo el almacenamiento, como antes", politica(permitir("s3:*", "arn:aws:s3:::*")),
             "Con la política anterior tu tabla da todo bien: le faltan filas que se tengan que rechazar"),
            ("cualquier acción sobre copias/", politica(permitir("s3:*", COPIAS + "*"), LISTA),
             "Falta una fila con una acción que no va sobre una copia, como borrarla"),
            ("las mismas acciones en todos lados", politica(permitir(["s3:PutObject", "s3:GetObject"], "arn:aws:s3:::*"), LISTA),
             "Falta una fila que lea o guarde un archivo fuera de copias/"),
            ("copias* sin la barra", politica(permitir(["s3:PutObject", "s3:GetObject"], INTERNO + "/copias*"), LISTA),
             "Falta una fila que lea o guarde un archivo de copias-documentos/"),
            ("la lista sin condición", politica(OBJETOS, permitir("s3:ListBucket", INTERNO)),
             "Falta una fila que pida la lista sin prefijo, o con otro"),
        ],
        "faltantes": [
            ("sin permiso para guardar", politica(permitir("s3:GetObject", COPIAS + "*"), LISTA), "Falta la fila de C1"),
            ("sin permiso para listar", politica(OBJETOS), "Falta la fila de C2, con su prefijo en datos"),
            ("sin permiso para restaurar", politica(permitir("s3:PutObject", COPIAS + "*"), LISTA), "Falta la fila de C3"),
        ],
    },
    "asistente": {
        "ficha": ficha_asistente, "acciones": {"s3:getobject"},
        "puede": [
            ("lee lo publicado, también un archivo nuevo", [
                pedir("s3:GetObject", PUBLICADO + nombre) for nombre in ("libros.json", "horarios.json", "talleres.json")],
             "Mirá A1: se van a sumar archivos"),
        ],
        "no_puede": [
            ("no lee préstamos, copias ni documentos", [pedir("s3:GetObject", recurso) for recurso in (
                PRESTAMOS, COPIAS + "base-2026-12-01.dump", DOCUMENTO)], "Mirá A3 y tu Resource"),
            ("no lee publicado-pruebas/", [pedir("s3:GetObject", PRUEBAS)], "Mirá qué hay justo antes de tu comodín"),
            ("no escribe, no borra y no lista", [
                pedir("s3:PutObject", PUBLICADO + "libros.json"), pedir("s3:DeleteObject", PUBLICADO + "libros.json"),
                pedir("s3:PutObjectAcl", PUBLICADO + "libros.json"), pedir("s3:GetObjectAcl", PUBLICADO + "libros.json"),
                pedir("s3:ListBucket", CATALOGO), pedir("s3:ListBucket", CATALOGO, "publicado/"), pedir("s3:ListBucket", INTERNO)],
             "Mirá A2 y A3, y si alguna acción tiene un comodín"),
        ],
        "aberturas": [
            ("leer y listar todo, como antes", politica(permitir(["s3:Get*", "s3:List*"], "*")),
             "Con la política anterior tu tabla da todo bien: le faltan filas que se tengan que rechazar"),
            ("cualquier acción sobre publicado/", politica(permitir("s3:*", PUBLICADO + "*")),
             "Falta una fila que escriba o borre en publicado/"),
            ("leer todo el almacenamiento", politica(permitir("s3:GetObject", "arn:aws:s3:::*")),
             "Falta una fila que lea algo fuera de publicado/, como los préstamos"),
            ("publicado* sin la barra", politica(permitir("s3:GetObject", CATALOGO + "/publicado*")),
             "Falta una fila que lea un archivo de publicado-pruebas/"),
        ],
        "faltantes": [("sin permiso para leer", politica(None), "Falta la fila de A1")],
    },
}


def mirar_politica(caso, propia):
    """Prueba la política con pedidos que no están en tu tabla."""
    print("  La política")
    if evaluar(propia, pedir("s3:GetObject", PRESTAMOS))[0] == NO_SE:
        return ver(False, "se puede evaluar", evaluar(propia, pedir("s3:GetObject", PRESTAMOS))[1])
    reglas = propia["Statement"]
    dadas = {accion for regla in ([reglas] if isinstance(reglas, dict) else reglas) if regla["Effect"] == "Allow"
             for accion in ([regla["Action"]] if isinstance(regla["Action"], str) else regla["Action"])}
    ver(dadas and not any(signo in accion for accion in dadas for signo in "*?"), "permite acciones con nombre, sin comodines",
        "La consigna pide nombrar cada acción que se permite")
    for que, pedidos, ayuda in caso["puede"]:
        ver(all(evaluar(propia, pedido)[0] == PERMITIDO for pedido in pedidos), que, ayuda)
    for que, pedidos, ayuda in caso["no_puede"]:
        ver(not any(evaluar(propia, pedido)[0] == PERMITIDO for pedido in pedidos), que, ayuda)
    lugares = (INTERNO, CATALOGO, COPIAS + "base-2026-12-01.dump", PRESTAMOS, PUBLICADO + "libros.json")
    otras = sorted(accion for accion in dadas if accion.lower() not in caso["acciones"] and "*" not in accion and any(
        evaluar(propia, pedir(accion, lugar, prefijo))[0] == PERMITIDO for lugar in lugares for prefijo in (None, "copias/")))
    ver(not otras, "no permite otras acciones", f"La ficha no pide {', '.join(otras)}")


def mirar_tabla(caso, propia, filas):
    """Compara cada fila con la ficha y prueba si la tabla nota las políticas mal hechas."""
    print("  La tabla")
    contra = [fila["pedido"] for fila in filas
              if caso["ficha"](fila) not in (None, LADOS[fila["espero"].strip().lower()])]
    ver(not contra, "cada fila espera lo que dice la ficha", f"Releé la ficha para: {'; '.join(contra)}")
    distintas = [fila["pedido"] for fila in filas if not probar(propia, fila)[0]]
    ver(not distintas, "tu política cumple tu tabla", f"No da lo esperado en: {'; '.join(distintas)}")
    for espera, titulo in ((False, "aberturas"), (True, "faltantes")):
        for que, mala, ayuda in caso[titulo]:
            nota = any(caso["ficha"](fila) is espera and LADOS[fila["espero"].strip().lower()] is espera
                       and not probar(mala, fila)[0] for fila in filas)
            ver(nota, f"se da cuenta de: {que}", ayuda)


def main():
    if len(sys.argv) not in (2, 3) or (len(sys.argv) == 3 and sys.argv[2] not in CASOS):
        sys.exit("Uso: sh check.sh CARPETA [copias o asistente]")
    carpeta = pathlib.Path(sys.argv[1])
    for nombre in sys.argv[2:] or CASOS:
        print(f"«{nombre}»")
        try:
            propia, filas = leer(carpeta / f"{nombre}.json"), leer_tabla(carpeta / f"tabla-{nombre}.json")
        except (OSError, ValueError) as error:
            ver(False, "se pueden leer los dos archivos", str(error))
            continue
        mirar_politica(CASOS[nombre], propia)
        mirar_tabla(CASOS[nombre], propia, filas)
    print("Todo bien." if not fallas else f"Para revisar: {fallas}.")
    sys.exit(1 if fallas else 0)


if __name__ == "__main__":
    main()
