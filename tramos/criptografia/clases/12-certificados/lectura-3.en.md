---
original: 7379ddbea231
---
# What gets withdrawn, and from where

To compare with your table from reading 2: `reloj-12` is accepted with the current list, because its number isn't there. With the expired one it's rejected, even though it's in good standing: the desk no longer knows. `reloj-07` with Monday's list is accepted, and that's the gap.

## Whoever signed revokes

Each authority keeps track of what it signed itself. `norte` can revoke clocks. It can't revoke itself in any way that works: whoever stole its key can use it to sign a clean list, with no lines at all.

| The exposed key belongs to | Who withdraws it | What else falls |
| --- | --- | --- |
| `reloj-07` | `norte`, in its list | Nothing: the other clocks carry on |
| `norte` | `raiz`, in its own | Every clock `norte` signed, including the healthy ones |
| `raiz` | Nobody above: it has to be removed from each desk | Everything hanging from it |

The second row has a trap. `-crl_check` looks at the list **only for the final certificate**. If the root revoked `norte`, a desk with that option doesn't find out. To check the whole chain there's **`-crl_check_all`**, which needs a list from each authority: `norte`'s, for the clock, and `raiz`'s, for `norte`.

The table also explains why there's an intermediate. The key used every week is the one most at risk, and it's best if another can withdraw it.

## Which floor the fault is on

When `openssl verify` rejects, it says at what depth it found the problem. 0 is the certificate you gave it, 1 is whoever signed it, 2 is whoever signed that one:

```text
CN = norte
error 23 at 1 depth lookup: certificate revoked
error reloj-07.crt: verification failed
```

The file name is `reloj-07.crt`, and the revoked one is `norte`. Replacing the clock fixes nothing.

## Giving trust back

With `reloj-07` revoked, the loft recovers the device and wants to compete. It takes a **new key pair** and a new certificate. If `norte` signed another certificate for the same key, it would have another serial number, it wouldn't be on the list, and whoever copied the key would get back in.

## What was already signed

The clock had signed three sheets before the theft. Are they still good? The list says since when it's been revoked, and the sheet carries a time. But the clock wrote that time: whoever has its key can write any time they like.

If the desk had received the sheets before the theft and noted when, it has proof that doesn't depend on the clock. If they arrive later, dated earlier, the signature alone isn't enough. With `-crl_check`, OpenSSL doesn't make that distinction: the revoked certificate is always rejected.

## What a certificate doesn't say

A certificate in good standing says that `norte` tied that name to that key, with those limits, and that it isn't listed as revoked in the list you looked at. It doesn't say the sheet is true, or that the pigeon arrived. Nor that whoever shows you the certificate is its owner: it's public and anyone can copy it. That is shown by a signature made with the private key.

## To decide without help

Fictional case. A balloon excursion company uses certificates to sign the report of each flight. The root is kept in a safe. There are two intermediates, `valle` and `costa`, and each signed 40 devices. `valle`'s computer spent a week in a stranger's hands. Nobody knows whether they copied the key. The programs that receive the reports use `-crl_check`.

Before the check, write what you'd revoke, who signs it, what you'd change in the programs and what happens to the 80 devices. The reading doesn't solve it.

## Takeaways

- A certificate is worth what its signer is worth, within the limits they put in it. Whoever verifies enforces them.
- Revoking is publishing a signed notice. Whoever doesn't look at it, or looks at an old one, keeps accepting.
- A missing list says nothing about the certificate. What to do in that case is decided beforehand.
- Whoever signed revokes: a clock, the intermediate; the intermediate, the root; and the root is removed from each place that trusts it.

> **Source:** that `-crl_check` looks at the final certificate and `-crl_check_all` at the whole chain, from [openssl-verification-options](https://docs.openssl.org/3.5/man1/openssl-verification-options/). How depth is counted, from “Diagnostics” in [openssl-verify](https://docs.openssl.org/3.5/man1/openssl-verify/). That a certificate is revoked when the key was exposed or is suspected to be, and that the list names serial numbers, from §3.3 of [RFC 5280](https://www.rfc-editor.org/rfc/rfc5280.html). They're only linked. The case, the tables and what follows from who has each key are our own; the output is from this class's lab.
