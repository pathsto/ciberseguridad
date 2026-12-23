---
original: 3598c6c74523
---
# A reference solution

The outputs are from the lab, run on December 23, 2026 on macOS with Python 3.14.3. Your tokens, your times and how long it takes will be different.

## 1. Counting by hand

**The table in the second reading:**

| How it’s made | Values to try | Why |
| --- | --- | --- |
| `random` with the time in seconds | 7,201 | One seed per second |
| SHA-256 of the time in seconds | 7,201 | One input per second; the hash doesn’t add any |
| `random` with the time in milliseconds | About 7.2 million | A thousand seeds per second. More work, and still not much |
| With the time in seconds and `BDN` at the end | 7,201 | The fixed part is known: it adds nothing |
| `secrets.token_hex(16)` | 2¹²⁸ | The time isn’t involved |

**The three cases in the third reading:**

- **12 hexadecimal digits in a link: no.** That’s 12 × 4 = 48 bits, and the rule asks for 128 for a link.
- **7 digits together with the email address: yes.** That’s 10 million values, with a cap on failures, an expiry and a single use.
- **SHA-256 of the customer number: no.** It fails the first point. Whoever knows the number, or tries them all, does the same calculation. The 64 digits change nothing.

**The calculations in item 2:**

| Case | Values | Bits |
| --- | --- | --- |
| From 9:00:00 to 9:09:59 | 600 | Between 9 (512) and 10 (1,024) |
| A whole day | 86,400 | Between 16 (65,536) and 17 (131,072) |
| Five digits | 100,000 | Between 16 and 17 |

If you got 599 for the first one, you subtracted the times and forgot to count one of the two ends.

**RFC 4086:**

- §3.4: on some systems the clock promises microseconds and the lowest digits always come out the same, or the clock moves in bigger jumps. More digits are shown than the ones that change.
- §6.1.1: that they can find out what the calculation is, and that the seed doesn’t have enough entropy. With both together, a complicated calculation doesn’t help.
- The 128 bits exist and are written down, but the search space is small: one value for each possible time.

## 2. Running a program

`con_semilla(5)` gives the same thing twice. `con_semilla(6)` gives another token that looks nothing like it, even though 5 and 6 are neighbors: that’s why looking at the result doesn’t give the seed away. `con_secrets()` gives a different one each time.

`con_semilla` receives a piece of data and `con_secrets` doesn’t. The first one’s result depends only on that data: whoever has it repeats the token. In the second there’s no data to repeat.

**What this doesn’t prove:** that the values from `secrets` can’t be guessed. You saw two different ones, nothing more. The trust comes from how it’s made, not from seeing them.

## 3. The token made from the time

The two missing lines:

```python
        if con_semilla(semilla) == token:
            return semilla, intentos
```

- **Maximum number of attempts:** 7,201, because both ends count.
- **Where it turns up:** the real time is between 0 and 1,799 seconds after the approximate one, and the search started 3,600 before. It has to fall between attempt 3,601 and attempt 5,400. In the saved output, 3,949.
- **Time:** hundredths of a second.
- **With better information:** `desde` is the approximate time and `hasta`, that time plus 1,799. That’s 1,800 candidates. The attempt is the seed minus `desde`, plus 1: 1798047348 − 1798047000 + 1 = 349.

Knowing the time better didn’t change the token, and it made the work four times smaller.

**What it proves:** that the program and the approximate time are enough to reproduce this token. **What it doesn’t:** that a real system uses the time. You read that in its code.

## 4. What doesn’t turn up

- **Item 1:** no. Both have 32 hexadecimal digits with no visible order.
- **Items 2 and 3:** both answer `No apareció. Intentos: 7201`.
- **Item 4:** neither tells you. The same answer came out for a good token and for one that can be searched for.
- **Item 5:** 1,800 seconds times 1,000 are 1,800,000 candidates, 250 times those of the first search. In the saved output it turned up on attempt 349,301 and took 2.73 seconds. In the worst case it would have been about 14 on that machine.

| That the `secrets` token doesn’t turn up proves | It doesn’t prove |
| --- | --- |
| That it didn’t come from `con_semilla` with any of those 7,201 seconds | That it can’t be guessed some other way |
| (Because the search works: in part 3 it found one) | That the token is well made: the milliseconds one didn’t turn up either |

To know whether a token is well made you have to look at the code that makes it: where the randomness comes from and how much is asked for.

## 5. Four formats

```python
    return math.log2(simbolos ** largo)
```

`largo * math.log2(simbolos)` gives the same and is also valid.

| | Bits | Link that carries only the token | Code together with the account |
| --- | --- | --- | --- |
| C | 12.8: 7,201 values | No: it doesn’t come from a generator meant for secrets | No, for the same reason |
| A | 19.9: `bits(10, 6)` | No: fewer than 128 | Yes: a million values and a cap on failures |
| D | 41.4: `bits(36, 8)` | No: fewer than 128 | Yes: 2.8 trillion values and a cap on failures |
| B | 128: 16 bytes × 8 | Yes | Yes by the rule, although typing 22 characters by hand is awkward |

They’re ordered from easiest to hardest.

For **C** you can’t use the function with the characters you see: `bits(16, 64)` gives 256, but the characters weren’t chosen at random, one by one. They all come from the time. For **B**, `bits(64, 22)` gives 132 and it’s 128: the last character can’t take just any value. There, the calculation that counts is that of the bytes asked for.

The order changes if what the attacker knows changes. If they request the recovery themselves and see the exact time, C drops to a few values. A, B and D don’t move.

## 6. The ticket proposal

**Verdict: not approved as it stands.**

- **What there is to try.** `BDN`, the date and the repair number are known or can be found out. That leaves the four letters: 26 × 26 × 26 × 26 = **456,976 values**, almost 19 bits.
- **As a link** it doesn’t reach 128 bits. **As a code with a cap on failures** it doesn’t either: the rule asks for a million values.
- **With 100 failures** per repair, the chance against one repair is 100 in 456,976, roughly 1 in 4,570. And the repair number can be changed: someone who tries 100 combinations on each of 4,570 repairs with an open request gets one right on average.
- **The 23 characters** don’t count: 19 are already known.
- **The 10,000 random links** show that someone trying blindly doesn’t get in. Nobody who knows the format is going to change the part they already know. The test isn’t like what an attacker would do.
- **What’s right:** `secrets`, the expiry, the single use and the cap. No need to touch them.

**The smallest change.** Any change that meets the rule is valid. The shortest ones:

1. Treat it as a code together with the repair. That works even though it goes in a link, because the link says which repair it’s for and there’s somewhere to count the failures. It’s enough to keep four characters and choose them from 26 letters and 10 digits: 36⁴ = 1,679,616 values. Or to add one letter: 26⁵ = 11,881,376. Both meet the rule, with the cap it already has, and can still be read out over the phone. With six letters in total, 309 million, it’s further from someone who tries on many repairs.
2. Treat it as a link: replace the four letters with `secrets.token_urlsafe(16)`. It can no longer be read out over the phone.

**What can’t be known from what’s there:** whether the page really stops at 100 failures and cancels the used link. It’s written in the proposal; it would have to be tested on their own system.
