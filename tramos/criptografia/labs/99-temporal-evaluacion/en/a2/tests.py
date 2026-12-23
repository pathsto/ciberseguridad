import os

from vouchers import sign_up, redeem, give_voucher, gets_in


def check(name, expected, got):
    print("ok   " if got == expected else "FAIL ", name, "->", got)


key = os.urandom(32)
table = {}
used = []
sign_up(table, "ines", "seven sided die")
voucher = give_voucher(key, 61, "ines", "castles", "2027-08-14")
check("ines gets in", True, gets_in(table, "ines", "seven sided die"))
check("voucher 61", "accept", redeem(key, voucher, used, "2027-08-10"))
check("voucher 61 again", "repeated", redeem(key, voucher, used, "2027-08-10"))
