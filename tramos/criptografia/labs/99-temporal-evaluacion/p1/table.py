import pathlib
import tempfile

from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from cryptography.hazmat.primitives.asymmetric.rsa import generate_private_key

from channel import Agent, make_backup, make_order, open_backup

folder = pathlib.Path(tempfile.mkdtemp())
org = generate_private_key(public_exponent=65537, key_size=3072)
agent_key, noor_old, noor_new = (Ed25519PrivateKey.generate() for _ in range(3))
people = {"noor": noor_old.public_key()}
NOW, LATER = "2027-03-02T09:00", "2027-03-03T18:00"
target, base = folder / "restored.csv", folder / "used.db"
rows = []


def row(name, expected, got):
    rows.append(got == expected)
    print(f"{'PASS' if got == expected else 'FAIL'} | {name} | expected: {expected} | got: {got}")


data = b"night;target\n12;M81\n"
backup, record = make_backup(org.public_key(), agent_key, 1, "2027-03-01", data)
opened = open_backup(org, backup)
agent = Agent(people, base, target)

good = make_order(noor_old, "noor", 10, "agent-dome", LATER, opened)
row("good order", "written", agent.restore(good, opened, NOW))
row("file has the data", data, target.read_bytes())
target.unlink()
row("same order again", "already used", agent.restore(good, opened, NOW))
row("same order after a restart", "already used", Agent(people, base, target).restore(good, opened, NOW))

o = make_order(noor_old, "noor", 11, "agent-dome", LATER, opened)
row("one byte of the data changed", "other data", agent.restore(o, b"N" + opened[1:], NOW))
row("control: the same order 11, untouched", "written", agent.restore(o, opened, NOW))
target.unlink()
o = make_order(noor_old, "noor", 12, "agent-library", LATER, opened)
row("signed for another agent", "not for me", agent.restore(o, opened, NOW))
o = make_order(noor_old, "noor", 13, "agent-dome", "2027-03-01T18:00", opened)
row("signed with yesterday as the limit", "expired", agent.restore(o, opened, NOW))
o = make_order(noor_old, "noor", 14, "agent-dome", LATER, opened, kind="drill-order")
row("signed for a drill", "bad signature", agent.restore(o, opened, NOW))

people["noor"] = noor_new.public_key()  # the change of key
o = make_order(noor_old, "noor", 15, "agent-dome", LATER, opened)
row("order 15 signed with the retired key", "bad signature", agent.restore(o, opened, NOW))
row("nothing was written by any rejection", False, target.exists())
o = make_order(noor_new, "noor", 15, "agent-dome", LATER, opened)
row("order 15 signed with the new key", "written", agent.restore(o, opened, NOW))
print(sum(rows), "of", len(rows))
