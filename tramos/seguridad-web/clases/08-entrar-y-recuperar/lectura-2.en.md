---
original: b89881467720
---
# A limit that ends on its own

## Trying without anyone saying stop

The workshop now gives the same answer. Someone can still try one password after another against `ana`, thousands of times. A limit is needed (*login throttling*).

The simplest one is to lock: after five failures, the account closes until someone opens it. It stops whoever is guessing. It also gives them a new button: with any five passwords, they **shut Ana out**. They do not need to know anything, only her name. And they can do it to every account.

## Waiting longer each time

The alternative is a short wait that doubles. In the workshop, the first three failures in a row answer `401`. The third one also leaves a wait:

| Failures in a row | Wait |
| --- | --- |
| 3 | 30 seconds |
| 4 | 60 seconds |
| 5 | 120 seconds |
| 8 or more | 900 seconds, the cap |

Someone who got it wrong three times waits half a minute. Someone trying a list is left with one attempt every 15 minutes: 96 a day. During the wait the answer is `429`, *Too Many Requests*.

There are three small decisions that change everything:

- **During the wait, the right password does not get in either.** If it did, the limit would be useless: whoever is trying would keep sending passwords, and the correct one would get in anyway.
- **An attempt made during the wait does not add another failure.** If it did, someone who insists would only need to keep going for the wait never to end.
- **Signing in properly takes the count back to zero.**

The cap is what avoids locking forever. It has a cost: someone who insists has 96 attempts a day, every day. And if they fail again each time the wait ends, Ana waits almost all day; her way out is the link in reading 3. NIST, in its standard for United States agencies, chooses differently: after 100 failures in a row, at most, that password is disabled and the account has to be recovered. Neither is a mistake. They are two risks, and the limit shares them out.

## By the name typed

Where are the failures written down? The first idea is a column in the accounts table. But `nadie` has no row: it never adds up, it never waits. After three attempts, these are the answers:

| | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- |
| `ana` | 401 | 401 | 401 | 429 |
| `nadie` | 401 | 401 | 401 | 401 |

Once again it shows who has an account. The fix from reading 1 is still there, and **the limit undid it**.

That is why you count by the name that was typed, whether or not it exists. And the comparison between the two accounts is repeated after several failures, because the first time the answers are still equal.

One precaution: the name used for counting has to be the same one used for looking up.

## A clock that can be moved forward

Testing a 15-minute wait cannot take 15 minutes. The application does not ask the system for the time directly: it calls a function that is in its configuration. In the test, that function is a **simulated clock**, which always shows the same time until you move it forward:

```python
self.taller.reloj.avanzar(30)
```

`reloj` is the clock and `avanzar` moves it forward. With that, waiting is one line. The tests use that function; the application in use, the real clock.

## To complete

This says how long to wait (`espera`) according to the number of failures in a row (`cantidad`). One part is missing:

```python
def espera(cantidad):
    if cantidad < 3:
        return 0
    return min(30 * 2 ** ____, 15 * 60)
```

`2 ** n` is 2 multiplied `n` times, and `min` returns the smaller of the two: that is where the cap is. With 3 failures it has to give 30; with 4, 60. Think about what goes in the gap: you will write it in the practice.

## What this limit does not stop

This limit looks at **one** name at a time. Someone who tries the other way round, a single very common password against a thousand names, adds one failure to each. Nobody reaches three. It is called *password spraying*.

Against that you need other things: not accepting very widely used passwords, also counting the failures across the whole site and raising an alert when they go up, and asking for a second factor, which means that guessing the password is not enough.

> **Source:** the limit per account, the wait that doubles, the risk of shutting out other people and the name of each attack, adapted from “Protect Against Automated Attacks” and “Login Throttling” in the [Authentication Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.en). Changes: summary, translation, our own values and examples. OWASP also mentions a permanent lockout after several waits; it is not used here, for the reason the reading explains. The maximum of 100 failures in a row, from §3.2.2 of [NIST SP 800-63B-4](https://pages.nist.gov/800-63-4/sp800-63b.html), is only linked.
