def save(table, key, lot, text):
    nonce = os.urandom(12)
    encrypted = AESGCM(key).encrypt(nonce, text.encode(), str(lot).encode())
    table[lot] = {"nonce": nonce.hex(), "encrypted": encrypted.hex()}


def read(table, key, lot):
    row = table[lot]
    nonce = bytes.fromhex(row["nonce"])
    encrypted = bytes.fromhex(row["encrypted"])
    return AESGCM(key).decrypt(nonce, encrypted, str(lot).encode()).decode()


# in apply, after checking the signature:
    if "price" not in person["may"]:
        return "permission"
