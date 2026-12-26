---
original: ff239a981d1d
---
# Changing version for a reason

## What’s pinned gets old

A pinned list doesn’t change on its own. That’s the advantage, and also the cost: the fixes each project publishes don’t arrive on their own either. Updating becomes a decision of yours, with a date and a reason.

The **change notes** (*changelog*, *changes* or *release notes*) say what each version brings. They’re long and they talk about things your program doesn’t use. For each line, three questions:

1. **Do we use that?** Look for it in the code: a function, an option, a data type.
2. **Which request or which piece of data shows it?** If you can’t name one, you haven’t understood the line yet.
3. **Does any test look at it?** If not, the change can go through without anything warning you.

The number doesn’t answer those questions. Many projects change only the last digit when they fix errors, and a fix also changes what the program answers. It can also take away something you were using without knowing it.

## An example

Fictional case. A plant nursery has a Flask application with a route, `/plantas/<int:numero>`. It’s thinking of moving Werkzeug, the package that receives HTTP requests for Flask, from 3.1.8 to 3.1.9. In the notes there’s a line about the `int` converter: it returns 404 instead of 500 when the value is longer than a Python maximum, which is 4300 digits by default.

- Does it use it? Yes: `<int:numero>` is that converter.
- Which request shows it? `/plantas/` followed by 5000 digits. Before, 500: the server failed. After, 404: that plant doesn’t exist.
- Does a test look at it? None does. If the nursery cares, it can write one.

It’s an improvement, and it doesn’t force any change. Another line in the same notes is about how *basic auth* is read, a way of sending a username and password with each request. The nursery doesn’t use it: that line doesn’t affect it.

## The order

1. **A branch.** `git switch -c update` creates a separate line. If it goes wrong, `main` stays as it was.
2. **A new environment.** The old one stays intact, for comparing.
3. **The tests, before touching the code.** Whatever fails is the effect of the update and of nothing else.
4. **The decision**, if something failed: adapt the code, stay on the old version for now and write down why, or change what was promised. Changing the test so that it passes comes last, and only if the promise really changed.
5. **One commit** with the versions, the hashes and the code that update forced you to touch. A commit saves a state of the files with its reason: if you have to go back tomorrow, everything goes back together. Anything else goes in another one.

## Git doesn’t change the environment

The packages aren’t in Git: they’re in the environment’s folder. When you switch branches or undo a commit, the `requirements.txt` **file** goes back. What’s installed stays the same until you install again. You can end up with a mix nobody tested: the old code with the new packages. That’s why the environment is built again from the list, and `pip freeze`, which shows what’s installed with its versions, is useful for comparing.

## To decide without help

Fictional case: a community radio station has its list pinned, with hashes. Decide what to do and what you’d look at. The reading doesn’t solve it.

- All the tests pass with the new version of a date library. The notes say the format it writes the month in has changed. No test looks at a date.
- The update’s commit also brings in a new color for the page.
- One line in the notes says “improves performance”. The person updating writes it down as the reason.

## To take away

- You ask for one package and several arrive. Pinning one doesn’t pin the others.
- `==` chooses the version; the hash recognizes the file; the folder saves you from depending on the connection. None of them says the package is good.
- A list counts once it has been installed in an empty environment.
- You update for a reason: notes read, a request that shows it, tests and a single commit.

> **Source:** the lines about Werkzeug 3.1.9, summarized from [Changes](https://werkzeug.palletsprojects.com/en/stable/changes/), by Pallets, [BSD-3-Clause](https://github.com/pallets/werkzeug/blob/main/LICENSE.txt). The maximum of 4300 digits, from [Integer string conversion length limitation](https://docs.python.org/3/builtins/stdtypes.html#integer-string-conversion-length-limitation), by the Python Software Foundation, link only. `git switch` and single-reason commits, from class 3. The case, the three questions and the order are our own. The 500 and the 404 were checked in the lab’s test.
