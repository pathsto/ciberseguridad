import os

from passes import sign_up, give_link, give_pass, link_is_valid, gets_in, pass_is_valid

old, new = os.urandom(32), os.urandom(32)
table = {}
sign_up(table, "ada", "three black candles")
good = give_pass(old, "ada", "crypt", "2027-05-20")
false_one = give_pass(old, "ada", "submarine", "2027-12-31")
false_link = give_link(old, "ada", "2027-05-20")

print("Wednesday, the false pass:", pass_is_valid(old, false_one, "2027-05-19"))
print("Wednesday, the false link:", link_is_valid(old, false_link, "2027-05-19"))
sign_up(table, "ada", "someone else chose it")
print("Thursday, the false pass:", pass_is_valid(new, false_one, "2027-05-20"))
print("Thursday, the good pass from Monday:", pass_is_valid(new, good, "2027-05-20"))
print("Thursday, ada with their password:", gets_in(table, "ada", "three black candles"))
print("Thursday, whoever used the link:", gets_in(table, "ada", "someone else chose it"))
