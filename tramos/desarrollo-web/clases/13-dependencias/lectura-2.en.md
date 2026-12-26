---
original: 0d7fac7e473f
---
# The same file, again

## Three steps, three different problems

The community kitchen wants the computer in the kitchen and the one in the office to have the same thing. The list of what has to be installed goes in a text file, called `requirements.txt` by custom. It can be made stricter and stricter:

| Step | What it solves | What it still leaves open |
| --- | --- | --- |
| Pin **all** the versions with `==` | Tomorrow’s installation bringing in a new version without notice | Whether the file that arrives is the same one: pip trusts the index |
| Add the **hash** of each file | A different file arriving with the same name and version | The index not answering, or there being no internet |
| Keep the packages in a **folder** | Installing offline | Whether it works on another system: some packages have one file for each |

That folder keeps the files pip downloaded, to install them again. It isn’t the same as copying an environment that’s already installed: an environment holds paths from its own computer and isn’t made to be moved.

A **hash** is a number calculated from the contents of a file. With SHA-256, the algorithm pip uses unless told otherwise, it’s 64 digits and letters. If a single byte changes, the result is different. A list that’s pinned and has hashes looks like this:

```text
Jinja2==3.1.6 \
    --hash=sha256:85ece4451f492d0c13c5dd7c13a64681a86afae63a5f347908daf103ce6d2f67
MarkupSafe==3.0.4 \
    --hash=sha256:8e124f974786f831d6043728e38296969d3579db8896fe004682f5758e613581
```

The backslash `\` says the line continues below. When installing, pip calculates the hash of each file it receives and compares it with the one written down.

## All or nothing

With a single `--hash` in the list, pip goes into hash-checking mode and demands one **from every package**, including the dependencies the list doesn’t name. The documentation explains why: other code could slip in through the one package without a hash, so a half-done list looks more like a mistake than like protection. Since pip 26.2 there’s an option to turn that demand off; it isn’t used in this class.

pip is strict about the version too: in that mode, every package has to be pinned, with `==` or with the address of a file.

## One package, several files

Jinja2 is written in Python and publishes one file that works on every system. MarkupSafe includes a compiled part: it has one file for each combination of system and Python version. That’s why there can be **several `--hash` for the same package**, and it’s enough for one to match. If the list has only the Linux one, on Windows pip will stop, even though nobody has touched anything.

## What the hash assures and what it doesn’t

- **It assures** that the file is, byte for byte, the same one that hash was calculated from.
- **It doesn’t assure** that the package is good. A package with a flaw, or one made with bad intentions, has its hash too.
- **It doesn’t say who calculated the hash, or from which file.** If the file had already been changed when you wrote it down, from then on it will always match. That’s why it’s worth comparing it with the one the index publishes, and being wary of copying the one pip shows in an error: it belongs to the file it has just received.

There’s another limit, less well known. **pip checks what it’s about to install, not what’s already installed.** If the environment has that version, it answers `Requirement already satisfied` and doesn’t look at the hash. For the check to count, you install in an empty environment.

## Fill in the gaps

A library is preparing its list. Think about what goes in each `…`. The first reason is written for you.

1. The list names only the packages the program imports, with `==`. That isn’t enough, because the transitive dependencies are left unpinned and each installation can bring different ones.
2. They add the hash to one of the seven packages. When installing in an empty environment, pip … because …
3. Someone tries the list on their usual computer, which already has those versions, and there are no errors. That … that the hashes match, because …

> **Source:** the three steps and what each one solves, adapted from [Repeatable Installs](https://pip.pypa.io/en/stable/topics/repeatable-installs/); hash-checking mode, why it demands every hash and the several per package, from “Hash-checking Mode”, “Additional restrictions” and “Multiple hashes per package”, in [Secure installs](https://pip.pypa.io/en/stable/topics/secure-installs/), both by the Python Packaging Authority, [MIT](https://github.com/pypa/pip/blob/main/LICENSE.txt). Changes: summary and our own examples. The hashes are the ones PyPI publishes for the Jinja2 file and for the MarkupSafe one on Linux x86-64 with Python 3.12. What happens on Windows, with one hash missing and with what’s already installed was checked in the lab’s test, with pip 24.0.
