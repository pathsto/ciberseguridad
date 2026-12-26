---
original: 6704af5a7724
---
# Where the hash comes from

## The message that offers the answer

Back to the choir from the opening question. Its list is missing one hash, the one for `carteles-coro`. Someone installs from a mirror and pip answers this, shortened:

```text
ERROR: Hashes are required in --require-hashes mode, but they are missing from
some requirements. [...] Add lines like these to your requirements files to
prevent tampering.
    carteles-coro==1.2.0 --hash=sha256:c41d77e0...
```

It looks like the solution: copy that line. But pip computed that hash **from the file it has just found on the mirror**. If the mirror holds a changed package, copying the line approves it, and from then on pip will reject the good one.

The hash a tool gives you answers “which file is this?”. It does not answer “is it the one I want?”. For that, before writing it down, someone has to decide why they trust **that** file. For example:

- they downloaded it from the place where the project publishes, not from the mirror they want to check;
- they compared the hash with the one the project shows somewhere else;
- they looked at what changed since the previous version.

None of these proves that the package is good. They leave a record of what it was compared with, and a later change shows.

## When it does not match

With all the hashes in place, a changed file gives a different error:

```text
ERROR: THESE PACKAGES DO NOT MATCH THE HASHES FROM THE REQUIREMENTS FILE. [...]
        Expected sha256 5a9e02b6...
             Got        c41d77e0...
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

Suppose an environment where the changed `carteles-coro` was already installed. Now you add the hashes and repeat the installation right there, from a folder with the good file. pip looks at what is there, finds `carteles-coro` 1.2.0 and answers:

```text
Requirement already satisfied: carteles-coro==1.2.0
```

It finishes without an error. **It compared no hash**: there was already something with that name and that number, and it did not look for the file. The changed package is still there.

The hash is checked when installing, not afterwards. Two rules follow:

- To test a fix, use a new ____.
- What was installed before there were hashes is not approved by having added them.

Think about which word goes in the gap and why repeating the command is not enough.

## What gets fixed and what remains

The cause was that the list left open the question “which 1.2.0?”. The hash closes it. Reviewing from time to time who can write to the mirror helps too, and does not replace the hash: it makes a change less likely, but does not reveal it.

> **Source:** what `--require-hashes` is for, that it shows the hash of what it downloaded, and that a version can have several, adapted from “Hash-checking Mode” in [Secure installs](https://pip.pypa.io/en/stable/topics/secure-installs/), by the pip developers, [MIT](https://github.com/pypa/pip/blob/main/LICENSE.txt) licence. Changes: summary, translation and our own examples. The messages are pip’s, shortened. The package and the hashes in these examples are made up; the lab’s automated test produces the same messages with the packages in the practice. The table and the rules are our own.
