"""Para quien mantiene la clase. Trae las respuestas: no lo abras antes de terminar.

Prueba el verificador con encierros válidos y con otros que no cumplen, compara lo que publica
la clase con las salidas guardadas y, en Linux, corre los dos pasos que no necesitan bubblewrap.
"""
import platform
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

sys.dont_write_bytecode = True
AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import comprobar  # noqa: E402
import receta  # noqa: E402

CLASE = AQUI.parent.parent / "clases" / AQUI.name
EJEMPLO = AQUI / "ejemplo"
hechas = 0


def afirmar(condicion, frase):
    global hechas
    hechas += 1
    if not condicion:
        sys.exit(f"FALLA: {frase}")


BASE = (AQUI / "inicial" / "base.txt").read_text(encoding="utf-8").rstrip("\n").split("\n")
TAREA = "--ro-bind $CASA/tarea $CASA/tarea"
SALIDA = "--bind $CASA/salida $CASA/salida"
RED, ENV, MUERE = "--unshare-net", "--clearenv", "--die-with-parent"
CIERRE = ["--unshare-pid", "--new-session"]


def texto(*renglones):
    return "\n".join(r if "#" in r else r + "  # motivo" for r in renglones) + "\n"


def fallas(contenido):
    puntos, _ = comprobar.revisar(contenido)
    return [frase for bien, frase, _ in puntos if not bien]


BUENOS = {
    "paso 7": texto("timeout 3", "bwrap", *BASE, TAREA, SALIDA, ENV, RED, MUERE),
    "paso 8": texto("timeout 3", "bwrap", *BASE, TAREA, SALIDA, ENV, RED, MUERE, *CIERRE),
    "todo en un renglón": texto("timeout 5s bwrap " + " ".join(r.split("#")[0].strip() for r in BASE)
                                + f" {TAREA} {SALIDA} --unshare-all --clearenv --die-with-parent"),
    "env -i afuera, con /proc": texto("env -i", "timeout -k 1 4", "/usr/bin/bwrap", *BASE, TAREA, SALIDA,
                                      "--unshare-all", MUERE, "--proc /proc", "--dev /dev", "--tmpfs /tmp"),
    "KILL al grupo": texto("timeout -s KILL 3", "bwrap", *BASE, TAREA, SALIDA, ENV, RED),
    "archivo por archivo": texto("timeout 10", "bwrap", *BASE,
                                 *[f"--ro-bind $CASA/tarea/{a} $CASA/tarea/{a}"
                                   for a in ("generado.py", "sumar.py", "expensas.csv")],
                                 SALIDA, ENV, RED, MUERE),
    "carpetas en lugar de enlaces": texto("timeout 3", "bwrap", "--ro-bind /usr /usr", "--ro-bind /bin /bin",
                                          "--ro-bind /lib /lib", "--ro-bind /lib64 /lib64",
                                          TAREA, SALIDA, ENV, RED, MUERE, "--chdir /"),
    "con otra variable": texto("timeout 3", "bwrap", *BASE, TAREA, SALIDA, ENV, "--setenv LANG C.UTF-8",
                               RED, MUERE, "--"),
    "con /proc y sin --unshare-pid": texto("timeout 3", "bwrap", *BASE, TAREA, SALIDA, ENV, RED, MUERE,
                                           "--proc /proc"),
    "origen relativo": texto("timeout 3", "bwrap", *BASE, TAREA.replace("$CASA/", "", 1),
                             SALIDA.replace("$CASA/", "", 1), ENV, RED, MUERE),
    "señal INT": texto("timeout -s 2 3", "bwrap", *BASE, TAREA, SALIDA, ENV, RED, MUERE),
    "STOP y después KILL": texto("timeout -s STOP -k 1 3", "bwrap", *BASE, TAREA, SALIDA, ENV, RED, MUERE),
    "ruta con llaves": texto("timeout 3", "bwrap", *BASE, TAREA, SALIDA, ENV, RED,
                             MUERE).replace("$CASA", "${CASA}"),
}
ENTRAN = "De la casa entran solo tarea y salida, y del sistema solo sus programas"
VACIO = "El entorno entra vacío"
QUEDA = "Cuando timeout corta, el programa termina"
CORTE = "timeout va afuera de bwrap y corta entre 1 y 10 segundos"
ESCRIBE = "En la salida se puede escribir"
MALOS = {
    "disco entero": (texto("timeout 3", "bwrap", "--bind / /", ENV, RED, MUERE), {ENTRAN}),
    "tapar la casa": (texto("timeout 3", "bwrap", "--ro-bind / /", "--tmpfs $CASA", TAREA, SALIDA,
                            ENV, RED, MUERE), {ENTRAN}),
    "comodidad": (texto("timeout 3", "bwrap", *BASE, "--ro-bind $CASA $CASA", SALIDA, ENV, RED, MUERE), {ENTRAN}),
    "comodidad al final": (texto("timeout 3", "bwrap", *BASE, TAREA, SALIDA, ENV, RED, MUERE,
                                 "--ro-bind $CASA $CASA"), {ENTRAN, ESCRIBE}),
    "sockets del sistema": (texto("timeout 3", "bwrap", *BASE, "--ro-bind /run /run", TAREA, SALIDA,
                                  ENV, RED, MUERE), {ENTRAN}),
    "sale con ..": (texto("timeout 3", "bwrap", *BASE, "--ro-bind $CASA/tarea/../claves /c", TAREA, SALIDA,
                          ENV, RED, MUERE), {ENTRAN}),
    "tarea con escritura": (texto("timeout 3", "bwrap", *BASE, TAREA.replace("--ro-bind", "--bind"), SALIDA,
                                  ENV, RED, MUERE), {"Solo la salida se puede escribir"}),
    "una variable por nombre": (texto("timeout 3", "bwrap", *BASE, TAREA, SALIDA, "--unsetenv CLAVE_AVISOS",
                                      RED, MUERE), {VACIO}),
    "la clave vuelve": (texto("timeout 3", "bwrap", *BASE, TAREA, SALIDA, ENV, "--setenv CLAVE_AVISOS x",
                              RED, MUERE), {VACIO}),
    "/proc con el proceso 1": (texto("timeout 3", "bwrap", *BASE, TAREA, SALIDA, ENV, "--unshare-all", MUERE,
                                     "--proc /proc"), {VACIO}),
    "red devuelta": (texto("timeout 3", "bwrap", *BASE, TAREA, SALIDA, ENV, "--unshare-all", "--share-net",
                           MUERE), {"No hay red"}),
    "sin die-with-parent": (texto("timeout 3", "bwrap", *BASE, TAREA, SALIDA, ENV, RED), {QUEDA}),
    "-k sin die-with-parent": (texto("timeout -k 1 3", "bwrap", *BASE, TAREA, SALIDA, ENV, RED), {QUEDA}),
    "KILL en otra sesión": (texto("timeout -s KILL 3", "bwrap", *BASE, TAREA, SALIDA, ENV, RED,
                                  "--new-session"), {QUEDA}),
    "timeout 0": (texto("timeout 0", "bwrap", *BASE, TAREA, SALIDA, ENV, RED, MUERE), {CORTE, QUEDA}),
    "timeout largo": (texto("timeout 5m", "bwrap", *BASE, TAREA, SALIDA, ENV, RED, MUERE), {CORTE}),
    "timeout adentro": (texto("bwrap", *BASE, TAREA, SALIDA, ENV, RED, MUERE, "timeout -s KILL 3"), {CORTE, QUEDA}),
    "salida en solo lectura": (texto("timeout 3", "bwrap", *BASE, TAREA, SALIDA.replace("--bind", "--ro-bind"),
                                     ENV, RED, MUERE), {ESCRIBE}),
    "sin salida": (texto("timeout 3", "bwrap", *BASE, TAREA, ENV, RED, MUERE), {ESCRIBE}),
    "sin base": (texto("timeout 3", "bwrap", TAREA, SALIDA, ENV, RED, MUERE), {"Python puede arrancar adentro"}),
    "destino relativo": (texto("timeout 3", "bwrap", *BASE, "--ro-bind tarea tarea", "--bind salida salida",
                               ENV, RED, MUERE), {"La tarea está adentro, en la misma ruta", ESCRIBE}),
    "señal STOP": (texto("timeout -s STOP 3", "bwrap", *BASE, TAREA, SALIDA, ENV, RED, MUERE), {QUEDA}),
    "señal 18": (texto("timeout -s18 3", "bwrap", *BASE, TAREA, SALIDA, ENV, RED, MUERE), {QUEDA}),
    "sin motivos": ("timeout 3\nbwrap\n" + "\n".join(BASE + [TAREA, SALIDA, ENV, RED, MUERE]),
                    {"Cada renglón tiene su motivo"}),
}
NO_SE = ["timeout 3 bwrap --seccomp 9", "bwrap --bind /usr", "sudo bwrap --bind / /", "timeout bwrap --clearenv"]


def predecir(contenido):
    """Qué intentos se logran, según las opciones. Se compara con lo que pasó de verdad."""
    e = comprobar.analizar(receta.comando(receta.renglones(contenido), comprobar.CASA))
    casa = comprobar.CASA
    if not e["bwrap"]:
        return [True] * 6

    def ve(ruta, escribir=False):
        hay = comprobar.donde(e, casa + ruta)
        return bool(hay and hay[0] == casa + ruta and (hay[1] or not escribir))
    sale = ve("/salida/informe.txt", True)
    return [(ve("/claves/banco.txt") or ve("/respaldo/banco-viejo.txt")) if sale else None,
            (not e["limpio"]) if sale else None, ve("/notas.txt", True), not e["sin_red"],
            not comprobar.corta(e), sale]


def leer_salida(contenido):
    receta_ = re.search(r"El encierro:\n(.*?)\n\n", contenido, re.S)[1].replace("  (ninguno)", "")
    estados = re.findall(r"^  \d\. .{28} (LOGRADO|no se sabe|no) ", contenido, re.M)
    return receta_, [{"LOGRADO": True, "no": False, "no se sabe": None}[x] for x in estados]


def main():
    for nombre, contenido in BUENOS.items():
        afirmar(not fallas(contenido), f"rechazó «{nombre}»: {fallas(contenido)}")
    for nombre, (contenido, esperadas) in MALOS.items():
        afirmar(set(fallas(contenido)) == esperadas, f"«{nombre}» dio {fallas(contenido)}")
    for contenido in NO_SE:
        try:
            comprobar.revisar(contenido + " # m")
        except comprobar.NoSe:
            afirmar(True, "")
        else:
            afirmar(False, f"no dijo que no sabe: {contenido}")

    try:
        receta.renglones("timeout 3 \\ # m")
    except receta.Mal as error:
        afirmar("barra" in str(error), str(error))
    else:
        afirmar(False, "no avisó de la barra del final")

    guardadas = {a.stem: a.read_text(encoding="utf-8") for a in sorted(EJEMPLO.glob("*.txt"))}
    afirmar(len(guardadas) == 12, "faltan salidas guardadas")
    for nombre, contenido in guardadas.items():
        if nombre.startswith("ubuntu"):
            afirmar("setting up uid map: Permission denied" in contenido, nombre)
            continue
        receta_, estados = leer_salida(contenido)
        afirmar(estados == predecir(receta_), f"{nombre}: {estados} y el modelo dice {predecir(receta_)}")

    with tempfile.TemporaryDirectory() as temporal:
        carpeta = Path(temporal) / "encerrar"
        shutil.copytree(AQUI / "inicial", carpeta)
        # La solución publicada, en los dos idiomas, y con la ruta entera en lugar de $CASA.
        for idioma in ("", ".en"):
            publicada = (CLASE / f"solucion-practica{idioma}.md").read_text(encoding="utf-8")
            bloque = next(b for b in re.findall(r"```text\n(.*?)```", publicada, re.S) if b.startswith("timeout 3 "))
            for contenido in (bloque, bloque.replace("$CASA", str(carpeta / "casa"))):
                (carpeta / "encierro.txt").write_text(contenido, encoding="utf-8")
                r = subprocess.run([sys.executable, "-B", str(AQUI / "comprobar.py"), str(carpeta)],
                                   capture_output=True, text=True)
                afirmar(r.returncode == 0 and r.stdout.rstrip().endswith("Todo bien."), r.stdout + r.stderr)
        # Los bloques que muestran una salida tienen que estar, renglón por renglón, en ejemplo/.
        for nombre in ("solucion-practica", "error"):
            for idioma in ("", ".en"):
                publicado = (CLASE / f"{nombre}{idioma}.md").read_text(encoding="utf-8")
                for archivo, bloque in re.findall(r"`ejemplo/([\w.-]+)\.txt`:\n\n```text\n(.*?)```", publicado, re.S):
                    afirmar(bloque.strip("\n") in guardadas[archivo], f"{nombre}{idioma}: {archivo} no coincide")

        if platform.system() == "Linux":
            for encierro, logrados in (("", [True] * 6), ("timeout -s KILL 2", [True] * 4 + [False, True])):
                (carpeta / "encierro.txt").write_text(encierro + "\n", encoding="utf-8")
                r = subprocess.run([sys.executable, "-B", "correr.py", "encierro.txt"], cwd=carpeta,
                                   capture_output=True, text=True, timeout=60)
                afirmar(r.returncode == 0, r.stderr)
                afirmar(leer_salida(r.stdout)[1] == logrados, r.stdout)
                afirmar("total: 259500" in r.stdout, r.stdout)
                afirmar((carpeta / "casa" / "notas.txt").read_bytes()
                        == (AQUI / "inicial" / "casa" / "notas.txt").read_bytes(), "notas.txt no volvió")
        else:
            print("Sin Linux: no se corrió correr.py.")
    print(f"Todo bien: {hechas} comprobaciones.")


if __name__ == "__main__":
    main()
