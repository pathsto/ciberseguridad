import os

from passes import sign_up, give_link, give_pass, link_is_valid, gets_in, pass_is_valid


def check(name, expected, got):
    print("ok   " if got == expected else "FAIL ", name, "->", got)


key = os.urandom(32)
table = {}
sign_up(table, "ada", "three black candles")
pass_ = give_pass(key, "ada", "crypt", "2027-05-20")
link = give_link(key, "ada", "2027-05-20")
check("ada gets in", True, gets_in(table, "ada", "three black candles"))
check("the pass is valid", True, pass_is_valid(key, pass_, "2027-05-18"))
check("the link is valid", True, link_is_valid(key, link, "2027-05-18"))
