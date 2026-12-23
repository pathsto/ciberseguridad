no_mac = {"number": 62, "account": "ines", "game": "castles", "expires": "2027-08-14"}
check("a made-up voucher, no mac", "mac", redeem(key, no_mac, used, "2027-08-10"))

good = give_voucher(key, 63, "ines", "pirates", "2027-08-14")
false_one = dict(good, mac="00" * 32)
check("a false 63", "mac", redeem(key, false_one, used, "2027-08-10"))
check("afterwards, the genuine 63", "accept", redeem(key, good, used, "2027-08-10"))
