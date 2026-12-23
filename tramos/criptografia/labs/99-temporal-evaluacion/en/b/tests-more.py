before = table[7]["nonce"]
save(table, key, 7, "lowest=1600")
check("another price, same nonce", False, table[7]["nonce"] == before)

mixed = {7: table[8], 8: table[7]}
check("read 8, not mixed", "lowest=3900", read_or_reject(table, key, 8))
check("read 7 with the row of 8", "REJECT", read_or_reject(mixed, key, 7))

order = {"number": 2, "lot": 8, "text": "lowest=0010", "expires": "2027-04-09"}
check("an order from teo", "permission",
       apply(table, key, sign_order(teo, "teo", order), people, used, "2027-04-07"))
check("8 is still the same", "lowest=3900", read_or_reject(table, key, 8))
