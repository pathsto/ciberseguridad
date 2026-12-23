# trips.py. IT HAS FAULTS ON PURPOSE: do not use it to protect anything.
import json
import os

from cryptography.exceptions import InvalidSignature, InvalidTag
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

USE = b"funicular/trip/v1"


def encrypt(key, trip, text):
    nonce = os.urandom(12)
    encrypted = AESGCM(key).encrypt(nonce, text.encode(), trip.encode())
    return {"nonce": nonce.hex(), "encrypted": encrypted.hex()}


def close_trip(key, private, trip, texts):
    parts = [encrypt(key, trip, text) for text in texts]
    record = json.dumps({"trip": trip, "parts": len(parts)})
    return {"record": record, "signature": private.sign(record.encode(), USE).hex(), "parts": parts}


def open_trip(key, public, trip, package):
    try:
        public.verify(bytes.fromhex(package["signature"]), package["record"].encode(), USE)
    except InvalidSignature:
        return "signature"
    record = json.loads(package["record"])
    if record["trip"] != trip:
        return "trip"
    texts = []
    for part in package["parts"]:
        nonce, encrypted = bytes.fromhex(part["nonce"]), bytes.fromhex(part["encrypted"])
        try:
            texts.append(AESGCM(key).decrypt(nonce, encrypted, trip.encode()).decode())
        except InvalidTag:
            return "does not open"
    return texts
