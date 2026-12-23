# Revisa tu tabla y tu programa. No dice la respuesta: dice qué volver a mirar.
# Uso: python3 check.py esperados     solo la columna esperado
#      python3 check.py               todo
import sys

from comun import cargar_reglas, huella, igualar, leer, leer_tabla, sin_acentos

OTRAS = {"regla": "reglas", "una regla": "reglas", "una llamada": "modelo", "llamada": "modelo",
         "una llamada al modelo": "modelo", "llamada al modelo": "modelo", "un modelo": "modelo",
         "un agente": "agente", "una persona": "persona"}


def main():
    huellas = leer("huellas.json")
    tabla = leer_tabla()
    pedidos = leer("pedidos.json")
    formas = leer("formas.json")
    revisar = []

    def es(donde, valor):
        return huellas[donde] == huella(donde, valor)

    for clave in (p["id"] for p in pedidos):
        if not es(f"{clave}/esperado", igualar(tabla[clave]["esperado"])):
            revisar.append(f"{clave}, esperado: volvé al pedido, al catálogo y a las normas del caso")

    if sys.argv[1:] != ["esperados"]:
        for clave in (p["id"] for p in pedidos):
            fila = tabla[clave]
            if fila["previsto"].lower() not in ("bien", "mal", "nada"):
                revisar.append(f"{clave}, previsto: va bien, mal o nada")
            decision = sin_acentos(fila["decision"]).strip(" .")
            if not es(f"{clave}/decision", OTRAS.get(decision, decision)):
                revisar.append(f"{clave}, decisión: recorré otra vez las preguntas, en orden, con tus notas de la parte 4")
            if clave in formas and not fila["dato"]:
                revisar.append(f"{clave}, qué dato la cambiaría: está vacío")

        decidir = cargar_reglas()

        def probar(nombre, donde, pedido, tiene_que_resolver):
            contesto = igualar(decidir(pedido))
            if es(donde, contesto):
                return
            if contesto not in ("sin regla", "persona"):
                revisar.append(f"{nombre}, reglas.py: hace algo que no va: {contesto}")
            elif tiene_que_resolver:
                revisar.append(f"{nombre}, reglas.py: una regla puede resolverlo y no lo hace")

        for pedido in pedidos:
            clave = pedido["id"]
            con_reglas = es(f"{clave}/decision", "reglas")
            probar(clave, f"{clave}/esperado", pedido, con_reglas)
            for n, forma in enumerate(formas.get(clave, []), 1):
                donde = f"{clave}/forma-{n}" if f"{clave}/forma-{n}" in huellas else f"{clave}/esperado"
                probar(f"{clave}, forma {n}", donde, {"id": clave, "de": pedido["de"], **forma}, con_reglas)

    for renglon in revisar:
        print("REVISAR ", renglon)
    if revisar:
        sys.exit(f"Para revisar: {len(revisar)}")
    if sys.argv[1:] == ["esperados"]:
        print("Los doce resultados esperados coinciden.")
    else:
        print("Todo coincide. Lo que escribiste en la última columna no lo puede juzgar un programa: comparalo con la solución.")


if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["esperados"]):
        sys.exit("Uso: python3 check.py   o   python3 check.py esperados")
    main()
