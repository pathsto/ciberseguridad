---
original: 87902f2810a8
---
# Count the values, not the characters

## A link that looks impossible to guess

Fictional case. A workshop that repairs bandoneons has a page where each customer follows their repair. Anyone who forgot their password asks for a link, and it arrives by email:

```text
https://cuenta.taller.test/recuperar?t=3870a237ed18fd659bd4fb83552f474b
```

What comes after `t=` is a **token**: a value that you only have to present for the system to let you through. Whoever has it gets in. That’s why it must not be guessable.

That token is 32 characters long. Each one is a **hexadecimal** digit: 0 to 9 or `a` to `f`, 16 possible symbols. At first sight that’s 16 × 16 × 16… thirty-two times. It’s a number with 39 digits.

## What the program did

But the workshop’s program doesn’t choose among all those values. It does a calculation that starts from the time of the request, in seconds, and the same time always gives the same token.

Someone wants to get into a customer’s account. They ask for the recovery in her name, at 14:35, and they don’t get the email: it goes to the customer. But they know what time they asked. Suppose they don’t trust the server’s clock and allow an hour either way. How many tokens do they have to try?

1. From 13:35 to 15:35 is 2 hours: 7,200 seconds.
2. Counting the first second and the last one too, that’s **7,201 possible times**.
3. Each time gives a single token: there are, at most, **7,201 tokens to try**.

The token has 32 characters, and for this person it’s worth the same as a number between 1 and 7,201. How it looks changed nothing.

> A token is worth the number of values that would have to be tried by someone who knows how it’s made and knows whatever can be found out.

You have to assume they know. The program can leak, someone who worked there can describe it, or it can be the same one a thousand other sites use.

## Bits: a short way to say “how many”

To avoid writing numbers with 39 digits, people use **bits**. One bit is two possibilities, and each extra bit doubles them:

| Bits | Possible values |
| --- | --- |
| 1 | 2 |
| 2 | 4 |
| 10 | 1,024 |
| 20 | 1,048,576, a bit over a million |
| 64 | about 18 quintillion: an 18 followed by eighteen more digits |
| 128 | a number with 39 digits |

A hexadecimal digit chosen at random is 4 bits, because 2 × 2 × 2 × 2 = 16. Thirty-two digits chosen at random are 32 × 4 = **128 bits**.

Our 7,201 values fall between 2¹² = 4,096 and 2¹³ = 8,192: a little under **13 bits**. The token is written with 128 bits and has fewer than 13.

Two calculations you’ll use throughout the class:

- **Whoever searches doesn’t always get to the end.** If all the values are equally likely, on average they find it halfway through.
- **One more bit doubles the work.** Going from 13 to 14 bits doesn’t add one attempt: it adds another 8,192.

> **Source:** that the clock’s time contributes less than it seems, and that someone who knows it approximately has few values to try, from §§3.4 and 6.1.1 of [RFC 4086](https://www.rfc-editor.org/rfc/rfc4086.html). Measuring in bits the uncertainty an attacker faces, from the glossary (“entropy”) of NIST [SP 800-63B-4](https://pages.nist.gov/800-63-4/sp800-63b.html). Both are only linked. The case and the calculations are our own; the token came from this class’s lab.
