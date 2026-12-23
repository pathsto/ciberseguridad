#!/usr/bin/env python3
"""Lo usa check.sh. Dice qué revisar, no la respuesta.

revisar.py equipo           con root: mira las claves, la búsqueda y los pedidos de verdad
revisar.py archivo UNIDAD   lee el archivo, sin correr nada
Sale con 0 si está todo, con 1 si hay algo para revisar y con 3 si leer el archivo no alcanza para decidir.
"""
import fnmatch
import json
import re
import subprocess
import sys

CREDENCIAL = "clave-humedad"
VIAJA = {
    "argumentos": "en los argumentos del proceso",
    "entorno": "en el entorno del proceso",
    "unidad": "escrita en la unidad",
    "systemd": "en lo que systemd contesta sobre la unidad",
    "registro": "en el registro de turnos",
    "historial": "en el historial de Git",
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


def por_archivo(texto):
    d, mal, duda = directivas(texto), [], []
    programa = " ".join(d.get("ExecStart", []))
    if re.search(r"viv_[0-9a-f]+", texto):
        mal.append("la clave está escrita en el archivo, aunque sea en un comentario")
    if "/opt/vivero-quintral/turnos.py" not in programa:
        mal.append("ExecStart no arranca /opt/vivero-quintral/turnos.py")
    if re.search(r"--c(l(a(v(e)?)?)?)?\b", programa):
        mal.append("ExecStart todavía pasa la clave como argumento")
    if re.search(r"--d(e(t(a(l(l(e)?)?)?)?)?)?\b", programa):
        mal.append("con --detalle, turnos escribe la clave en el registro")
    if any("TURNOS_CLAVE" in valor for valor in d.get("Environment", [])):
        mal.append("la clave viaja en una variable de entorno")
    if d.get("EnvironmentFile"):
        duda.append("hay un EnvironmentFile, y este programa no lo abre: si adentro está la clave, viaja en el entorno")
    if (d.get("User") or [""])[-1] in ("", "root", "0") and (d.get("DynamicUser") or ["no"])[-1].lower() not in ("yes", "true", "on", "1"):
        mal.append("el servicio corre como root: se perdió la línea User=")

    cargadas = [v.strip("\"'").partition(":") for c in ("LoadCredential", "LoadCredentialEncrypted") for v in d.get(c, [])]
    propias = [ruta for nombre, _, ruta in cargadas if nombre == CREDENCIAL]
    if any(v.startswith(CREDENCIAL + ":") for v in d.get("SetCredential", [])):
        mal.append("SetCredential guarda la clave en la propia unidad, que lee cualquiera")
    elif propias:
        if any(ruta and not ruta.startswith("/") and ruta != CREDENCIAL for ruta in propias):
            duda.append("la ruta de la credencial no empieza con /: systemd la busca en otras carpetas")
    elif any(fnmatch.fnmatch(CREDENCIAL, v.partition(":")[0]) for valor in d.get("ImportCredential", []) for v in valor.split()):
        pass
    elif any(v.startswith(CREDENCIAL + ":") for v in d.get("SetCredentialEncrypted", [])):
        duda.append("la clave está cifrada adentro de la unidad: hay que ver si systemd la abre")
    elif d.get("ImportCredential") or cargadas:
        mal.append(f"ninguna credencial se llama {CREDENCIAL}, que es la que busca turnos.py")
    else:
        mal.append(f"systemd no le entrega ninguna credencial {CREDENCIAL}")
    return mal, duda


def por_tabla(tabla, claves, en_uso):
    """tabla: {lugar: {cuenta: [nombres]}}; en_uso: la última clave con la que pidió turnos."""
    vigentes = [n for n, dato in claves.items() if dato["estado"] == "vigente"]
    mal = []
    for lugar, fila in tabla.items():
        ven = sorted({c for c, nombres in fila.items() if set(nombres) & set(vigentes)})
        if lugar in VIAJA and ven:
            mal.append(f"una clave vigente está {VIAJA[lugar]}: la encuentra {', '.join(ven)}")
        elif lugar not in VIAJA and set(ven) - {"turnos", "root"}:
            mal.append(f"{lugar}: la puede leer {', '.join(sorted(set(ven) - {'turnos', 'root'}))}")
    if "k1" in vigentes:
        mal.append("k1 sigue vigente, y ya la vio quien leyó el registro o el repositorio")
    if len(vigentes) > 1:
        mal.append(f"hay más de una clave vigente: {', '.join(vigentes)}. Tiene que quedar solo la que usa turnos")
    if en_uso not in vigentes:
        mal.append("turnos no está usando una clave vigente")
    return mal


def pedir(direccion):
    p = subprocess.run(["curl", "-s", "--noproxy", "*", "--retry", "8", "--retry-connrefused", "--retry-delay", "1", "-w", "\n%{http_code}", direccion], text=True, capture_output=True)
    texto, _, codigo = p.stdout.rpartition("\n")
    return codigo, texto


def equipo():
    import buscar  # solo hace falta con root
    codigo, texto = pedir("http://127.0.0.1/")
    if codigo != "200" or "Humedad del suelo:" not in texto:
        return [f"turnos contesta {codigo}, sin la humedad. Mirá: sudo journalctl -u turnos -n 20 -o cat"]
    print("BIEN  turnos contesta con la planilla y la humedad.")
    subprocess.run(["journalctl", "--sync"], capture_output=True)
    registro = subprocess.run(["journalctl", "-u", "humedad", "-o", "cat", "--no-pager"], text=True, capture_output=True).stdout
    usadas = re.findall(r"^humedad: 200, clave (\w+)$", registro, re.M)
    with open(buscar.CLAVES, encoding="utf-8") as f:
        claves = json.load(f)
    mal = por_tabla(buscar.tabla(), claves, usadas[-1] if usadas else "")
    vieja = subprocess.run([sys.executable, "-B", "emisor.py", "probar", "/var/lib/vivero-10/clave-inicial"], text=True, capture_output=True)
    if vieja.stdout.startswith("401"):
        print("BIEN  un pedido con k1 recibe 401.")
    elif not any(aviso.startswith("k1") for aviso in mal):
        mal.append(f"al probar k1 pasó otra cosa: {(vieja.stdout + vieja.stderr).strip()}")
    return mal


def main(modo, ruta=None):
    if modo == "equipo":
        mal, duda = equipo(), []
    else:
        with open(ruta, encoding="utf-8") as f:
            mal, duda = por_archivo(f.read())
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
        print("BIEN  la unidad pide la credencial y no lleva la clave. Leerla no prueba quién puede abrir el archivo de la clave.")
    else:
        print("BIEN  la clave en uso la encuentran solo turnos y root, y es la única vigente.")
    return 0


if __name__ == "__main__":
    if sys.argv[1:] != ["equipo"] and not (len(sys.argv) == 3 and sys.argv[1] == "archivo"):
        sys.exit(__doc__)
    sys.exit(main(*sys.argv[1:]))
