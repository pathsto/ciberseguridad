import hashlib
import hmac
import os

from vouchers import redeem, give_voucher


def derive(secret, use):
    return hmac.new(secret, use.encode(), hashlib.sha256).digest()


master = os.urandom(32)
centre = derive(master, "vouchers/1/centre")
harbour = derive(master, "vouchers/1/harbour")
false_one = give_voucher(centre, 90, "nobody", "castles", "2027-08-14")
print("the false one, at centre:", redeem(centre, false_one, [], "2027-08-10"))
print("the false one, at harbour:", redeem(harbour, false_one, [], "2027-08-10"))

centre_2 = derive(master, "vouchers/2/centre")
print("the false one, at centre, with key 2:", redeem(centre_2, false_one, [], "2027-08-10"))

with_the_master = give_voucher(derive(master, "vouchers/2/centre"), 91, "nobody", "pirates", "2027-08-14")
print("if the master was copied:", redeem(centre_2, with_the_master, [], "2027-08-10"))
