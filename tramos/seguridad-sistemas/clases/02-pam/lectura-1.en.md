---
original: 6d5b97353b67
---
# A list of rules

## Two questions at every sign-in

Fictional case. At a bell foundry, six people use the computer that records the furnace temperature. It runs Debian 13. Úrsula, who administers it, wants to be able to answer this: when someone types their account and password, what gets checked, in what order, and which line decides?

On Linux, many programs that let people in don’t decide on their own. They ask **PAM** (Pluggable Authentication Modules). Each program that uses it has a **service** name, and for each service there can be a file of rules in `/etc/pam.d/`. The program that opens the session on the console is called `login`, and its rules are in `/etc/pam.d/login`.

PAM separates the rules into four types. In this class we use two:

| Type | Question |
| --- | --- |
| `auth` | Does whoever wants to get in prove they are who they say? |
| `account` | Can this account get in now? |

They’re two different questions. An **expired** account is one with a deadline that has already passed: the password is still the right one, and the account can no longer get in. The first question gives yes; the second, no.

The other two types are `password`, for changing the password, and `session`, for what’s done when the session opens and closes.

## One rule per line

This file has two rules:

```text
auth     required   pam_unix.so
account  required   pam_unix.so
```

Each one says, in order: the type, the **control** and the **module**. The module is the program that checks something and answers whether it went well or badly. The control says what PAM does with that answer.

`pam_unix.so` is the module for ordinary Linux accounts. In an `auth` rule, it asks for the password and compares it with what’s stored. In an `account` rule, it looks at whether the account has expired. It’s the same module with two jobs.

## Three controls

PAM goes through the rules of one type from top to bottom. At each one it looks at the module’s answer and at its control:

| Control | If the module says yes | If it says no |
| --- | --- | --- |
| `required` | Carries on | Notes the rejection and **carries on**: the ending is already decided |
| `requisite` | Carries on | Rejects and **stops** there |
| `sufficient` | Accepts and **stops**, if no rejection was noted before | Carries on as if nothing had happened |

If it reaches the end without stopping, it accepts when some rule said yes and none noted a rejection. If none said yes, it rejects.

`required` and `requisite` reject the same things. What changes is what happens next: with `required` the other rules are consulted anyway, and from the outside it’s harder to tell which one failed.

## A worked case

The modules `pam_a.so`, `pam_b.so` and `pam_c.so` are invented. What each one answered is in brackets:

```text
1  auth  required    pam_a.so   (no)
2  auth  sufficient  pam_b.so   (yes)
3  auth  required    pam_c.so   (yes)
```

1. Line 1 fails. As it’s `required`, the rejection is noted and PAM carries on.
2. Line 2 says yes. It’s `sufficient`, but there’s already a rejection noted: it doesn’t stop or accept.
3. Line 3 says yes. It doesn’t erase what was noted.

Result: **rejected**. The line that decided is **1**, even though two said yes afterwards.

In this class, **the line that decided** is always one of these:

- In a rejection, the first `required` or `requisite` rule that said no.
- In an acceptance, the `sufficient` one that stopped.
- If there was neither, “the end of the list”.

Before the check, cover the tables and say from memory what each control does when its module fails.

> **Source:** the types, the format of the rules and what each control does, from [pam.d(5)](https://manpages.debian.org/trixie/libpam-runtime/pam.d.5.en.html), Debian 13’s manual page. That it rejects when no rule said yes, from the code of [Linux-PAM 1.7.0](https://github.com/linux-pam/linux-pam/blob/v1.7.0/libpam/pam_dispatch.c). What an expired account is, from [shadow(5)](https://manpages.debian.org/trixie/passwd/shadow.5.en.html). All three are only linked. The case and the modules `pam_a`, `pam_b` and `pam_c` are invented.
