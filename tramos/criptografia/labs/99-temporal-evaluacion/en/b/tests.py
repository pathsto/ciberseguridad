import os

from cryptography.exceptions import InvalidTag
from cryptography.hazmat.primitives.asymmetric.mldsa import MLDSA65PrivateKey

from lots import apply, sign_order, save, read


def check(name, expected, got):
    print("ok   " if got == expected else "FAIL ", name, "->", got)


def read_or_reject(table, key, lot):
    try:
        return read(table, key, lot)
    except InvalidTag:
        return "REJECT"


key = os.urandom(32)
rocio, teo = MLDSA65PrivateKey.generate(), MLDSA65PrivateKey.generate()
people = {
    "rocio": {"public": rocio.public_key(), "may": ["price"]},
    "teo": {"public": teo.public_key(), "may": ["transport"]},
}
table, used = {}, []
save(table, key, 7, "lowest=1250")
save(table, key, 8, "lowest=3900")
check("read 7", "lowest=1250", read_or_reject(table, key, 7))
order = {"number": 1, "lot": 7, "text": "lowest=1490", "expires": "2027-04-09"}
check("an order from rocio", "accept",
       apply(table, key, sign_order(rocio, "rocio", order), people, used, "2027-04-07"))
check("read 7 after the change", "lowest=1490", read_or_reject(table, key, 7))
