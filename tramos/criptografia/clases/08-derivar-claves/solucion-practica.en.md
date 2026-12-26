---
original: d19ae144b9ff
---
# Solution: two keys from a single secret

## 1. The standards (optional)

1. It binds the key to a use and a context. The examples it gives are a protocol number, algorithm identifiers and user identities. It prevents the same key from coming out in different contexts when the secret is the same.
2. It has to be independent of the secret (IKM).
3. It can concentrate it, and it can't increase it.
4. It accepts the salt. It brings nothing that slows the calculation on purpose.
5. The second: limiting the use limits the damage if the key is exposed. The first is about two different cryptographic processes, and here both sheets use the same one. If you chose the third, it makes sense with a condition the case doesn't give: that one sheet has to be kept much longer than the other.
6. When the same process gives both, such as authenticated encryption.

## 2. The RFC case (optional)

`L` is 42, so 84 characters come out, and it matches. With a different digit in the info everything changes: in the saved output, among the first ten characters only the second and the third match, `c` and `b`. In output like that, the odd match is to be expected by chance: there are 16 possible characters in each place.

**It proves** that the library, called in this way, gives the published result for that case. **It wouldn't detect** your program using the same info twice, a weak secret or a secret in plain view. All of those give correct results too.

## 3. One key per sheet

**Before.** `derivar` returns the secret and doesn't use `uso`. The two keys are equal, and the boiler one opens everything. Worse: that key is the secret.

**The function.** One way to write it:

```python
def derivar(secreto, uso):
    info = "tren-vapor/v1/" + uso
    hkdf = HKDF(algorithm=hashes.SHA256(), length=32, salt=SALT, info=info.encode())
    return hkdf.derive(secreto)
```

The text of the info can be another one, as long as it's different for each use and doesn't carry the secret.

| What leaks | Passengers | Boiler |
| --- | --- | --- |
| `caldera` | Rejected | Opens |
| `pasajeros` | Opens | Rejected |
| `secreto` | Opens | Opens |

**Point 5.** Because whoever took something also has the program. If it were tried only as a key, `filtrar secreto` wouldn't open anything, and it would look as if losing the secret didn't matter.

**The checker.** With that function it says `bien` six times and `Todo pasa.` It accepts other ways of separating, such as a different salt per use or splitting a longer output in two. They protect just as well, and it notes that the task asked for changing the info. If you separated the keys without HKDF, it marks `REVISAR` because it can't check it. It may protect, like HMAC with the secret as its key, or protect nothing, like adding the name of the use to the secret: there, one key leads back to the secret, even if `filtrar` shows a rejection. Use HKDF, which is what the task asks for.

**Point 7.** One key: the boiler one. They can have the program, the salt and the info. Not the secret.

**It proves** that, with these keys, one sheet rejects the other's key. **It doesn't prove** that nobody can reach the secret another way, such as getting into the office computer.

## 4. The same salt and the same info

No error appears. The two keys are equal, the sheets open and `filtrar caldera` opens both. The **separation** was lost: whoever has one has the other. Everything else still works: you need a key to read, and a change in what's encrypted is rejected. The secret wasn't exposed either, unlike in the original version.

`filtrar` showed it. `tren.py` only opens each sheet with its own key, and that comes out fine in both cases.

**Point 4.** With a new salt on every call, the key changes every time. You couldn't open a sheet again, unless you store the salt that was used. Generating it once and storing it is fine; generating it inside `derivar` and forgetting it isn't.

## 5. HKDF or a slow function?

**The PIN.** At most 10,000 attempts are needed. In the three saved runs it was found in less than three hundredths of a second. The key is 32 bytes long, but it came from one of 10,000 values, and the values are what's tried. With Argon2id it would be about two minutes: that isn't enough either. The slow function makes each attempt more expensive and doesn't add any.

**The five secrets.**

| | From how many it was chosen | What's right | What could mislead you |
| --- | --- | --- | --- |
| A | 2²⁵⁶, a machine | HKDF | Nothing |
| B | It can't be counted: a person chose it | Slow function | The length. It has 36 characters, and nobody drew them at random |
| C | 100 million, a machine | Neither is enough: another secret is better | That a machine drew it. It's random, and there are few: about 27 bits |
| D | 2,048¹² = 2¹³², a machine | HKDF | That it looks like a phrase. Each word was drawn: that's 11 bits per word, 132 in total |
| E | As many as there are likely passwords | Slow function, on the password | That it looks random. A hash doesn't add values: you try each password with its SHA-256 |

- In **C**, at 0.0125 seconds per calculation it's 1,250,000 seconds, about fourteen and a half days on a single machine, one at a time. If it has to stay in use while it's being replaced, the slow function is better than HKDF. That's fine too, if you said it isn't enough.
- In **D**, a slow function isn't wrong either: it makes you wait without adding anything useful.
- In **B** and in **E**, if you put “neither is enough, have another one drawn at random,” that's better still. If it has to go on being a password, the slow function is right.

**The corrected sentence**, for example: “HKDF and a long salt don't make a weak password strong. The key comes from the same likely passwords, the salt is in plain view, and HKDF is fast, so many can be tried per second. With a slow function each attempt costs more; for it to be impossible to search, you need a secret drawn from a huge number of values.”

## 6. The salt works

Points **1, 3, 4 and 5** are wrong. Point **2** is correct.

1. **Wrong.** The salt isn't secret and can be reused (B). What separates the keys is the info. Changing the salt would mean loading 144 new keys. It would also shut out the stolen key, and changing one key is enough for that. It wouldn't separate the two pairs that collide or fix the drive.
2. **Correct.** The sensor had its own key and nothing else (C). It doesn't lead to the secret, which is strong (A), or to any other key. And no sensor in another place shares that one: `pileta73` comes only from pond 7 with sensor 3. The one put in the stolen one's place does share it: that's point 3.
3. **Wrong.** The new sensor is in the same place, with the same info, the same salt and the same secret: it has **the same key** as the stolen one (B and D). Whoever has it can read the new one's measurements and send false ones that the office will accept.
4. **Wrong.** Without a separator, two pairs get confused: pond 1 with sensor 11 and pond 11 with sensor 1 give `pileta111`; pond 1 with sensor 12 and pond 11 with sensor 2 give `pileta112`. Finding one is enough.
5. **Wrong.** They have to guess the manager's password (E). The salt is on the drive and HKDF is fast. If they find it, they have the secret, and with it the keys of all the sensors.

**The first two changes.** We choose the stolen sensor and the drive:

- **Sensor 3 of pond 7.** Someone already has that key. It's given an info with a version, such as `pileta=7;sensor=3;v=2`, the new key is loaded and the office stops accepting the old one. **Test:** a message encrypted with the stolen one's key is accepted today; afterwards it has to be rejected, and one from the new sensor has to open.
- **The drive.** If it falls, everything falls. The copy is encrypted with a random 32-byte key kept somewhere else, or the password goes through Argon2id and the drive is kept locked away. **Test:** on a trial copy, with a made-up secret and a password that's on a short list, search for it: today it turns up right away. With the random key, the list gives nothing; with Argon2id, each attempt costs more and a password on the list turns up all the same.

The order can be different if you justify it: the theft has already happened and affects one sensor; the drive is a risk that affects them all. The separators come third, because the ones sharing a key are two pairs of sensors that are still in their place. Choosing them among the first two can be defended if you explain what you leave for later. Changing the salt because it's in plain view can't. Changing it to shut out the stolen key works, and costs 143 extra changes.

**What would remain unprotected:** the measurements already read with the stolen key, a sensor that someone opens to get its key out and the office computer, which has the secret.

**What can't be known:** whether someone copied the drive. If there are signs of it, fixing the copy isn't enough: the secret and all the keys have to be changed. It isn't known either whether the thief got the key out of the sensor; it's best to act as if they had it.
