"""Compara la tabla de quien estudia con las cuentas que hay. Solo lee.

La respuesta no está guardada: sale de la lista del vivero y del estado de las
cuentas en este momento. Si cambiás la máquina, cambia lo que tiene que decir la tabla.
"""
import datetime
import os
import sys
import unicodedata

COLUMNAS = ["cuenta", "responsable", "motivo", "situacion", "contrasena", "vencimiento", "prueba"]
# Cada valor, con otras formas de escribirlo que quieren decir lo mismo.
VALORES = {
    "situacion": {
        "bien": ["bien", "ok"],
        "sobra": ["sobra", "extra"],
        "falta": ["falta", "missing"],
        "sin responsable": ["sin responsable", "no owner", "nobody responsible"],
    },
    "contrasena": {
        "usable": ["usable", "p"],
        "bloqueada": ["bloqueada", "locked", "l"],
        "vacia": ["vacia", "empty", "np"],
        "-": ["-", "", "no aplica", "n/a"],
    },
    "vencimiento": {
        "no vence": ["no vence", "nunca", "never", "never expires"],
        "vence": ["vence", "expires"],
        "vencida": ["vencida", "expired"],
        "-": ["-", "", "no aplica", "n/a"],
    },
}
DONDE_MIRAR = {
    "situacion": "compará la lista del vivero, su última columna y getent passwd",
    "contrasena": "mirá la segunda columna de passwd -S",
    "vencimiento": "mirá «Account expires» en chage -l y comparala con la fecha de hoy",
}


def simple(texto):
    sin_acentos = unicodedata.normalize("NFD", texto.strip().lower().replace("_", " "))
    return " ".join("".join(c for c in sin_acentos if unicodedata.category(c) != "Mn").split())


def leer(ruta):
    with open(ruta, encoding="utf-8-sig") as archivo:
        return [linea.rstrip("\r\n") for linea in archivo if linea.strip()]


def filas_csv(ruta, columnas):
    filas = []
    for numero, linea in enumerate(leer(ruta), 1):
        # La última columna es texto libre: puede llevar punto y coma adentro.
        partes = [p.strip() for p in linea.split(";", len(columnas) - 1)]
        partes[-1] = partes[-1].strip("; ")
        if simple(partes[0]) == "cuenta":
            continue
        if len(partes) != len(columnas):
            raise ValueError(f"{ruta}, línea {numero}: tiene {len(partes)} columnas y van {len(columnas)}, "
                             "separadas por punto y coma")
        filas.append(dict(zip(columnas, partes)))
    return filas


def estado_contrasena(campo):
    if campo == "":
        return "vacia"
    return "bloqueada" if campo[0] in "!*" else "usable"


def estado_vencimiento(campo, hoy):
    if campo in ("", "-1"):
        return "no vence"
    dias = (hoy - datetime.date(1970, 1, 1)).days
    return "vencida" if dias >= int(campo) else "vence"


def esperado(lista, passwd, shadow, del_caso, hoy):
    """Lo que tiene que decir la tabla: {cuenta: {columna: valor}}."""
    existen = {linea.split(":")[0] for linea in passwd}
    sombra = {linea.split(":")[0]: linea.split(":") for linea in shadow}
    en_lista = {f["cuenta"]: f for f in lista}
    cuentas = list(en_lista) + [c for c in del_caso if c not in en_lista and c in existen]
    salida = {}
    for cuenta in cuentas:
        if cuenta == "prueba":
            continue
        fila = en_lista.get(cuenta)
        vigente = fila and (not fila["ultimo_dia"]
                            or hoy <= datetime.date.fromisoformat(fila["ultimo_dia"]))
        if cuenta not in existen:
            if vigente:
                salida[cuenta] = {"situacion": "falta", "contrasena": "-", "vencimiento": "-"}
            continue
        if not vigente:
            situacion = "sobra"
        elif not fila["responsable"]:
            situacion = "sin responsable"
        else:
            situacion = "bien"
        datos = sombra[cuenta]
        salida[cuenta] = {
            "situacion": situacion,
            "contrasena": estado_contrasena(datos[1]),
            "vencimiento": estado_vencimiento(datos[7], hoy),
        }
    return salida


def revisar(tabla, lista, passwd, shadow, del_caso, hoy):
    """Devuelve (problemas, avisos)."""
    problemas, avisos = [], []
    correcto = esperado(lista, passwd, shadow, del_caso, hoy)
    nombres = [f["cuenta"] for f in tabla]
    for repetida in sorted({n for n in nombres if nombres.count(n) > 1}):
        problemas.append(f"{repetida}: está más de una vez")
    en_lista = {f["cuenta"] for f in lista}
    faltan = [c for c in correcto if c not in nombres]
    for cuenta in faltan:
        if cuenta in en_lista:
            problemas.append(f"{cuenta}: está en la lista del vivero y no en tu tabla")
    ocultas = sum(c not in en_lista for c in faltan)
    if ocultas:
        problemas.append(f"hay {ocultas} cuenta(s) del caso en la máquina que no están ni en la lista ni en tu tabla: "
                         "compará getent passwd de antes y de después")
    fuera = 0
    for fila in tabla:
        cuenta = fila["cuenta"]
        if cuenta not in correcto:
            fuera += 1
            continue
        for columna, bien in correcto[cuenta].items():
            puesto = simple(fila[columna])
            conocidos = {forma: valor for valor, formas in VALORES[columna].items() for forma in formas}
            if puesto not in conocidos:
                opciones = ", ".join(VALORES[columna])
                problemas.append(f"{cuenta}, {columna}: «{fila[columna]}» no es uno de los valores ({opciones})")
            elif conocidos[puesto] != bien:
                problemas.append(f"{cuenta}, {columna}: «{fila[columna]}» no coincide; {DONDE_MIRAR[columna]}")
        responsable = fila["responsable"] not in ("", "-")
        situacion = correcto[cuenta]["situacion"]
        if situacion in ("bien", "falta") and not responsable:
            problemas.append(f"{cuenta}, responsable: falta el nombre")
        if situacion in ("bien", "falta") and fila["motivo"] in ("", "-"):
            problemas.append(f"{cuenta}, motivo: falta decir para qué existe")
        if situacion == "sin responsable" and responsable:
            problemas.append(f"{cuenta}, responsable: la lista no nombra a nadie; no lo completes por tu cuenta")
        if fila["prueba"] in ("", "-"):
            problemas.append(f"{cuenta}, prueba: falta el comando y lo que mostró")
    if fuera:
        avisos.append(f"{fuera} fila(s) de cuentas fuera del caso: no las comparo, revisalas vos")
    avisos.append("El responsable, el motivo y la prueba los miro solo por arriba: que estén escritos")
    return problemas, avisos


def main():
    if len(sys.argv) != 6:
        print("Este programa lo llama check.sh", file=sys.stderr)
        return 2
    ruta_tabla, ruta_lista, ruta_passwd, ruta_shadow, ruta_caso = sys.argv[1:]
    hoy = datetime.date.fromisoformat(os.environ.get("HOY") or datetime.datetime.now(datetime.timezone.utc).date().isoformat())
    try:
        tabla = filas_csv(ruta_tabla, COLUMNAS)
    except ValueError as error:
        print(error, file=sys.stderr)
        return 2
    lista = filas_csv(ruta_lista, ["cuenta", "responsable", "motivo", "ultimo_dia"])
    del_caso = [linea.split()[0] for linea in leer(ruta_caso)]
    problemas, avisos = revisar(tabla, lista, leer(ruta_passwd), leer(ruta_shadow), del_caso, hoy)
    for problema in problemas:
        print("REVISAR  " + problema)
    for aviso in avisos:
        print("aviso    " + aviso)
    if problemas:
        return 1
    print("BIEN     la tabla coincide con la lista y con el estado de las cuentas")
    return 0


if __name__ == "__main__":
    sys.exit(main())
