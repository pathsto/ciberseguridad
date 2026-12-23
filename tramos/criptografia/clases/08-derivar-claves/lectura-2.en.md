---
original: e193c8ededc5
---
# What each input does

## The four inputs

HKDF takes four inputs. Mixing them up is the most common mistake.

| Input | Is it secret? | What it's for |
| --- | --- | --- |
| The **secret** (IKM, *input keying material*) | **Yes** | All the strength comes from here |
| The **salt** | No | A random value generated once. It reinforces the calculation, and the same one can be used for all the keys |
| The **info** | No | It says what the key is for. It's what separates one use from another |
| The **length** | No | How many bytes are needed. For AES-GCM, in this class, 32 |

The salt and the info can be written in the program, in plain view. If the secret is strong, reading them is no use to anyone: the main thing is missing. Nor should you put the secret, or part of it, inside the info.

## The same calculation always gives the same result

HKDF adds nothing random. **With the four inputs equal, the key is the same**, today, tomorrow and on another computer. That has two sides:

- **It's useful.** You don't need to store the derived keys. They're computed again when something has to be opened.
- **It can betray you.** If two uses end up with the same salt and the same info, they have the same key. Everything encrypts and everything opens. No message says that the separation was lost.

## What it looks like in Python

Fictional case: a planetarium derives the key for its list of members (`socios`).

```python
hkdf = HKDF(algorithm=hashes.SHA256(), length=32, salt=SALT, info="planetario/v1/socios".encode())
clave = hkdf.derive(secreto)
```

The first line prepares the function: which hash it uses inside, how many bytes it has to give, the salt and the info. The second hands it the secret (`secreto`) and gets the key (`clave`). `.encode()` turns text into bytes, which is what HKDF accepts. Each `HKDF(…)` is good for a single derivation: for another key you prepare another one.

## How to write the info

- **Say the system and the use:** `planetario/v1/socios`. If another program uses the same secret, they don't collide.
- **With separators.** The planetarium has several rooms (`sala`) and several shows (`funcion`). Stuck together, room `1` with show `23` gives `123`, and so does room `12` with show `3`. With `sala=1;funcion=23` there's no confusion.
- **With a version.** Going from `v1` to `v2` gives a new key from the same secret.

The last one helps if **a derived key** leaked. If the secret leaked it isn't enough: with it you can compute `v2` as well.

And changing the info changes the key for whatever is encrypted **from now on**. What was already encrypted still opens with the old key until it's encrypted again. Any copies someone has taken, forever.

## Fill it in

The planetarium has a single secret and a single salt. The first row is done. Fill in the others with “the same key” or “different keys,” and the reason:

| What's compared | Result and why |
| --- | --- |
| `planetario/v1/socios` and `planetario/v1/sueldos` | Different keys: the info changes |
| `planetario/v1/socios`, today and a year from now | … |
| `planetario/v1/socios` and `planetario/v1/Socios` | … |
| `planetario/v1/socios`, before and after changing the secret | … |

> **Source:** what the info is for, that it shouldn't depend on the secret and what it can carry, from §3.2 of [RFC 5869](https://www.rfc-editor.org/rfc/rfc5869.html); that the salt isn't secret and can be reused, from §3.1; that the calculation depends only on those inputs, from §§2.2 and 2.3. How it's used in Python and that each object derives only once, from [Key derivation functions](https://cryptography.io/en/stable/hazmat/primitives/key-derivation-functions/), in the cryptography library. Both are only linked. The examples and the way of writing the info are our own.
