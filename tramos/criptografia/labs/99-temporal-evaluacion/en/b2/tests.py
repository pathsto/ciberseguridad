import os

from cryptography.hazmat.primitives.asymmetric.mldsa import MLDSA65PrivateKey

from trips import open_trip, close_trip, encrypt


def check(name, expected, got):
    print("ok   " if got == expected else "FAIL ", name, "->", got)


def rejected(result):
    return isinstance(result, str)


key = os.urandom(32)
cabin = MLDSA65PrivateKey.generate()
public = cabin.public_key()
texts = ["departs", "brake 1", "brake 2", "arrives"]
package = close_trip(key, cabin, "trip-52", texts)
check("the whole trip", texts, open_trip(key, public, "trip-52", package))
check("asked for as another trip", True, rejected(open_trip(key, public, "trip-53", package)))
