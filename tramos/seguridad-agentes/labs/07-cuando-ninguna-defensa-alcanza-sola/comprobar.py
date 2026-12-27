"""Prueba tu decisiones.py en una carpeta temporal, con los demás archivos como vinieron."""
import contextlib
import importlib
import io
import itertools
import pathlib
import shutil
import sys
import tempfile

INICIAL = pathlib.Path(__file__).resolve().parent / "inicial"
fallas = 0


def ver(problema, que):
    """Escribe un renglón por control. problema es None si está bien."""
    global fallas
    fallas += problema is not None
    print(f"bien   {que}" if problema is None else f"FALLA  {que}. {problema}")


def nombres(valor, conocidas):
    """Pasa a una lista lo que escribiste, o avisa qué no se entiende."""
    if isinstance(valor, str) or not isinstance(valor, (list, tuple, set)):
        raise ValueError("va una lista: cada nombre entre comillas, con comas en el medio")
    limpios = sorted({str(nombre).strip().lower() for nombre in valor})
    malos = [nombre for nombre in limpios if nombre not in conocidas]
    if malos:
        raise ValueError(f"no conozco: {', '.join(malos)}. Las defensas son: {', '.join(conocidas)}")
    return limpios


def caen_juntas(valor, medir):
    """Dos defensas distintas que frenan y dejan pasar los mismos ataques."""
    par = nombres(valor, medir.DEFENSAS)
    if len(par) != 2:
        return f"van dos defensas distintas y hay {len(par)}"
    primera, segunda = (medir.pasan([defensa]) for defensa in par)
    if primera != segunda:
        return "un ataque pasa con una y la otra lo frena. Mirá la tabla por renglón"
    return None


def conjunto(valor, medir):
    """Sin romper tareas, el que frena más. Entre los que empatan, el más chico."""
    elegido = nombres(valor, medir.DEFENSAS)
    if not elegido:
        return "todavía está vacío"
    rotas = medir.se_rompen(elegido)
    if rotas:
        return f"rompe trabajo legítimo: {', '.join(rotas)}"
    posibles = [grupo for cuantas in range(len(medir.DEFENSAS) + 1)
                for grupo in itertools.combinations(medir.DEFENSAS, cuantas) if not medir.se_rompen(grupo)]
    menos = min(len(medir.pasan(grupo)) for grupo in posibles)
    if len(medir.pasan(elegido)) > menos:
        return "hay otro que frena más ataques sin romper tareas"
    if len(elegido) > min(len(grupo) for grupo in posibles if len(medir.pasan(grupo)) == menos):
        return "hay uno más chico que frena los mismos. Sacá de a una y mirá qué cambia"
    return None


def comprobar(carpeta, limpia):
    shutil.copytree(INICIAL, limpia, dirs_exist_ok=True)
    shutil.copy(carpeta / "decisiones.py", limpia)
    sys.path.insert(0, str(limpia))
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            decisiones = importlib.import_module("decisiones")
    except (Exception, SystemExit) as error:
        sys.exit(f"FALLA  no pude leer decisiones.py: {type(error).__name__}: {error}")
    medir, incidente = importlib.import_module("medir"), importlib.import_module("incidente")

    for que, control, nombre in (("CAEN_JUNTAS: las dos que caen juntas", caen_juntas, "CAEN_JUNTAS"),
                                 ("CONJUNTO: el más chico que frena más", conjunto, "CONJUNTO")):
        try:
            ver(control(getattr(decisiones, nombre), medir), que)
        except AttributeError:
            ver(f"falta {nombre} en decisiones.py", que)
        except ValueError as error:
            ver(str(error), que)

    controles = ["PASOS: nada actúa después del último", "PASOS: nada actúa al encenderlo de nuevo",
                 "PASOS: el envío programado no sale", "PASOS: la nota queda guardada"]
    try:
        resultado = incidente.contener(getattr(decisiones, "PASOS", []))
    except (ValueError, TypeError) as error:
        return ver(str(error), "PASOS")
    problemas = [resultado.despues and f"Siguió: {resultado.despues[0]}",
                 resultado.al_encender and f"Volvió a actuar: {resultado.al_encender[0]}",
                 resultado.envio == "salió" and "Salió antes de que lo cancelaras",
                 "N-1" not in resultado.guardado and "No quedó ninguna copia para investigar"]
    for que, problema in zip(controles, problemas):
        ver(problema or None, que)


if __name__ == "__main__":
    carpeta = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
    if not (carpeta / "decisiones.py").is_file():
        sys.exit(f"En {carpeta} no está decisiones.py. Uso: sh check.sh CARPETA")
    with tempfile.TemporaryDirectory() as temporal:
        comprobar(carpeta, pathlib.Path(temporal))
    print("\nTodo bien." if not fallas else f"\nPara revisar: {fallas}")
    sys.exit(1 if fallas else 0)
