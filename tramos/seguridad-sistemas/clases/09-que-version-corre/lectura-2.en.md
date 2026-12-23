---
original: cf1514b1dd51
---
# Whether it has the fix

## The number that misleads

A known security flaw gets an identifier, the **CVE**: for example, CVE-2025-32463. That one is about `sudo`, and its description says it affects versions before 1.9.17p1. Debian 13 (`trixie`) has 1.9.16p2 installed, which is earlier. Is it affected?

No. Debian didn’t bring in 1.9.17p1: it took the fix and put it into the version it already had. That’s called a **backport**. It does this so that a stable release changes as little as possible and fixing one flaw doesn’t break something else.

The information is in the second part of the number:

| Part | In `1.9.16p2-3+deb13u9` | Who sets it |
| --- | --- | --- |
| Original version | `1.9.16p2` | The `sudo` project |
| Debian revision | `3+deb13u9` | Debian: each fix raises it |

A CVE’s description talks about the first part. Debian’s fix shows in the second.

## Where to look

[Debian’s security tracker](https://security-tracker.debian.org/tracker/) has a page for each CVE, with two tables:

- The first says, for each Debian release, which version of the package the repository **offers today** and whether it’s `vulnerable` or `fixed`. It doesn’t know what you have installed.
- The second says **in which version the fix arrived** (*Fixed Version*). That’s the one to compare with yours.

In the second you pick a single row:

1. The one for **your Debian release**, if it’s there.
2. If it isn’t, the one that says `(unstable)`.

And you read it like this:

| It says | What it means |
| --- | --- |
| A number | The fix arrived in that version of the package. With that one or a later one, you have it |
| `(unfixed)` | There’s no fix in that branch yet |
| `(not affected)` | It doesn’t concern that Debian release. For example, the code with the flaw was added later |

## A worked case

Fictional case with real data. Ofelia has `sudo 1.9.16p2-3+deb13u5` on Debian 13. CVE-2026-155918 comes out. On 23 December 2026 the second table says:

```text
Release      Fixed Version
trixie       1.9.16p2-3+deb13u8
(unstable)   (unfixed)
```

1. Her Debian is `trixie`, and there’s a `trixie` row: that’s the one that counts.
2. `deb13u5` is earlier than `deb13u8`. **The flaw reaches her version.** She has to update.
3. She updates and ends up with `1.9.16p2-3+deb13u9`. **She now has the fix.**

Now look at the other side: that day, `unstable` offered 1.9.17p2-13. It’s a higher number than Ofelia’s, and it was still without a fix.

## Comparing without getting it wrong

Versions aren’t compared like words. `dpkg`, the program that installs `.deb` files, has the rule and gives the answer:

```sh
dpkg --compare-versions 1.9.16p2-3+deb13u9 ge 1.9.16p2-3+deb13u10; echo "salida: $?"
```

`ge` asks whether the first is **greater or equal**; `lt`, whether it’s **less than**. The answer is the exit code: 0 is yes and 1 is no. Here it gives 1 (`salida` is Spanish for “exit”). Three things to know:

- **Numbers are compared as numbers:** `u9` is earlier than `u10`.
- **The tilde goes before anything else:** `3.5-1~deb13u1` is earlier than `3.5-1`.
- **If there’s a number and a colon in front, it outweighs everything that follows:** `1:2.0` is later than `9.0`. It’s the **epoch**.

Another trap: the tracker uses the version of the **source package**, the code that the installed packages are built from. It nearly always matches the installed one. When it doesn’t, the source version is the one that counts, and `dpkg-query` shows both.

## What “reaches” doesn’t say

That the flaw reaches your version means the code is there. Your machine may not use that feature. That helps you decide what to update first, not to leave it without updating: configuration changes, and the flaw is still there.

And the other way round: one CVE showing as `fixed` says nothing about the others. You look at them one at a time.

## To complete

Fictional case. Tadeo has Debian 13. A package says `2.4.1-3+deb13u2` and the original project’s notice says “fixed in 2.5.0”. The second table has a single row, `(unstable)`, with `2.4.1-3`. Say which row counts, what you compare and what you conclude. It’s in the check.

> **Source:** why Debian fixes the version it already had, from [Debian’s security FAQ](https://www.debian.org/security/faq). The parts of the number and how they sort, from [deb-version(7)](https://manpages.debian.org/trixie/dpkg-dev/deb-version.7.en.html). What each mark in the tracker means, from the [security team’s documentation](https://security-team.debian.org/security_tracker.html). The `sudo` data, from the pages for [CVE-2025-32463](https://security-tracker.debian.org/tracker/CVE-2025-32463) and [CVE-2026-155918](https://security-tracker.debian.org/tracker/CVE-2026-155918), read on 23 December 2026. All are only linked; the text and the cases are our own.
