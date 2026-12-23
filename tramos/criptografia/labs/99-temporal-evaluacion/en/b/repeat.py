import os

from lots import save


def combine(one, other):
    return bytes(a ^ b for a, b in zip(one, other))


key = os.urandom(32)
monday, friday = {}, {}
save(monday, key, 7, "lowest=1250")
save(friday, key, 7, "lowest=1490")
save(monday, key, 9, "lowest=2075")
save(friday, key, 9, "lowest=2875")
for lot, known in [(7, b"lowest=1250"), (9, None)]:
    one = bytes.fromhex(monday[lot]["encrypted"])[:11]
    other = bytes.fromhex(friday[lot]["encrypted"])[:11]
    together = combine(one, other)
    print("lot", lot, "combined:", together.hex(" "))
    if known:
        print("lot", lot, "with the Monday text:", combine(together, known))
