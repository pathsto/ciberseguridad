---
original: 0218de3afec8
---
# The same, different, or I couldn’t look

## A script that only looks

A review script compares each row with the machine and shows the differences. It fixes nothing. There are two reasons:

- **What it finds is evidence.** If it deletes an account the moment it sees it, what that account was and how long it had been there are lost.
- **A difference isn’t always a problem.** A person decides that, with the written decision alongside.

That’s why, for each difference, it shows both halves: what was expected and what was observed. “Different: Jacinta’s key” forces you to look everything up again.

## The third answer

This is a program that asks whether the file with someone else’s SSH keys exists. An ordinary account runs it, and the file **does exist**. It’s real output, from a Debian 13:

```text
$ python3 -c 'import os; print(os.path.exists("/home/dardo/.ssh/authorized_keys"))'
False
```

Here `False` doesn’t mean it doesn’t exist. It means it couldn’t get into the folder. A script that reads that as “has no keys” will say everything’s fine, precisely where it didn’t look.

An answer was missing. There are three:

| Answer | What it means | What to do |
| --- | --- | --- |
| The same | I looked, and it’s as decided | Nothing |
| Different | I looked, and it’s some other way | Decide what to do |
| **I couldn’t check** | I didn’t look, and this is the reason | Solve the reason and run it again |

The third isn’t a script error: it’s information. A report with even one row like that can’t end in “all fine”.

## Where an “it’s fine” slips in

Permission is the most common reason, and not the only one:

| What was written | What it hides |
| --- | --- |
| `2>/dev/null` | Every error message, “permission denied” included |
| `journalctl -q`, and also `-o cat` | The warning that there are messages this account can’t read |
| `os.path.exists(...)` or `[[ -f ... ]]` | The difference between “doesn’t exist” and “couldn’t get in” |
| Comparing with an `apt` list from two months ago | That the latest version is no longer known |

The last one has nothing to do with permissions. The command works fine and the answer is old: that couldn’t be checked either.

## In the program

In Python, when something fails an **exception** is raised: the program drops what it was doing and leaves the function, unless someone catches it. The lab uses one of its own, `NoPude` (“I couldn’t”):

```python
try:
    visto = area(e)
except NoPude as motivo:
    print(f"  NO PUDE    {motivo}")
```

`try` attempts something. If a `NoPude` comes up inside, it carries on at `except` and shows the reason. The function that looks doesn’t have to do anything: if it couldn’t, it lets the exception through.

**Now you complete it.** An ordinary account runs the review of the factory’s server. The first row is worked out:

| What it looks at | What happened | Answer |
| --- | --- | --- |
| `jacinta`’s keys | “Permission denied” when reading that folder | I couldn’t check. Permission is missing |
| The keys of `remera`, a test account | It could get into the folder, and the file doesn’t exist. What was decided is that it had none | … |
| Whether any packages are held | The command answered with an empty list. What was decided is none | … |
| The log of the `moldes` service, with `journalctl -o cat` | It showed nothing and finished without an error. That account can’t see other accounts’ messages | … |

> **Source:** that `os.path.exists` can return `False` if permission is missing, even though the path exists, from the [Python documentation](https://docs.python.org/3/library/os.path.html#os.path.exists); what `-q` silences, from [journalctl(1)](https://manpages.debian.org/trixie/systemd/journalctl.1.en.html). They’re only linked. The output, and that `-o cat` gives no warning either, are from a test of our own on Debian 13, on 23 December 2026. The cases are our own.
