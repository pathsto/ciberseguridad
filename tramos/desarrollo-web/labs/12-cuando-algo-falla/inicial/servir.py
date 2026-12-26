"""Levanta el servidor, solo para tu máquina. / Starts the server, for your machine only.

    python servir.py
    python servir.py --demora 4

--demora es la opción de práctica: después de guardar un arreglo, espera esos segundos antes de contestar.
--demora is the practice option: after storing a repair, it waits that many seconds before answering.
"""
import argparse
import os

from app import create_app

if __name__ == "__main__":
    lector = argparse.ArgumentParser(usage=__doc__)
    lector.add_argument("--demora", type=float, default=0)
    demora = lector.parse_args().demora
    create_app({"DEMORA": demora}).run(host="127.0.0.1", port=int(os.environ.get("PUERTO", "8121")), debug=False)
