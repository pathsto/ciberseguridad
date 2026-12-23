---
original: ddb716a08520
---
# The seed decides

## Two modules that look the same

Python comes with many functions already written, kept in files called **modules**. To use one, you ask for it by name with `import`. Two of them give random values:

```python
import random
import secrets
```

**`random` does a calculation.** It starts from a number, the **seed**, and works out from it a very long list of values that look disordered. They aren’t: the same seed gives the same list. For a simulation or a game that’s an advantage, because you can repeat it. For a token it’s the flaw: whoever gets the seed gets the token.

**`secrets` asks the operating system for the value.** Windows, macOS and Linux have a source designed for this: it mixes data from the machine so that nobody outside can reconstruct the result. There’s no seed for you to choose or for someone else to try. `secrets.token_hex(16)`, for example, asks it for 16 bytes. A byte is 8 bits: that gives 128 bits, written with 32 hexadecimal digits.

Python’s documentation says it plainly: `random` is for modeling and simulation; for passwords, tokens and secrets, `secrets`.

What if you don’t give `random` any seed? Then it takes one from the operating system, and this class’s search would find nothing. It’s still no good for a token: it’s still a calculation that wasn’t designed to resist someone who looks at several results and tries to work out the next one.

The same goes for a **key**, the secret value used by the tools in the rest of the stage. A key made from the time can be searched for just like a token made from the time. `secrets.token_bytes(32)` gives you a 256-bit one.

## A more complicated calculation doesn’t add values

One fix that gets proposed a lot is to put the time through a complicated function, such as SHA-256: a hash, which turns a piece of data into 64 characters and always gives the same result for the same data.

The result looks better. But the attacker does the same calculation with each possible time. They had 7,201 times before and they have 7,201 times now. **What counts is how many inputs there can be, not how many steps there are in between.**

## What a search that finds nothing tells you

You try the 7,201 times against a token and it doesn’t turn up. What do you know?

| Conclusion | Does it hold? |
| --- | --- |
| This token didn’t come from that program with a second in that window | Yes, if your search works and went through everything |
| This token can’t be guessed | No. It may have come from another seed you didn’t try |

A search rules out **the candidates it tried**. To trust a token you have to look at how it’s made: where the randomness comes from and how much was asked for. You read that in the code, not in the token.

And before believing a search that finds nothing, you have to see it find something. If it has a mistake, it won’t find anything either.

## To complete

A window of 7,201 seconds and someone who knows the program. The first row is solved; complete the others on a sheet of paper:

| How the token is made | Values to try | Why |
| --- | --- | --- |
| `random` with the time in seconds | 7,201 | One seed per second |
| SHA-256 of the time in seconds | … | … |
| `random` with the time in milliseconds | … | … |
| `random` with the time in seconds, with the letters `BDN` at the end | … | … |
| `secrets.token_hex(16)` | … | … |

> **Source:** what each module is for, from Python’s documentation: [secrets](https://docs.python.org/3/library/secrets.html) and [random](https://docs.python.org/3/library/random.html), with its warning and the `seed` function. That a complicated calculation doesn’t fix a seed that can be tried, from §6.1.1 of [RFC 4086](https://www.rfc-editor.org/rfc/rfc4086.html); that from part of the values it can be possible to deduce the rest, from §6.1.3. All of them are only linked. The tables are our own.
