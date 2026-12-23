"""El programa del servicio: lee un pedido de entrada y decide.

Uso: python3 servicio.py planillas
Lee tres cosas: el pedido, el keytab de ese servicio y su lista de personas permitidas.
No pide ninguna contraseña y no se conecta con el KDC.
"""
import os
import pathlib
import sys

TRABAJO = pathlib.Path(__file__).resolve().parent / "trabajo"


def main():
    if len(sys.argv) != 2 or "/" in sys.argv[1] or not (TRABAJO / "servicios" / sys.argv[1]).is_dir():
        sys.exit("Uso: python3 servicio.py planillas|boyas")
    servicio = sys.argv[1]
    carpeta = TRABAJO / "servicios" / servicio
    pedido = TRABAJO / f"pedido-{servicio}.bin"
    if not pedido.is_file():
        sys.exit(f"No llegó ningún pedido para {servicio}. Se arma con: python3 pedir.py {servicio}")

    os.environ["KRB5_CONFIG"] = str(TRABAJO / "krb5.conf")
    os.environ["KRB5_KTNAME"] = f"FILE:{carpeta / 'keytab'}"  # la clave de este servicio y ninguna otra
    os.environ["KRB5RCACHENAME"] = f"file2:{carpeta / 'pedidos-vistos'}"
    os.environ.pop("KRB5CCNAME", None)  # los tickets de la persona no son asunto del servicio
    import gssapi
    from pedir import motivo

    gssapi.SecurityContext.__DEFER_STEP_ERRORS__ = False  # que un rechazo se vea enseguida
    try:
        propia = gssapi.Credentials(usage="accept", name=gssapi.Name(
            f"{servicio}/faro.example", gssapi.NameType.kerberos_principal))
        contexto = gssapi.SecurityContext(creds=propia, usage="accept")
        contexto.step(pedido.read_bytes())
    except gssapi.exceptions.GSSError as error:
        sys.exit(f"{servicio}: RECHAZADO. No pude comprobar quién es: {motivo(error)}")

    persona = str(contexto.initiator_name)
    print(f"{servicio}: es {persona}. Lo comprobé con mi clave.")
    permitidos = (carpeta / "permitidos.txt").read_text(encoding="utf-8").split()
    if persona not in permitidos:
        sys.exit(f"{servicio}: RECHAZADO. {persona} no está en mi lista.")
    print(f"{servicio}: ENTRA. Está en mi lista.")


if __name__ == "__main__":
    main()
