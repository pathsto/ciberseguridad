"""Comprueba cuentas.py de la parte 5 con cuentas inventadas. No usa la red ni guarda nada."""
import sys
from pathlib import Path

fallas = 0


def informar(bien, texto):
    global fallas
    fallas += not bien
    print("bien " if bien else "FALLA", texto, flush=True)


def probar(texto, prueba):
    """Corre una prueba. Si el programa se detiene, lo cuenta como falla y muestra el error."""
    try:
        informar(prueba(), texto)
    except Exception as error:
        informar(False, f"{texto}\n      se detuvo con {type(error).__name__}: {error}")


carpeta = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
for nombre in ("lenta.py", "cuentas.py"):
    if not (carpeta / nombre).is_file():
        sys.exit(f"No encuentro {carpeta / nombre}")
sys.path.insert(0, str(carpeta))

from lenta import COSTO_GUIA, COSTO_VIEJO, calcular  # noqa: E402
from cuentas import alta, ingresar  # noqa: E402

BUENA, OTRA = "horno de prueba 1", "horno de prueba 2"


def corresponde(registro, contrasena, costo):
    """El registro sale de esa contraseña, con ese costo y con el salt que tiene guardado."""
    salt = bytes.fromhex(registro["salt"])
    return registro["costo"] == costo and calcular(contrasena, salt, costo).hex() == registro["resultado"]


def tabla_con(costo):
    tabla = {}
    alta(tabla, "uno", BUENA, costo)
    alta(tabla, "dos", BUENA, costo)
    return tabla


def salts_distintos():
    t = tabla_con(COSTO_VIEJO)
    a, b = t["uno"], t["dos"]
    return a["salt"] != b["salt"] and a["resultado"] != b["resultado"] and len(bytes.fromhex(a["salt"])) >= 16


def sin_contrasena():
    registro = str(tabla_con(COSTO_VIEJO)["uno"])
    return BUENA not in registro and BUENA.encode().hex() not in registro


def errada_no_toca():
    t = tabla_con(COSTO_VIEJO)
    antes = dict(t["uno"])
    return ingresar(t, "uno", OTRA, COSTO_GUIA) is False and t["uno"] == antes


def correcta_sube():
    t = tabla_con(COSTO_VIEJO)
    antes = dict(t["uno"])
    entro = ingresar(t, "uno", BUENA, COSTO_GUIA)
    return entro is True and corresponde(t["uno"], BUENA, COSTO_GUIA) and t["uno"]["salt"] != antes["salt"]


def otra_cuenta_igual():
    t = tabla_con(COSTO_VIEJO)
    antes = dict(t["dos"])
    ingresar(t, "uno", BUENA, COSTO_GUIA)
    return t["dos"] == antes


def despues_de_subir():
    t = tabla_con(COSTO_VIEJO)
    ingresar(t, "uno", BUENA, COSTO_GUIA)
    antes = dict(t["uno"])
    return (ingresar(t, "uno", BUENA, COSTO_GUIA) is True
            and ingresar(t, "uno", OTRA, COSTO_GUIA) is False and t["uno"] == antes)


probar("alta: el registro sale de la contraseña, su salt y su costo",
       lambda: corresponde(tabla_con(COSTO_VIEJO)["uno"], BUENA, COSTO_VIEJO))
probar("alta: dos contraseñas iguales dejan salts y resultados distintos", salts_distintos)
probar("alta: la contraseña no queda escrita en el registro", sin_contrasena)
probar("ingreso: la correcta entra y una errada no",
       lambda: ingresar(tabla_con(COSTO_GUIA), "uno", BUENA, COSTO_GUIA) is True
       and ingresar(tabla_con(COSTO_GUIA), "uno", OTRA, COSTO_GUIA) is False)
probar("ingreso: una cuenta que no existe devuelve False",
       lambda: ingresar(tabla_con(COSTO_VIEJO), "tres", BUENA, COSTO_VIEJO) is False)
probar("subir: una errada no entra ni cambia el registro viejo", errada_no_toca)
probar("subir: la correcta entra y deja el registro con el costo nuevo y otro salt", correcta_sube)
probar("subir: el registro de otra cuenta queda igual", otra_cuenta_igual)
probar("subir: después entra la misma contraseña, no otra, y el registro ya no cambia", despues_de_subir)

if fallas:
    sys.exit(f"Quedan {fallas} comprobaciones por resolver.")
print("Todo bien. Esto no comprueba tus predicciones ni tus explicaciones.")
