---
original: 18fdc94ef845
---
# One list for every machine

## The trouble with copies

Fictional case. A tide station measures the height of the water on the coast. It has eight computers and two services: `planillas`, where the measurements are entered, and `boyas`, which shows the state of each buoy. Celia, Omar and seven other people work there.

On Linux, an ordinary account is a line stored **on that machine**. With eight computers, Celia has eight accounts and eight passwords that someone has to create, change and close. When she leaves, forgetting one is enough.

The way out is to decide identity in a single place. That takes two pieces, which usually go together and answer different questions:

| Piece | Which question it answers | In the class |
| --- | --- | --- |
| **Directory** | Who exists, what are they called, which groups are they in? | A central database the machines query. The usual protocol is **LDAP** |
| **Central authentication** | Is it really this person? | **Kerberos**: it checks the password in one place and hands out proofs that work in the others |

Active Directory, which many Windows networks use, brings both. In the practice you’ll build only the second.

## What is gained and what is risked

| Gained | Risked |
| --- | --- |
| One new account and one removal count for every machine | Whoever controls that place can pass for anyone, everywhere |
| A single rule for passwords and for the second factor | A stolen password opens more doors |
| A central record of who asked to get in, and to what | If that place doesn’t answer, nobody new gets in |

Both sides come from the same fact. That’s why the central machine is looked after more than any other: few people administer it, it does no other jobs, it’s copied to another machine and what happens on it is recorded.

Centralising doesn’t erase what was left outside either. A local account or an SSH key that someone left on a machine keeps working, because that machine doesn’t ask anyone.

## A worked case

Celia leaves the station. Omar has to remove her access. What does he do in each model?

1. **With eight local accounts.** He goes machine by machine. On each one he expires the account: he gives it a past date, and nobody can get in any more by any path that looks at that date. Locking the password isn’t enough, because an SSH key would still get in.
2. **With a central identity.** He changes a single account. From that moment, the central place no longer accepts her password.
3. **What he checks anyway.** Whether local accounts or stray keys were left behind: the central removal doesn’t see them.
4. **What he doesn’t know yet.** Celia signed in today at 9. What happens to what she was already given at that time?

Point 4 is the heart of the class. The expired account has the same limit: it stops new sign-ins and doesn’t cut a session that was already open.

Before the check, cover the second table and say from memory one thing that is gained and its risk.

> **Source:** that an LDAP server allows accounts and permissions to be centralised, and that it is replicated, from §11.7 of [The Debian Administrator’s Handbook](https://debian-handbook.info/browse/stable/sect.ldap-directory.html), by Raphaël Hertzog and Roland Mas, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/). Changes: summary in our own words. That Kerberos servers keep a database of people and services with their keys and go on physically secure machines, and that whoever steals a key can pass for its owner, from §§1.1 and 1.6 of [RFC 4120](https://www.rfc-editor.org/rfc/rfc4120.html). That Active Directory stores the accounts and also acts as the Kerberos server, from [Microsoft Learn](https://learn.microsoft.com/en-us/windows-server/security/kerberos/kerberos-authentication-overview). These two are only linked. The case and the table of risks are our own.
