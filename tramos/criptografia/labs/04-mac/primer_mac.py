"""Calcula HMAC-SHA-256 y lo compara con los casos del RFC 4231.

Uso: python3 primer_mac.py
"""
import hmac

# Cada caso tiene la clave, el mensaje y el resultado que publica el RFC.
CASOS = [
    (b"\x0b" * 20, b"Hi There",
     "b0344c61d8db38535ca8afceaf0bf12b881dc200c9833da726e9376c2e32cff7"),
    # Agregá acá el caso 2.
]

for numero, (clave, mensaje, esperado) in enumerate(CASOS, start=1):
    mac = hmac.digest(clave, mensaje, "sha256").hex()
    print("caso", numero, mensaje.decode())
    print("  dio     ", mac)
    print("  esperado", esperado)
    print("  coincide" if mac == esperado else "  NO COINCIDE")
