---
original: 0868e001490b
---
# Withdrawing trust

## The stolen clock

Fictional case, still the League. `reloj-07`'s certificate is good for a year. In the second month, someone opens the loft and takes the clock. With it, a sheet can be signed with any time at all.

The certificate still says the same thing: `norte`'s signature is fine and the date hasn't passed. Nor can anyone go and collect it. There are copies at every desk that received it, and whoever has the clock has one.

What `norte` can do is give notice. **Revoking** is cancelling a certificate before its date.

## A signed list

The classic way to give notice is the **certificate revocation list** (CRL). This one is real, from the lab, trimmed:

```text
Issuer: CN = norte
Last Update: Dec 23 18:21:41 2026 GMT
Next Update: Dec 30 18:21:41 2026 GMT
Revoked Certificates:
    Serial Number: 0886493B2C4B56AE0622B5C985CA7F468AE267C6
        Revocation Date: Dec 23 18:21:41 2026 GMT
            X509v3 CRL Reason Code:
                Key Compromise
```

- **Who signs it:** the same authority that signed the certificate. That's why the list can arrive by a route nobody trusts. If someone deletes a line, the signature doesn't pass.
- **What it names:** the certificate's **serial number**. It doesn't name the clock or the key.
- **When:** the date it was made and the date it promises the next one by.
- **Why:** the reason. `Key Compromise` says the private key may have ended up in someone else's hands.

## The certificate doesn't find out

None of this changes the file `reloj-07.crt`. The notice is in another file, and **it only works if whoever verifies looks at it**. `openssl verify` doesn't look at it unless asked. The option is `-crl_check`, and the list is given with `-CRLfile`.

| The desk | What it answers about `reloj-07`, already revoked |
| --- | --- |
| Doesn't ask to look at lists | `OK` |
| Asks, and has the new list | Error 23, `certificate revoked` |
| Asks, and has no list | Error 3, `unable to get certificate CRL` |

The first row isn't a fault in the program. It answered what it was asked: whether the chain reaches the root, with the limits and dates in order.

## A worked case: the list is missing

The desk asks to look at the list, the file isn't there and error 3 appears. Is the clock revoked?

1. **What the error says:** that no list was found to look at.
2. **What it doesn't say:** anything about the clock. One in good standing gives the same error.
3. **What's done:** with `-crl_check`, OpenSSL **rejects**. When in doubt, it doesn't let it through. The League pays a price: on a day when nobody can get the list, no sheet is accepted.

The other policy is to let it through if the list is missing. That has its price too: whoever stole the clock only needs the desk not to get the list. One of the two has to be chosen on purpose, not discovered on race day.

## Yesterday's list

One gap remains that no option closes. `norte` published a list on Monday, good until the following Monday. On Tuesday the clock is stolen, and `norte` publishes another. A desk that kept Monday's has a list that is **genuine, signed and current**, and doesn't name `reloj-07`. It accepts it.

RFC 5280 says so plainly: with lists, a notice can take as long to arrive as the time between one list and the next. It shrinks by publishing more often, with lists that last less, and by having the desk look for the new one before the old one expires. There are other methods that ask online about each certificate. They find out sooner and require trusting whoever answers.

## To complete

Every desk uses `-crl_check` and has the root and `norte`'s certificate. The first row is solved. Complete the others:

| Clock | `norte`'s list the desk has | Result and why |
| --- | --- | --- |
| `reloj-07`, revoked on Tuesday | Wednesday's, current | Rejected: its number is on the list |
| `reloj-12`, in good standing | Wednesday's, current | … |
| `reloj-12`, in good standing | Last month's, expired | … |
| `reloj-07`, revoked on Tuesday | Monday's, still current | … |

> **Source:** what a list is, that it names serial numbers, that it can travel by untrusted means and that the notice takes up to the time between lists, from §3.3 of [RFC 5280](https://www.rfc-editor.org/rfc/rfc5280.html); the reasons, from its §5.3.1. What `-crl_check` and `-CRLfile` do, from [openssl-verification-options](https://docs.openssl.org/3.5/man1/openssl-verification-options/) and [openssl-verify](https://docs.openssl.org/3.5/man1/openssl-verify/). They're only linked. The list is output from this class's lab; the case and the tables are our own.
