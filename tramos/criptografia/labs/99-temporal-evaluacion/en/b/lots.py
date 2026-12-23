# lots.py. IT HAS FAULTS ON PURPOSE: do not use it to protect anything.
import json
import os

from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

USE = b"auction/price/v1"


def save(table, key, lot, text):
    nonce = lot.to_bytes(12, "big")
    encrypted = AESGCM(key).encrypt(nonce, text.encode(), str(lot).encode())
    table[lot] = {"lot": lot, "nonce": nonce.hex(), "encrypted": encrypted.hex()}


def read(table, key, lot):
    row = table[lot]
    nonce = bytes.fromhex(row["nonce"])
    encrypted = bytes.fromhex(row["encrypted"])
    associated = str(row["lot"]).encode()
    return AESGCM(key).decrypt(nonce, encrypted, associated).decode()


def sign_order(private, who, order):
    text = json.dumps(order)
    return {"text": text, "who": who, "signature": private.sign(text.encode(), USE).hex()}


def apply(table, key, message, people, used, today):
    if message["who"] not in people:
        return "person"
    person = people[message["who"]]
    try:
        person["public"].verify(bytes.fromhex(message["signature"]), message["text"].encode(), USE)
    except InvalidSignature:
        return "signature"
    order = json.loads(message["text"])
    if today > order["expires"]:
        return "expired"
    if order["number"] in used:
        return "repeated"
    save(table, key, order["lot"], order["text"])
    used.append(order["number"])
    return "accept"
