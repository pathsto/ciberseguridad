def compute(password, salt):
    return hashlib.scrypt(password.encode(), salt=salt, n=2**17, r=8, p=1,
                          maxmem=256 * 1024 * 1024, dklen=32).hex()


def redeem(key, voucher, used, today):
    if "mac" not in voucher or not hmac.compare_digest(mark(key, voucher), voucher["mac"]):
        return "mac"
    if today > voucher["expires"]:
        return "expired"
    if voucher["number"] in used:
        return "repeated"
    used.append(voucher["number"])
    return "accept"
