"""El programa de la persona: arma el pedido de entrada para un servicio y lo deja en un archivo.

Uso: python3 pedir.py planillas        (después de «source entorno.sh celia»)
Usa los tickets guardados. Si falta el de ese servicio, la biblioteca de Kerberos se lo pide al KDC.
"""
import os
import pathlib
import sys

import gssapi

TRABAJO = pathlib.Path(__file__).resolve().parent / "trabajo"


def motivo(error):
    """El texto de la biblioteca de Kerberos, sin la parte general."""
    return "; ".join(error.get_all_statuses(error.min_code, False)) or str(error)


def main():
    if len(sys.argv) != 2 or not (TRABAJO / "servicios" / sys.argv[1]).is_dir() or "/" in sys.argv[1]:
        sys.exit("Uso: python3 pedir.py planillas|boyas")
    if str(TRABAJO) not in os.environ.get("KRB5CCNAME", ""):
        sys.exit("Esta terminal no está preparada. Corré: source entorno.sh celia")
    servicio = sys.argv[1]
    pedido = TRABAJO / f"pedido-{servicio}.bin"
    pedido.unlink(missing_ok=True)
    nombre = gssapi.Name(f"{servicio}/faro.example", gssapi.NameType.kerberos_principal)
    try:
        contexto = gssapi.SecurityContext(name=nombre, usage="initiate", flags=[])
        datos = contexto.step()
    except gssapi.exceptions.GSSError as error:
        sys.exit(f"No se pudo armar el pedido: {motivo(error)}")
    pedido.write_bytes(datos)
    persona = pathlib.Path(os.environ["KRB5CCNAME"]).name
    print(f"Pedido para {servicio}, con los tickets de {persona}: trabajo/{pedido.name}, {len(datos)} bytes.")


if __name__ == "__main__":
    main()
