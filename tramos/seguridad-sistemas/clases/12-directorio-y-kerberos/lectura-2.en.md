---
original: 1fef4df18d29
---
# Two tickets and several keys

## The names

In Kerberos, the central place is the **KDC** (*Key Distribution Center*). Everything it administers is a **realm**, written in capitals: `MAREAS.EXAMPLE`. Each person and each service is a **principal**, a name inside the realm:

```text
celia@MAREAS.EXAMPLE
planillas/faro.example@MAREAS.EXAMPLE      the planillas service, on the machine faro.example
```

Each principal has a secret key that the KDC also knows. Celia’s is worked out from her password. A service’s is random and is stored in a file on its machine, the **keytab**.

## The requests, in order

The idea is that Celia shows her password once, and to nobody but her own computer.

1. **The initial ticket.** Celia’s computer asks the KDC for one. It sends the time encrypted with Celia’s key: whoever doesn’t know the password can’t encrypt it that way. The KDC answers with an **initial ticket**, the TGT (*ticket-granting ticket*): a ticket for asking for tickets.
2. **The service ticket.** When Celia wants to use `planillas`, her computer shows the KDC the initial ticket and asks for one for that service. The password is no longer needed.
3. **Getting in.** Her computer sends `planillas` the ticket and an **authenticator**: the time at that moment, encrypted. The service opens the ticket with its own key and checks the authenticator.

In step 3, `planillas` doesn’t talk to the KDC and receives no password.

## Why the service can believe it

A ticket is encrypted, and Celia carries it without being able to read it. Inside, it says who she is and until when it’s valid, and it carries a **session key**, made for that conversation. Celia received her copy of that key separately.

| What | Which key encrypts it | Who can open it |
| --- | --- | --- |
| The initial ticket | The KDC’s own | The KDC |
| The `planillas` ticket | The one belonging to `planillas` | `planillas` and the KDC |
| The authenticator | The session key that comes in the ticket | Whoever can open that ticket and whoever holds the session |

If `planillas` opens the ticket with its key, it was made by someone who knows that key: the KDC. If the authenticator also opens with the session key, whoever sends the request is the one who received that ticket, and not someone who copied only the ticket as it went by. The time makes it possible to notice an old or repeated request. That’s why the clocks have to be roughly the same.

All these keys are shared secrets: there are no public keys, so in this class there’s no need to choose a curve such as P-384.

## What a ticket doesn’t say

A good ticket says **who** someone is. **What they can do** is decided by the service, for example with a list of its own. RFC 4120 makes it clear: holding the ticket for a service doesn’t, by itself, authorise using it.

And a stored ticket is a file. Whoever copies Celia’s tickets with their session keys can act as her until they expire. That’s why they last hours and not months.

## To complete

Celia uses `planillas` in the morning and `boyas` in the afternoon, with an initial ticket that lasts all day. The first row is solved. Complete the others:

| Moment | Does she type the password? | Does she talk to the KDC? What for? |
| --- | --- | --- |
| 9:00, she turns the computer on | Yes | Yes: for the initial ticket |
| 9:05, she gets into `planillas` for the first time | … | … |
| 11:00, she gets into `planillas` again | … | … |
| 15:00, she gets into `boyas` for the first time | … | … |

> **Source:** the exchange, the ticket, the authenticator and its time, from §1.1 of [RFC 4120](https://www.rfc-editor.org/rfc/rfc4120.html); that a ticket doesn’t authorise by itself, from §1.4; that the clocks have to be loosely synchronised, from §1.6. That the encrypted time is the way to show that you know the password before receiving the ticket, from §5.2.7.2. It is only linked; the text is our own. What a keytab is, from the [MIT Kerberos documentation](https://web.mit.edu/kerberos/krb5-latest/doc/basic/keytab_def.html), [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/). Changes: summary in our own words.
