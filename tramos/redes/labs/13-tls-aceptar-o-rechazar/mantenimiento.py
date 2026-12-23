#!/usr/bin/env python3
"""Para quien mantiene la clase. Resuelve la práctica: no lo abras antes de terminarla.

  python3 mantenimiento.py resolver NUMERO     las respuestas de una ronda
  python3 mantenimiento.py contrastar NUMERO   emite los certificados de esa ronda y
                                               compara cada decisión con openssl verify
"""
import os
import subprocess
import sys
from datetime import datetime, timedelta, timezone

sys.dont_write_bytecode = True
from casos import CLUB, armar, fallas  # noqa: E402

ARCHIVO = {True: "club", False: "ajena"}


def openssl_acepta(certificado, pide, ahora, autoridades):
    carpeta = os.environ["TLS13"]
    juntas = os.path.join(carpeta, "juntas.pem")
    with open(juntas, "w", encoding="ascii") as salida:
        for autoridad in autoridades:
            with open(os.path.join(carpeta, ARCHIVO[autoridad == CLUB] + ".crt"), encoding="ascii") as una:
                salida.write(una.read())
    como = "-verify_ip" if pide.replace(".", "").isdecimal() else "-verify_hostname"
    segundos = int(ahora.replace(tzinfo=timezone.utc).timestamp())
    return subprocess.run(
        ["openssl", "verify", "-no-CApath", "-no-CAstore", "-CAfile", juntas, "-purpose", "sslserver",
         "-attime", str(segundos), como, pide, certificado],
        capture_output=True, check=False,
    ).returncode == 0


def contrastar(numero):
    carpeta = os.environ["TLS13"]
    for letra, caso in armar(numero).items():
        # La autoridad de prueba nace hoy: se corren las fechas del caso para que caigan adentro.
        corrimiento = datetime.now() + timedelta(days=100) - caso["desde"]
        for clave in ("desde", "ahora", "hasta"):
            caso[clave] += corrimiento
        autoridad = ARCHIVO[caso["firma"] == CLUB]
        fecha = "%Y%m%d%H%M%SZ"
        subprocess.run(
            ["bash", "emitir.sh", "ronda", ",".join(caso["nombres"]), autoridad,
             caso["desde"].strftime(fecha), caso["hasta"].strftime(fecha)],
            check=True, stdout=subprocess.DEVNULL,
        )
        certificado = os.path.join(carpeta, "ronda.crt")
        sano = {
            "nombre": caso["nombres"][0].replace("*", "x"),
            "fecha": caso["desde"] + (caso["hasta"] - caso["desde"]) / 2,
            "autoridad": [caso["firma"]],
        }
        # Cada comprobación se mira sola, con las otras dos sanas, y después las tres juntas.
        real = {"nombre": caso["pide"], "fecha": caso["ahora"], "autoridad": caso["confia"]}
        vistas = set()
        for mirada in sano:
            usar = {clave: (real if clave == mirada else sano)[clave] for clave in sano}
            if not openssl_acepta(certificado, usar["nombre"], usar["fecha"], usar["autoridad"]):
                vistas.add(mirada)
        entero = openssl_acepta(certificado, real["nombre"], real["fecha"], real["autoridad"])
        calculadas = fallas(caso)
        print(f"ronda {numero}, caso {letra}: openssl {sorted(vistas) or 'acepta'}")
        if vistas != calculadas or entero != (not calculadas):
            sys.exit(f"No coincide: calculado {sorted(calculadas)}, openssl {sorted(vistas)}, entero {entero}")


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    numero = int(sys.argv[2])
    if sys.argv[1] == "contrastar":
        contrastar(numero)
    else:
        for letra, caso in armar(numero).items():
            print(letra, " ".join(sorted(fallas(caso))) or "acepta")


if __name__ == "__main__":
    main()
