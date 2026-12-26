---
original: 6704af5a7724
---
# Where the hash comes from

## The message that offers the answer

The workshop’s file is missing one hash, the one for `taller-textos`. Someone installs from the mirror and pip answers this, shortened:

```text
ERROR: Hashes are required in --require-hashes mode, but they are missing from
some requirements. [...] Add lines like these to your requirements files to
prevent tampering.
    taller-textos==1.0.3 --hash=sha256:7bf9860a...
```

It looks like the solution: copy that line. But pip computed that hash **from the file it has just found on the mirror**. If the mirror holds a changed package, copying the line approves it, and from then on pip will reject the good one.

The hash a tool gives you answers “which file is this?”. It does not answer “is it the one I want?”. For that, before writing it down, someone has to decide why they trust **that** file. For example:

- they downloaded it from the place where the project publishes, not from the mirror they want to check;
- they compared the hash with the one the project shows somewhere else;
- they looked at what changed since the previous version.

None of these proves that the package is good. They leave a record of what it was compared with, and a later change shows.

## When it does not match

With all four hashes in place, the changed file gives a different error:

```text
ERROR: THESE PACKAGES DO NOT MATCH THE HASHES FROM THE REQUIREMENTS FILE. [...]
        Expected sha256 08b33338...
             Got        7bf9860a...
```

`Expected` is what your file says. `Got` is what arrived. pip does not know which one is right: it knows they are different. There are several explanations:

| What happened | How to tell |
| --- | --- |
| You changed the version and left the old hash | You see it in your own change |
| It is the same version, built for another system | The file has another name. That version can carry several hashes, one per file |
| The file was damaged while downloading | Downloaded again, it matches |
| Someone changed the package | Same file name, different content, and it stays that way when you repeat |

The first three have an explanation you can check. Until you have one, **you do not install and you do not touch the hash**. Copying `Got` over `Expected` makes the message disappear, and the control with it.

## The environment that already had it

To test without mixing things up, Python uses **virtual environments**: folders where packages are installed, separate from each other and from the system’s Python.

Suppose an environment where the changed `taller-textos` was already installed. Now you add the hashes and repeat the installation right there, from the good folder. pip looks at what is there, finds `taller-textos` 1.0.3 and answers:

```text
Requirement already satisfied: taller-textos==1.0.3
```

It finishes without an error. **It compared no hash**: there was already something with that name and that number, and it did not look for the file. The changed package is still there.

The hash is checked when installing, not afterwards. Two rules follow:

- To test a fix, use a new ____.
- What was installed before there were hashes is not approved by having added them.

Think about which word goes in the gap and why repeating the command is not enough.

## What gets fixed and what remains

The cause was that the workshop’s file left open the question “which 1.0.3?”. The hash closes it. Reviewing from time to time who can write to the mirror helps too, and does not replace the hash: it makes a change less likely, but does not reveal it.

> **Source:** what `--require-hashes` is for, that it shows the hash of what it downloaded, and that a version can have several, adapted from “Hash-checking Mode” in [Secure installs](https://pip.pypa.io/en/stable/topics/secure-installs/), by the pip developers, [MIT](https://github.com/pypa/pip/blob/main/LICENSE.txt) licence. Changes: summary, translation and our own examples. The messages are pip’s, shortened; the lab’s automated test produces them again, including the `already satisfied` one. The table and the rules are our own.
