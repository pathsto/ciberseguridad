import hashlib


def fingerprint(parts):
    return hashlib.sha256(json.dumps(parts).encode()).hexdigest()


# in close_trip, the record line becomes:
    record = json.dumps({"trip": trip, "fingerprint": fingerprint(parts)})

# in open_trip, after checking the trip:
    if fingerprint(package["parts"]) != record["fingerprint"]:
        return "parts"
