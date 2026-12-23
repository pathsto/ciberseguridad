# Compara totp.py con los 18 valores del apéndice B del RFC 6238.
import hmac
import sys

from totp import codigo, paso_de

# El apéndice A del RFC usa un secreto más largo para cada función.
DIGITOS = b"1234567890" * 7
SECRETOS = {"sha1": DIGITOS[:20], "sha256": DIGITOS[:32], "sha512": DIGITOS[:64]}
# Segundos desde 1970, T en hexadecimal y los códigos con SHA-1, SHA-256 y SHA-512.
TABLA = [
    (59, "0000000000000001", "94287082", "46119246", "90693936"),
    (1111111109, "00000000023523EC", "07081804", "68084774", "25091201"),
    (1111111111, "00000000023523ED", "14050471", "67062674", "99943326"),
    (1234567890, "000000000273EF07", "89005924", "91819424", "93441116"),
    (2000000000, "0000000003F940AA", "69279037", "90698825", "38618901"),
    (20000000000, "0000000027BC86AA", "65353130", "77737706", "47863826"),
]

if sys.argv[1:] == ["--detalle"]:
    resumen = hmac.digest(SECRETOS["sha1"], (1).to_bytes(8, "big"), "sha1")
    print("HMAC-SHA-1 del paso 1, en hexadecimal, con la posición de cada byte:")
    for fila in (range(0, 10), range(10, 20)):
        print("  " + " ".join(f"{i:2}" for i in fila))
        print("  " + " ".join(f"{resumen[i]:02x}" for i in fila))
    sys.exit()

bien = 0
for segundos, t, *esperados in TABLA:
    paso = paso_de(segundos)
    print(f"{segundos} segundos: T = {paso:016X}", "" if f"{paso:016X}" == t else f"REVISAR: el RFC dice {t}")
    for funcion, esperado in zip(SECRETOS, esperados):
        dio = codigo(SECRETOS[funcion], paso, 8, funcion)
        bien += dio == esperado
        print(f"  {funcion:6}  {dio}  " + ("coincide" if dio == esperado else f"REVISAR: el RFC dice {esperado}"))
print(f"Coinciden {bien} de 18")
sys.exit(bien != 18)
