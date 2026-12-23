"""Hace un pedido a tu propia máquina y muestra lo que llegó. No es un navegador: no
guarda cookies ni sigue la dirección que diga Location.
Makes one request to your own machine and shows what arrived. It isn't a browser: it
doesn't keep cookies or follow the address in Location.

    python pedir.py GET /arreglos
    python pedir.py GET /arreglos --token TOKEN      manda la cookie sesion=TOKEN / sends that cookie
    python pedir.py POST /entrar rsolis              pide la contraseña / asks for the password
    python pedir.py POST /salir --token TOKEN
    (al final / at the end)  --puerto 8092           otro puerto / another port
"""
import argparse
import getpass
import http.client
import sys
from urllib.parse import urlencode


def main():
    opciones = argparse.ArgumentParser(usage=__doc__)
    opciones.add_argument("metodo", type=str.upper)
    opciones.add_argument("ruta")
    opciones.add_argument("usuario", nargs="?")
    opciones.add_argument("--token")
    opciones.add_argument("--puerto", type=int, default=8091)
    # Un token puede empezar con «-»: así no se confunde con una opción.
    argumentos = sys.argv[1:]
    if "--token" in argumentos[:-1]:
        lugar = argumentos.index("--token")
        argumentos[lugar:lugar + 2] = ["--token=" + argumentos[lugar + 1]]
    dado = opciones.parse_args(argumentos)
    cabeceras, cuerpo = {}, None
    if dado.token is not None:
        cabeceras["Cookie"] = "sesion=" + dado.token
    if dado.usuario is not None:
        # La contraseña no va en el comando: quedaría en el historial de la terminal.
        clave = getpass.getpass("Contraseña / Password: ")
        cuerpo = urlencode({"usuario": dado.usuario, "clave": clave})
        cabeceras["Content-Type"] = "application/x-www-form-urlencoded"
    conexion = http.client.HTTPConnection("127.0.0.1", dado.puerto, timeout=10)
    try:
        conexion.request(dado.metodo, dado.ruta, cuerpo, cabeceras)
        respuesta = conexion.getresponse()
        texto = respuesta.read().decode("utf-8", "replace")
    except OSError as error:
        print(f"127.0.0.1:{dado.puerto}: {error}")
        print("¿Está abierto el servidor? / Is the server running?")
        return 1
    finally:
        conexion.close()
    print(f"{dado.metodo} {dado.ruta} -> {respuesta.status} {respuesta.reason}")
    for nombre in ("Location", "Set-Cookie", "Allow"):
        for valor in respuesta.headers.get_all(nombre, []):
            print(f"{nombre}: {valor}")
    if respuesta.status in (200, 422):
        print()
        print("\n".join(renglon for renglon in texto.splitlines() if renglon.strip()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
