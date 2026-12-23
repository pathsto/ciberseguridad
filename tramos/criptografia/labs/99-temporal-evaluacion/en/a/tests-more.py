sign_up(table, "blas", "three black candles")
check("blas gets in", True, gets_in(table, "blas", "three black candles"))
check("same password, same record", False, table["ada"] == table["blas"])

other_room = dict(pass_, room="submarine")
check("the pass with another room", False, pass_is_valid(key, other_room, "2027-05-18"))

from_the_pass = {"account": pass_["account"], "expires": pass_["expires"], "mac": pass_["mac"]}
check("a pass used as a link", False, link_is_valid(key, from_the_pass, "2027-05-18"))
