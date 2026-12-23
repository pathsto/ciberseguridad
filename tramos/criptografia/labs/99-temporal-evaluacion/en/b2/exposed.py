import os

from cryptography.hazmat.primitives.asymmetric.mldsa import MLDSA65PrivateKey

from trips import open_trip, close_trip

key, made_up = os.urandom(32), os.urandom(32)
cabin, own, new_cabin = (MLDSA65PrivateKey.generate() for _ in range(3))
public = cabin.public_key()
good = close_trip(key, cabin, "trip-52", ["departs", "arrives"])

print("a. reads with the encryption key:", open_trip(key, public, "trip-52", good))
false_one = close_trip(key, own, "trip-52", ["all fine"])
print("b. false, with only the encryption key:", open_trip(key, public, "trip-52", false_one))
false_one = close_trip(made_up, cabin, "trip-52", ["all fine"])
print("c. false, with only the signing key:", open_trip(key, public, "trip-52", false_one))
false_one = close_trip(key, cabin, "trip-52", ["all fine"])
print("d. false, with both:", open_trip(key, public, "trip-52", false_one))
new = new_cabin.public_key()
print("e. the same false one, with the new public key:", open_trip(key, new, "trip-52", false_one))
print("f. the good trip, with the new public key:", open_trip(key, new, "trip-52", good))
