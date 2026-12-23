# vouchers.py. IT HAS FAULTS ON PURPOSE: do not use it to protect anything.
import hashlib
import hmac
import json
import os


def compute(password, salt):
    return hashlib.sha256(salt + password.encode()).hexdigest()


def sign_up(table, account, password):
    salt = os.urandom(16)
    table[account] = {"salt": salt.hex(), "result": compute(password, salt)}


def gets_in(table, account, password):
    if account not in table:
        return False
    record = table[account]
    result = compute(password, bytes.fromhex(record["salt"]))
    return hmac.compare_digest(result, record["result"])


def mark(key, voucher):
    text = json.dumps([voucher["number"], voucher["account"], voucher["game"], voucher["expires"]])
    return hmac.new(key, text.encode(), hashlib.sha256).hexdigest()


def give_voucher(key, number, account, game, expires):
    voucher = {"number": number, "account": account, "game": game, "expires": expires}
    voucher["mac"] = mark(key, voucher)
    return voucher


def redeem(key, voucher, used, today):
    if voucher["number"] in used:
        return "repeated"
    used.append(voucher["number"])
    if "mac" in voucher and not hmac.compare_digest(mark(key, voucher), voucher["mac"]):
        return "mac"
    if today > voucher["expires"]:
        return "expired"
    return "accept"
