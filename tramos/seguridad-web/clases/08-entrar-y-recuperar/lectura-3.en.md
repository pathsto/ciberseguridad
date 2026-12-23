---
original: 9ca4b5298ea2
---
# A link that works only once

## The other door

Someone who forgot their password types their name, receives a link by email and chooses another one. That link **replaces the password**: whoever has it gets in. Everything you looked after at sign-in is lost if this door is left loose.

The link carries a **token**, a value that you only have to present:

```text
http://127.0.0.1:8018/restablecer?token=…
```

In the lab it goes over `http` because it does not leave your machine. On a real site it goes over HTTPS.

## What it has to meet

| Condition | If it is missing |
| --- | --- |
| **Random and long**, from a generator made for secrets | Someone who knows how it is built calculates it |
| **Stored as a hash** | Someone who reads the database, or an old copy, uses the pending links |
| **With an expiry** | An email from a year ago still opens the account |
| **Single use** | Someone who finds it later changes the password again |
| **Tied to one account** | With a link of your own you change another person’s password |

In Python, `secrets.token_urlsafe(32)` returns a text with 32 random bytes.

**Which hash?** A password needs a slow one, because people choose values that are on lists. A token of 32 random bytes is on no list and cannot be run through completely. A fast one, such as SHA-256, is enough. When a link arrives, you calculate the SHA-256 of the token and look up that result.

**For which account?** The one the stored row says, not the one the request says. A hidden form field travels from the browser and can be changed like any other.

**When is it used up?** On saving the new password, not on opening the page: there are email programs that open links on their own to check them. If the new password is rejected for being short, the link has to keep working.

## The person asking does not choose the address

To build the link you need the site’s address. Taking it from the request seems natural:

```python
f"http://{request.host}/restablecer?token={token}"
```

`request.host` comes from the `Host` header, and headers are written by whoever sends the request. A browser puts the right one. Another program can ask for **Ana’s** link with another value. The workshop sends Ana a genuine message, with a genuine token and someone else’s address. If she opens it, the token reaches that other site.

That is why the address is written in the application’s configuration.

## The same answer, and a single message

When the link is requested, the page says the same in both cases: «Si esa cuenta existe, le mandamos un enlace» (if that account exists, we are sending it a link). It is a little less clear, and it reveals nothing.

The page does not tell you whether something extra was sent. That is somewhere else: in the lab, messages do not go out by email, they are written to a file. You have to look at it.

There is a difference left that this comparison does not see: writing a message is work, and it only happens when the account exists. On a real site, where sending an email can take a while, it is left noted down for another process to send after answering.

## When it is done

Once the new password is saved:

- the sessions that account had open are closed, in case someone else was inside;
- the other pending links for that account stop working;
- its wait is cleared. It is Ana’s way out if another person made her wait;
- she signs in through the usual page, with the new password.

## You decide

The workshop wants to send the link by text message and proposes shortening it to a 6-digit code. Before the check, think about which condition in the table changes and what would have to be added.

## To take away

- Two answers are the same if the code, the page and the work match. Also after several failures.
- The limit counts by the name typed, waits longer each time and has a cap. Locking forever gives anyone the power to shut out another person.
- The link is a key: random, stored as a hash, with an expiry, single use and tied to its account.
- The server supplies the account and the address. They do not come from the request.

> **Source:** the conditions for the token, the address written in the configuration, the same answer and what is done at the end, adapted from the [Forgot Password Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Forgot_Password_Cheat_Sheet.html), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.en). Changes: summary, translation, our own table and examples. OWASP refers to its password guide for storing the token; that a fast hash is enough when there are 32 random bytes is our own explanation. How many bytes to use, from the documentation for [secrets](https://docs.python.org/3/library/secrets.html), by Python Software Foundation; only linked. What the `Host` header says, from [Host](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Host), by MDN contributors, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/deed.en). Changes: summary.
