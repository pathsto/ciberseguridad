---
original: 80eec0840f1a
---
# Is it enough for recovering an account?

## It depends on how it can be tried

A six-digit code has a million values: almost 20 bits. A computer goes through them in a moment. And yet they’re used every day, and used well they do the job. The difference is in **who counts the attempts**.

**The code is typed together with the account.** The person enters their email and then the code. The system knows which account it is and can stop after a few mistakes. NIST’s identity guideline asks for at least six digits and a limit on consecutive failures per account, no higher than 100. With 100 different attempts out of a million, the chance of getting it right is 1 in 10,000.

**The link carries only the token.** If someone tries a made-up token, there’s no account to charge the mistake to. And hitting **any** of the pending ones is enough. If there are 500 open requests and the tokens had six digits, on average 1 attempt in every 2,000 would get in. That’s why a link has to rely on its size.

## This class’s rule

To recover an account, a token has to meet all three:

1. **It comes from a generator meant for secrets**, such as `secrets`.
2. **It’s enough for its use:**
   - a code typed together with the account: a million values or more, with a limit on failures per account;
   - a link that carries only the token: 128 bits or more.
3. **It’s used only once and it expires.** If it goes by email, in 24 hours at most.

Where do the numbers come from? The six digits, the limit and the 24 hours, from NIST SP 800-63B-4, which binds United States federal agencies and is a reference for everyone else. The 128 bits are this class’s decision, stricter than NIST, which also allows a six-digit code to be sent in a link if there’s a cap on failures. A link that carries only the token has no account to charge the failures to. Why 128? OWASP’s guide to recovering passwords says “sufficiently long”, without a number, and we take the minimum that another OWASP guide gives for a session token stored on the server. Python’s documentation goes further and talks about 256. Another organization can set another number; what it can’t do is skip counting.

## What size doesn’t fix

A 128-bit token can’t be guessed. But it can be **copied**: it stays in the email, in the browser history, in a screenshot. No number of bits is enough against that. That’s what point 3 is for: if it has already been used or has expired, whoever finds it can’t do anything.

There’s another limit that’s easy to miss. The cap on failures is **per account**. Someone who tries 100 codes on each of 10,000 accounts makes a million attempts without going over on any of them, and on average gets one right. It doesn’t ruin the rule, but it tells you what else to watch: the failures of all the accounts together.

## Decide without help

The workshop gets three proposals. Apply the rule to each one, with the calculation done:

- a link with 12 hexadecimal digits from `secrets`, which expires in an hour and works once;
- a 7-digit code from `secrets`, typed after the email address, with 10 failures at most, which expires in 15 minutes and works once;
- a link with 64 hexadecimal digits that come from the SHA-256 of the customer number, which expires in an hour and works once.

## To take away

- A token is worth the values that would have to be tried, not its length or how odd it looks.
- For a secret, `secrets`. `random` is for simulating.
- A search that finds nothing rules out what it tried, and nothing else.
- Size stops whoever guesses. Expiring and working only once stops whoever copies it.

> **Source:** six digits at least and 24 hours by email, from §4.2.1.2 of NIST [SP 800-63B-4](https://pages.nist.gov/800-63-4/sp800-63b.html); the cap of 100 failures, from §3.2.2 (link only). Secure randomness, enough length, single use and expiry, from [Forgot Password Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Forgot_Password_Cheat_Sheet.html); the 128 bits, from “Server-Side Session Token Storage” in [Session Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html). Both are by the OWASP Cheat Sheet Series team, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: translation, selection and the three-point rule, which is our own. The 256 bits, from the documentation of [secrets](https://docs.python.org/3/library/secrets.html) (link only). The case and the calculations are our own.
