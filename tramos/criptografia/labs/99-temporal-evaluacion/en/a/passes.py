# passes.py. IT HAS FAULTS ON PURPOSE: do not use it to protect anything.
import hashlib
import hmac
import json
import os

SALT = os.urandom(16)


def slow(password, salt):
    return hashlib.scrypt(password.encode(), salt=salt, n=2**17, r=8, p=1,
                          maxmem=256 * 1024 * 1024, dklen=32).hex()


def sign_up(table, account, password):
    table[account] = {"salt": SALT.hex(), "result": slow(password, SALT)}


def gets_in(table, account, password):
    if account not in table:
        return False
    record = table[account]
    result = slow(password, bytes.fromhex(record["salt"]))
    return hmac.compare_digest(result, record["result"])


def mark(key, account, expires):
    text = json.dumps([account, expires])
    return hmac.new(key, text.encode(), hashlib.sha256).hexdigest()


def give_pass(key, account, room, expires):
    return {"account": account, "room": room, "expires": expires,
            "mac": mark(key, account, expires)}


def pass_is_valid(key, pass_, today):
    expected = mark(key, pass_["account"], pass_["expires"])
    return hmac.compare_digest(expected, pass_["mac"]) and today <= pass_["expires"]


def give_link(key, account, expires):
    return {"account": account, "expires": expires, "mac": mark(key, account, expires)}


def link_is_valid(key, link, today):
    expected = mark(key, link["account"], link["expires"])
    return hmac.compare_digest(expected, link["mac"]) and today <= link["expires"]
