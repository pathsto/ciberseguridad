def sign_up(table, account, password):
    salt = os.urandom(16)
    table[account] = {"salt": salt.hex(), "result": slow(password, salt)}


def mark(key, use, *data):
    text = json.dumps([use, *data])
    return hmac.new(key, text.encode(), hashlib.sha256).hexdigest()


def give_pass(key, account, room, expires):
    return {"account": account, "room": room, "expires": expires,
            "mac": mark(key, "pass", account, room, expires)}


def pass_is_valid(key, pass_, today):
    expected = mark(key, "pass", pass_["account"], pass_["room"], pass_["expires"])
    return hmac.compare_digest(expected, pass_["mac"]) and today <= pass_["expires"]


def give_link(key, account, expires):
    return {"account": account, "expires": expires, "mac": mark(key, "link", account, expires)}


def link_is_valid(key, link, today):
    expected = mark(key, "link", link["account"], link["expires"])
    return hmac.compare_digest(expected, link["mac"]) and today <= link["expires"]
