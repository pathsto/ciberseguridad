"""Un sitio inventado y mínimo: muestra los títulos del índice. En la práctica no se corre."""
import json

with open("/srv/app/indice.json", encoding="utf-8") as archivo:
    for libro in json.load(archivo)["libros"]:
        print(libro["titulo"])
