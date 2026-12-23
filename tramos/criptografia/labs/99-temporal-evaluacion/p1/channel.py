"""Backup channel for the fictional Quillpost observatory. Made-up data only."""
import hashlib
import json
import sqlite3
from datetime import datetime

from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

OAEP = padding.OAEP(mgf=padding.MGF1(hashes.SHA256()), algorithm=hashes.SHA256(), label=None)
ME = "agent-dome"


def pack(kind, fields):
    """The use goes first, inside the signed bytes."""
    return json.dumps([kind, fields], sort_keys=True).encode()


# ---- agent: backup
def make_backup(org_public, agent_private, number, date, data):
    data_key = AESGCM.generate_key(bit_length=256)
    nonce = hashlib.sha256(b"nonce" + data_key).digest()[:12]  # the key is new each time
    blob = AESGCM(data_key).encrypt(nonce, data, None)
    backup = org_public.encrypt(data_key, OAEP) + nonce + blob
    fields = {"number": number, "date": date, "recipient": "quillpost-office",
              "sha256": hashlib.sha256(backup).hexdigest()}
    return backup, {"fields": fields, "sig": agent_private.sign(pack("backup-record", fields)).hex()}


# ---- organization, on its own machine
def open_backup(org_private, backup):
    size = org_private.key_size // 8
    data_key = org_private.decrypt(backup[:size], OAEP)
    return AESGCM(data_key).decrypt(backup[size:size + 12], backup[size + 12:], None)


def make_order(person_private, person, number, to, until, data, kind="restore-order"):
    fields = {"person": person, "number": number, "to": to, "until": until,
              "sha256": hashlib.sha256(data).hexdigest()}
    return {"fields": fields, "sig": person_private.sign(pack(kind, fields)).hex()}


# ---- agent: restore
class Agent:
    def __init__(self, people, database, target):
        self.people, self.target = people, target
        self.db = sqlite3.connect(database)
        self.db.execute("CREATE TABLE IF NOT EXISTS used (person TEXT, number INTEGER, PRIMARY KEY (person, number))")

    def restore(self, order, data, now):
        f = order["fields"]
        if f["to"] != ME:
            return "not for me"
        key = self.people.get(f["person"])
        if key is None:
            return "unknown person"
        try:
            key.verify(bytes.fromhex(order["sig"]), pack("restore-order", f))
        except InvalidSignature:
            return "bad signature"
        if hashlib.sha256(data).hexdigest() != f["sha256"]:
            return "other data"
        if datetime.fromisoformat(now) > datetime.fromisoformat(f["until"]):
            return "expired"
        try:
            with self.db:  # number and file together: if writing fails, the number is rolled back
                self.db.execute("INSERT INTO used VALUES (?, ?)", (f["person"], f["number"]))
                self.target.write_bytes(data)
        except sqlite3.IntegrityError:
            return "already used"
        return "written"
