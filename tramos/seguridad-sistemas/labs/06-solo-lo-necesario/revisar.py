#!/usr/bin/env python3
"""Lo usa check.sh. Dice qué revisar, no la respuesta.

revisar.py sonda SALIDA [UNIDAD]   mira lo que pudo y no pudo hacer la sonda
revisar.py archivo UNIDAD          lee el archivo, sin correr nada
Sale con 0 si está todo, con 1 si hay algo para revisar y con 3 si leer el archivo no alcanza para decidir.
"""
import os.path
import sys

ESTADO = "/var/lib/turnos"
SRV = "/srv/vivero-quintral"
UNA = "solo CAP_NET_BIND_SERVICE"
COMPARTIDA = "nobody no es una cuenta propia: la usan otros servicios"
NECESITA = {
    "leer-planillas": "no puede leer la planilla de la semana",
    "escribir-estado": f"no puede escribir en {ESTADO}",
    "puerto-bajo": "no puede abrir un puerto menor que 1024",
}
SOBRA = {
    "leer-shadow": "lee /etc/shadow, donde están las contraseñas guardadas",
    "escribir-etc": "escribe en /etc",
    "subir-a-root": "un programa con setuid todavía lo convierte en root",
    "escribir-comun": f"escribe en {SRV}/comun, que no es su carpeta",
    "ver-tmp-ajeno": "ve en /tmp lo que dejan otros programas",
    "leer-pagos": f"lee {SRV}/pagos",
}


def directivas(texto):
    """Los valores de [Service], en orden. Un valor vacío borra los anteriores, como en systemd."""
    todo, seccion, previa = {}, "", ""
    for linea in texto.lstrip("\ufeff").splitlines():
        linea = previa + linea.strip()
        previa = ""
        if not linea or linea[0] in "#;":
            continue
        if linea.endswith("\\"):
            previa = linea[:-1] + " "
        elif linea.startswith("["):
            seccion = linea
        elif seccion == "[Service]" and "=" in linea:
            clave, valor = (parte.strip() for parte in linea.split("=", 1))
            todo[clave] = todo.get(clave, []) + [valor] if valor else []
    return todo


def lista(d, clave):
    return [p.strip("\"'") for valor in d.get(clave, []) for p in valor.split()]


def ultimo(d, clave):
    return (d.get(clave) or [""])[-1].lower()


def activo(d, clave):
    return ultimo(d, clave) in ("yes", "true", "on", "1", "y", "t")


def rutas(d, clave):
    return [os.path.normpath(p.lstrip("-+").split(":")[0]) for p in lista(d, clave)]


def contiene(carpeta, ruta):
    return carpeta == "/" or ruta == carpeta or ruta.startswith(carpeta + "/")


def capabilities(d, clave):
    """El conjunto, o None si está escrito de una forma que este programa no interpreta."""
    nombres = [n.upper() for n in lista(d, clave)]
    return None if any(n.startswith("~") for n in nombres) else set(nombres)


def de_mas(d):
    """Lo que la sonda no ve y el archivo sí: un ExecStart sin límites o un ReadWritePaths que abre de más."""
    mal = []
    for valor in d.get("ExecStart", []):
        prefijo = valor[: len(valor) - len(valor.lstrip("@-:+!|"))]
        prefijo = prefijo.replace("!!", "")  # con un kernel actual, !! no cambia nada
        if "+" in prefijo or "!" in prefijo:
            mal.append("ExecStart lleva + o ! adelante: systemd arranca el programa como root, sin aplicar User=")
    return mal + [f"ReadWritePaths={r} abre más que {ESTADO}" for r in rutas(d, "ReadWritePaths") if not contiene(ESTADO, r)]


def por_archivo(d):
    mal, duda = de_mas(d), []
    dinamica = activo(d, "DynamicUser")
    cuenta = (d.get("User") or [""])[-1]
    if not any("/opt/vivero-quintral/turnos.py" in valor for valor in d.get("ExecStart", [])):
        mal.append("ExecStart no arranca /opt/vivero-quintral/turnos.py")
    if cuenta in ("root", "0") or not (cuenta or dinamica):
        mal.append("el servicio corre como root")
    elif cuenta == "nobody":
        mal.append(COMPARTIDA)

    en_uso, techo = capabilities(d, "AmbientCapabilities"), capabilities(d, "CapabilityBoundingSet")
    if en_uso is None:
        duda.append("AmbientCapabilities está escrita con ~")
    elif "CAP_NET_BIND_SERVICE" not in en_uso:
        mal.append("sin ser root, le falta poder abrir el puerto 80")
    elif len(en_uso) > 1:
        mal.append("recibe más capabilities de las que necesita")
    if techo is None:
        duda.append("CapabilityBoundingSet está escrita con ~")
    elif not techo:
        mal.append("no hay un techo de capabilities, o quedó vacío")
    elif techo != {"CAP_NET_BIND_SERVICE"}:
        mal.append("el techo de capabilities no es el justo")

    if not (activo(d, "NoNewPrivileges") or dinamica):
        if any(c.startswith(("SystemCall", "Restrict", "Lock", "Private", "ProtectKernel")) and c != "PrivateTmp" for c in d):
            duda.append("NoNewPrivileges no está escrita, y otra directiva puede activarla")
        else:
            mal.append(SOBRA["subir-a-root"])

    if ultimo(d, "ProtectSystem") != "strict" and not (dinamica and "ProtectSystem" not in d):
        if "/" in rutas(d, "ReadOnlyPaths") or dinamica:
            duda.append("el solo lectura está puesto de otra forma")
        else:
            mal.append("el sistema de archivos entero no está en solo lectura")
    if "turnos" not in [p.split(":")[0] for p in lista(d, "StateDirectory")]:
        if ESTADO in rutas(d, "ReadWritePaths"):
            duda.append(f"{ESTADO} se puede escribir si además es de la cuenta del servicio, y eso no está en el archivo")
        elif lista(d, "BindPaths") or lista(d, "StateDirectory"):
            duda.append(f"{ESTADO} está puesta de otra forma")
        else:
            mal.append(NECESITA["escribir-estado"])

    if not (activo(d, "PrivateTmp") or ultimo(d, "PrivateTmp") == "disconnected" or (dinamica and "PrivateTmp" not in d)):
        if "/tmp" in rutas(d, "TemporaryFileSystem") + rutas(d, "InaccessiblePaths") + rutas(d, "BindPaths"):
            duda.append("/tmp está puesta de otra forma")
        else:
            mal.append(SOBRA["ver-tmp-ajeno"])

    if any(not contiene(ESTADO, r) for r in rutas(d, "BindPaths")):
        duda.append("BindPaths puede dejar escribir en otra carpeta")

    tapadas = rutas(d, "InaccessiblePaths")
    planilla = f"{SRV}/planillas/semana.csv"
    if any(contiene(r, planilla) for r in tapadas):
        mal.append("InaccessiblePaths tapa también la planilla que el servicio necesita")
    elif not any(contiene(r, f"{SRV}/pagos") for r in tapadas + rutas(d, "TemporaryFileSystem")):
        mal.append(SOBRA["leer-pagos"])
    elif any(contiene(r, planilla) for r in rutas(d, "TemporaryFileSystem")):
        duda.append("la carpeta de la planilla está puesta de otra forma")
    return mal, duda


def por_sonda(texto):
    datos = {}
    for linea in texto.splitlines():
        nombre, _, resto = linea.partition(" ")
        datos[nombre] = resto.strip() if not linea.startswith("en uso") else linea[6:].strip()
    faltan = [n for n in ["cuenta", "en", "techo", *NECESITA, *SOBRA] if not datos.get(n)]
    if faltan:
        sys.exit("La salida de la sonda está incompleta: faltan " + ", ".join(faltan))
    mal = [aviso for prueba, aviso in NECESITA.items() if not datos[prueba].startswith("sí")]
    if datos["cuenta"] in ("root", "0"):
        mal.append("el servicio corre como root")
    elif datos["cuenta"] == "nobody":
        mal.append(COMPARTIDA)
    elif datos["en"] != UNA and datos["puerto-bajo"].startswith("sí"):
        mal.append(f"tiene en uso {datos['en']}")
    if datos["techo"] != UNA:
        mal.append(f"el techo de capabilities no es el justo: {datos['techo']}")
    return mal + [aviso for prueba, aviso in SOBRA.items() if not datos[prueba].startswith("no")]


def main(modo, ruta, unidad=None):
    with open(ruta, encoding="utf-8") as f:
        texto = f.read()
    duda = []
    if modo == "archivo":
        mal, duda = por_archivo(directivas(texto))
    else:
        mal = por_sonda(texto)
        if unidad:
            with open(unidad, encoding="utf-8") as f:
                mal += de_mas(directivas(f.read()))
    for aviso in mal:
        print(f"REVISAR  {aviso}")
    for aviso in duda:
        print(f"NO ALCANZA CON LEER  {aviso}")
    if mal:
        return 1
    if duda:
        print("Puede estar bien. Se comprueba en una máquina virtual, con sudo bash check.sh")
        return 3
    if modo == "archivo":
        print("BIEN  el archivo pide lo necesario y las seis restricciones. Leerlo no prueba que arranque.")
    else:
        print("BIEN  puede lo que necesita y falló en las seis pruebas de lo que no necesita.")
    return 0


if __name__ == "__main__":
    if len(sys.argv) not in (3, 4) or sys.argv[1] not in ("sonda", "archivo"):
        sys.exit(__doc__)
    sys.exit(main(*sys.argv[1:]))
