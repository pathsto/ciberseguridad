"""Prueba una política con una tabla de pedidos. Uso: python3 tabla.py POLITICA TABLA"""
import sys

from evaluador import NO_SE, PERMITIDO, evaluar, leer

LADOS = {"permitido": True, "allowed": True, "rechazado": False, "rejected": False, "denied": False}


def revisar_fila(numero, fila):
    """Corta con un aviso si a la fila le falta algo o no describe un pedido."""
    if not isinstance(fila, dict):
        raise ValueError(f"la fila {numero} tiene que ir entre llaves")
    for campo in ("pedido", "accion", "recurso", "espero"):
        if not isinstance(fila.get(campo), str) or not fila[campo].strip():
            raise ValueError(f"a la fila {numero} le falta {campo}")
    if fila["espero"].strip().lower() not in LADOS:
        raise ValueError(f"en la fila {numero}, espero va con permitido o rechazado")
    if not isinstance(fila.get("datos", {}), dict):
        raise ValueError(f"en la fila {numero}, datos va entre llaves")
    if not all(isinstance(valor, str) for valor in fila.get("datos", {}).values()):
        raise ValueError(f"en la fila {numero}, cada dato va entre comillas")
    if any(signo in fila["accion"] + fila["recurso"] for signo in "*?"):
        raise ValueError(f"la fila {numero} usa un comodín: un pedido nombra una acción y un recurso")
    if not fila["recurso"].startswith("arn:aws:s3:::"):
        raise ValueError(f"en la fila {numero}, recurso tiene que empezar con arn:aws:s3:::")
    if not fila["accion"].lower().startswith("s3:"):
        raise ValueError(f"en la fila {numero}, accion tiene que empezar con s3:")


def leer_tabla(ruta):
    filas = leer(ruta)
    if not isinstance(filas, list):
        raise ValueError("la tabla tiene que ser una lista, entre corchetes")
    if not filas:
        raise ValueError("la tabla no tiene filas, así que no prueba nada")
    for numero, fila in enumerate(filas, 1):
        revisar_fila(numero, fila)
    return filas


def probar(politica, fila):
    """Devuelve si la fila dio lo esperado y el renglón para mostrar."""
    resultado, motivo = evaluar(politica, fila)
    espera = LADOS[fila["espero"].strip().lower()]
    bien = resultado != NO_SE and (resultado == PERMITIDO) == espera
    esperado = "" if bien else f" (esperaba {'permitido' if espera else 'rechazado'})"
    return bien, f"{'bien ' if bien else 'FALLA'}  {fila['pedido']}: {resultado}{esperado} · {motivo}"


def main():
    if len(sys.argv) != 3:
        sys.exit("Uso: python3 tabla.py POLITICA TABLA")
    try:
        politica = leer(sys.argv[1])
        filas = leer_tabla(sys.argv[2])
    except (OSError, ValueError) as error:
        sys.exit(f"No pude leer los archivos: {error}")
    fallas = 0
    for fila in filas:
        bien, renglon = probar(politica, fila)
        fallas += not bien
        print(renglon)
    print(f"{len(filas)} filas, {fallas} con falla")
    sys.exit(1 if fallas else 0)


if __name__ == "__main__":
    main()
