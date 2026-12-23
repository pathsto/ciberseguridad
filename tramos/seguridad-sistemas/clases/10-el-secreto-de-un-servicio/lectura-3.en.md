---
original: 11e8f87e2a88
---
# Changing it and withdrawing the previous one

## Deleting doesn't get it back

Fictional case. Rocío, who looks after the nursery's systems, found the key in the repository of unit files. She took it out and saved another version, with the message “Saco la clave de la unidad” (I'm taking the key out of the unit file). Today's version is clean, and the previous one is still in the history.

She could rewrite the history to take it out of there too. That would leave the copies other people already downloaded, the log, and whatever someone may have noted down. She has no way of knowing who saw it. What she can do is make **seeing the key useless**: have `humedad` stop accepting it.

That's **rotating**: putting a new key in place of the previous one and **withdrawing** the one that was there. In the documentation, withdrawing is called **revoking**. Withdrawing it means telling whoever accepts it not to accept it anymore. Without that step there are two keys that work, and one of them is the one that got out.

## The four steps

Whoever accepts it is whoever issues it. In the lab that's `emisor.py` (issuer), which stands in for a provider's page.

1. **Issue** the new one. The previous one still works: for a while both are valid.
2. **Deliver it**: change the file and **restart** the service. You check it in the log of `humedad`, which writes down which key it was asked with.
3. **Withdraw** the previous one, once nobody uses it.
4. **Test both sides**: the service works with the new one, and the old one is rejected.

The order matters. If it's withdrawn before restarting, `turnos` keeps asking with a key that's no longer valid and stops showing the moisture. And if the test of the old one is missing, everything looks fine even if it was never withdrawn: the service answers the same in both cases.

To know which is which without writing them, each key has a **name**: `k1`, `k2`. The name can be written down anywhere. The key can't.

## How long both stay valid

| Why it's changed | What's best |
| --- | --- |
| It's routine, or someone who had it left and there are no signs of misuse | Overlap: both are valid until you've checked that nobody uses the old one |
| It was exposed, or that's suspected | Shorten that time as much as possible. If what it opens is serious, withdraw it now, even if the service goes down |

The OWASP guide asks for a secret to be revoked immediately on any suspicion. The guide makes no exceptions. This class adds a criterion of its own: taking a service down has a cost too, so you decide by looking at two things: what whoever has it can do, and what happens if the service stops. The moisture of some plants and a shop's cash register don't give the same answer.

No odd use showing up in the log doesn't prove that nobody copied it. It proves that `humedad` didn't write down anything else.

## And then, clean up

With the key withdrawn, the one left in the history no longer opens anything. GitHub says so in its help pages: once the secret has been revoked or rotated, you generally don't need to rewrite the history. What is worth doing is cutting off the cause, because **the new one will get out by the same route**: remove the option that writes it down, and don't write it in the unit file again.

It doesn't go in the terminal either. A command with the key in it stays in your account's command history and, while it runs, in the process list. That's why the commands in the practice name **files**, and the one that issues a new key saves it without showing it.

## To decide without help

Fictional case. A key makes it possible to charge at a theater's box office. Two services use it: the sales page and a program that sends the summary at night. One Friday afternoon it's found in a public repository. Someone says: “There's a show today. Let's issue another one, change the page, and withdraw the old one on Monday, so nothing goes down.” Before the check, write what you'd answer, in what order you'd do it and with what tests you'd call the change finished. The reading doesn't solve it.

## To take away

- A key passes through more places than the file where you store it. You search for it with the account that worries you.
- `LoadCredential=` delivers it only to the service: the unit file gives the path, not the key.
- Deleting an exposed key isn't enough. You issue another, deliver it, restart and withdraw the old one.
- Working with the new one doesn't prove that the old one is rejected. They're two tests.

> **Source:** creating, delivering, rotating, revoking and expiring, from §2.7; overlapping two keys, from §2.4.1, and what's done with an exposed key, from §9.2 of [Secrets Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/); changes: translation, summary and our own examples. That with the secret rotated you generally don't need to rewrite the history, from [Removing sensitive data from a repository](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository), by GitHub, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); changes: translation and summary. The cases are our own.
