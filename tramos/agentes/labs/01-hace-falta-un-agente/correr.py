# Corre tu reglas.py y lo compara con lo que escribiste antes en tabla.txt.
# Uso: python3 correr.py            los doce pedidos
#      python3 correr.py formas     las otras formas de los ocho que quedaron
import sys

from comun import cargar_reglas, comparar, igualar, leer, leer_tabla


def doce(decidir, tabla):
    cuenta = {"bien": 0, "mal": 0, "nada": 0}
    aciertos = 0
    print(f"{'':6}{'esperado':32}{'contestó':32}{'previsto':10}observado")
    for pedido in leer("pedidos.json"):
        fila = tabla[pedido["id"]]
        contesto = igualar(decidir(pedido))
        observado = comparar(contesto, fila["esperado"])
        cuenta[observado] += 1
        previsto = fila["previsto"].lower()
        aciertos += previsto == observado
        print(f"{pedido['id']:6}{igualar(fila['esperado']):32}{contesto:32}{previsto or '?':10}{observado}")
    print(f"\nBien: {cuenta['bien']} · mal: {cuenta['mal']} · nada: {cuenta['nada']}")
    print(f"Predicciones acertadas: {aciertos} de 12")


def formas(decidir, tabla):
    for clave, lista in leer("formas.json").items():
        esperado = tabla[clave]["esperado"]
        print(f"{clave}  esperado: {igualar(esperado)}" if clave != "P-03" else f"{clave}  cada pedido es de otro equipo")
        for forma in lista:
            contesto = igualar(decidir({"id": clave, "de": "", **forma}))
            # En P-03 cada pedido es de otro equipo: no vale lo esperado para el primero.
            observado = "" if clave == "P-03" else comparar(contesto, esperado)
            print(f"  {observado:6}{contesto:32}{forma['texto']}")


if __name__ == "__main__":
    tabla = leer_tabla()
    vacios = [clave for clave, fila in tabla.items() if not fila["esperado"]]
    if vacios:
        sys.exit("Primero completá la columna esperado de " + ", ".join(vacios))
    if sys.argv[1:] == ["formas"]:
        formas(cargar_reglas(), tabla)
    elif len(sys.argv) == 1:
        doce(cargar_reglas(), tabla)
    else:
        sys.exit("Uso: python3 correr.py   o   python3 correr.py formas")
