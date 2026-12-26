---
original: adada1863e16
---
# Two numbers in view and two kept back

## The radio everyone hears

Fictional case. A whale-watching boat tells its base on the coast where it has seen animals. If the position gets out, the place fills up with motorboats. The boat and the base want to encrypt the messages, but they never agreed on a key, and anyone can listen to the only radio they have.

It looks impossible: everything the base hears, everyone else hears too. The way out is for each party to **keep a number it never says** and send only the result of a calculation.

## The calculation, with small numbers

The **Diffie–Hellman** exchange uses remainders. “31 modulo 11” is what's left over when you divide 31 by 11: 9. It's written `31 mod 11 = 9`.

The two parties choose, in plain view, a prime number, p = 29, and a base for the powers, g = 2.

| Step | The base | The boat |
| --- | --- | --- |
| Keeps a number | 5 | 8 |
| Calculates and **sends** | 2⁵ mod 29 = 32 mod 29 = **3** | 2⁸ mod 29 = 256 mod 29 = **24** |
| Receives | 24 | 3 |
| Raises what it received to its own number | 24⁵ mod 29 = **7** | 3⁸ mod 29 = **7** |

Both arrive at 7 and neither of them said it. It's no coincidence. The base calculated (2⁸)⁵ and the boat, (2⁵)⁸. Both calculations are 2⁴⁰, and taking the remainder at each step doesn't change the result.

What each party sends is called a **public key**. What it keeps is its **private key**. The 7 is the **shared secret**. In this class, “the secret” is always that 7, and “the kept number” is the 5 or the 8.

## What someone listening has

They heard 29, 2, 3 and 24. They're missing one of the two kept numbers. To find the base's, they have to answer: to what power do you raise 2 so that the remainder is 3?

With 29 it's enough to try: 2, 4, 8, 16, 3. It turns up on the fifth. With the 5 and the 24 they calculate the secret just as the base does.

So small numbers **protect nothing**. What protects is size: raising to a power and taking the remainder stays fast with numbers hundreds of digits long, and no practical method is known for going back if they're well chosen. That way back is called the **discrete logarithm**.

## Careful with the test

In an optional part of the practice you can try every value and measure how long it takes. Each digit added to p multiplies the values to try by ten.

That shows a small number is no good. It **doesn't** show what size is enough, because there are much better methods than trying one by one. In 2019 the case of a 240-digit prime was solved, a size nobody can go through by trying. That's why considerably more digits are asked for: Wikipedia's page in English speaks of about 600.

> **Source:** adapted from [Diffie–Hellman key exchange](https://en.wikipedia.org/wiki/Diffie%E2%80%93Hellman_key_exchange), “Cryptographic explanation,” by Wikipedia contributors, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The 240-digit prime, from [Discrete logarithm records](https://en.wikipedia.org/wiki/Discrete_logarithm_records), “Integers modulo p,” under the same license. Changes: trimming and other numbers. The case is our own.
