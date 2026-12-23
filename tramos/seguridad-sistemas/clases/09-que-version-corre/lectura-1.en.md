---
original: 00e7f1b11071
---
# Where the package comes from

## Three questions

An advisory comes out about a security flaw in a program you use. You update, the command ends without errors and someone asks: “are we covered now?”. Answering takes three answers, and each has its own evidence:

1. **Where does the package come from?** Did Debian publish it, and did it arrive unchanged?
2. **Does the installed version have the fix?** A higher number isn’t enough to know, and one that looks old isn’t either.
3. **Is what’s running already the new one?** Changing a file doesn’t change the program that was already going.

One answer doesn’t settle the others. This reading covers the first.

## One signature and two hashes

A **package** is a `.deb` file with a program and its installation instructions. In Debian they’re installed by `apt`, which downloads them from a **repository**: a site with the packages and their lists.

Debian’s `.deb` files don’t usually carry a signature of their own. What gets signed is a list, and from there you reach each package through **hashes**. A hash, such as SHA-256, is a number calculated from the contents of a file: if one letter changes, it comes out different.

| File | What it has | How it’s checked |
| --- | --- | --- |
| `InRelease` | The hash of each `Packages` list | With its **signature**, which comes in the same file |
| `Packages` | Name, version and hash of each package | Its hash has to be in `InRelease` |
| `sudo_….deb` | The program | Its hash has to be in `Packages` |

The **digital signature** is made with a private key, which Debian keeps, and is verified with the public key that pairs with it. Debian’s public keys have been on your machine, in `/usr/share/keyrings`, since you installed it.

`apt` walks this chain on its own. In Debian 13 it hands the signature check to a program called `sqv`. In the practice you’ll use it by hand.

## A worked case

Fictional case. Ofelia looks after the server of a beekeepers’ cooperative. She downloads the lists and a package from a **mirror**, a copy of the repository kept by another organization. Someone with access to that mirror changed the package. Where does the chain break?

1. **They changed only the `.deb`.** Its hash is no longer the one `Packages` gives. It breaks there.
2. **They changed `Packages` too**, so that it matches. Now the hash of `Packages` isn’t the one `InRelease` gives. It breaks one step earlier.
3. **They changed `InRelease` too.** The signature no longer verifies, because the signed text was different. Making a new signature takes Debian’s private key, which the mirror doesn’t have.

That’s why one signature is enough for thousands of packages, and why you can download from someone else’s mirror.

## What exactly is signed

`InRelease` is plain text with two markers. The signed part is between the first marker and the signature block:

```text
-----BEGIN PGP SIGNED MESSAGE-----
Hash: SHA256

Origin: Debian
Label: Debian
…
-----BEGIN PGP SIGNATURE-----
…
-----END PGP SIGNATURE-----
```

Anything someone writes **before** the first marker isn’t part of what was signed. Spaces at the end of a line don’t count either. That’s why, after checking the signature, you should use the text that came out verified, not the whole file.

## What the signature doesn’t say

- **That the program has no flaws.** It says who published the list and that nobody changed it. In March 2024 malicious code was discovered in `xz`, placed in the files the original project published. Debian announced that those versions had reached its testing branches, `testing` and `unstable`. The chain we’re talking about was working: it delivered, unchanged, what Debian had packaged.
- **That it’s the latest list.** A mirror that has fallen behind delivers an old index with a good signature. That’s why some indexes carry an expiry date, `Valid-Until`.
- **That the package comes from whoever you want.** When you add someone else’s repository, you add their key too. From then on, their packages pass just as well.
- **That the installed files are still the same.** What’s checked is what gets downloaded. Afterwards, anyone with administrator permissions can change them.

Before the check, cover the table and say from memory which file carries the signature and how you get from there to the `.deb`.

> **Source:** the chain from the signature to the hashes, and that packages aren’t usually signed, adapted from [The Debian Administrator’s Handbook, §6.6](https://debian-handbook.info/browse/en-US/stable/sect.package-authentication.html), by Raphaël Hertzog and Roland Mas, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/). Changes: paraphrase, our own table and case. What the chain protects, and that trusting a repository isn’t trusting its packages to be free of malicious code, from [apt-secure(8)](https://manpages.debian.org/trixie/apt/apt-secure.8.en.html). That `apt` uses `sqv`, from the dependencies of [its package in Debian 13](https://packages.debian.org/trixie/apt). Spaces at the end of a line, from §7.2 of [RFC 9580](https://www.rfc-editor.org/rfc/rfc9580.html#section-7.2). The `xz` case, from the advisory [DSA-5649-1](https://lists.debian.org/debian-security-announce/2024/msg00057.html). What `Valid-Until` is for, from [sources.list(5)](https://manpages.debian.org/trixie/apt/sources.list.5.en.html). These five are only linked.
