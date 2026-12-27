"""Tu comparación. / Your comparison."""


# anotado: lo que dice el manifiesto. hallado: lo que hay en la carpeta. Los dos son diccionarios: nombre -> hash.
# anotado: what the manifest says. hallado: what is in the folder. Both are dictionaries: name -> hash.
def comparar(anotado, hallado):
    # Resuelta / Solved: están en los dos y el hash es otro. They are in both and the hash is different.
    cambiados = []
    for nombre in anotado:
        if nombre in hallado and anotado[nombre] != hallado[nombre]:
            cambiados.append(nombre)

    # Tuya / Yours: están en el manifiesto y no en la carpeta. They are in the manifest and not in the folder.
    faltan = []

    # Tuya / Yours: están en la carpeta y no en el manifiesto. They are in the folder and not in the manifest.
    sobran = []

    return cambiados, faltan, sobran
