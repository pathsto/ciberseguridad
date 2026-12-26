---
original: 292641603e64
---
# Asking for one and getting several

## What nobody wrote

Fictional case. A community kitchen puts its menu together with a small program, and the program uses Jinja2, which fills in templates. Whoever installs it writes a single name:

```sh
python -m pip install Jinja2==3.1.6
```

A **package** is other people’s code, prepared to be installed. **PyPI** is the public index where Python’s are published, and **pip**, the program that downloads and installs them. `==3.1.6` asks for that version and no other. Everything goes into a virtual environment, a folder with its own Python and its own packages, so that it doesn’t mix with the rest.

`pip list` shows what ended up there:

```text
$ python -m pip list
Package    Version
---------- -------
Jinja2     3.1.6
MarkupSafe 3.0.4
pip        24.0
```

`pip` was already there: it came with the environment. MarkupSafe is new, and nobody asked for it. Who brought it? `pip show` says so:

```text
$ python -m pip show Jinja2 MarkupSafe
Name: Jinja2
Version: 3.1.6
[…]
Requires: MarkupSafe
Required-by:
---
Name: MarkupSafe
Version: 3.0.4
[…]
Requires:
Required-by: Jinja2
```

`Requires` lists the packages this one needs. `Required-by`, the ones that need it, among those installed. It reads like this: the program asked for Jinja2, and Jinja2 asked for MarkupSafe.

- **Direct dependency:** the one your program asks for. Here, Jinja2.
- **Transitive dependency:** the one another dependency brings. Here, MarkupSafe.

The kitchen’s program never names MarkupSafe. Even so, its code runs on that computer, with the same permissions as everything else.

## What each one is for

Before removing or changing a package, it helps to know what it does. MarkupSafe is for replacing the characters HTML would take as tags. With that replacement, if a dish is called `<b>Stew</b>`, the page shows those characters and it doesn’t come out in bold. Jinja2 doesn’t do it unless someone asks for it, with `autoescape=True`; Flask asks for it for `.html` templates. The kitchen’s program needs the package either way, even though it never mentions it: without it, Jinja2 doesn’t start.

The place to find out is the documentation of whoever asks for it. `pip show` also gives a `Summary`, one line long, which helps you get your bearings.

## Who chose the version

The person wrote `==3.1.6` for Jinja2. And `3.0.4`, where did that come from? Jinja2 3.1.6 asks for `MarkupSafe>=2.0`: **any version from 2.0 on**. With that condition, pip chose the newest one that would do on the day of the installation.

That means the same command can install something else later on. If MarkupSafe 3.0.5 comes out tomorrow, whoever installs tomorrow gets it. Both people wrote the same thing, and both will say “I have Jinja2 3.1.6”. It’s true, and it isn’t enough to say they have the same thing.

Pinning the direct dependency **doesn’t pin the transitive ones**. In the next reading, how to pin them all.

> **Source:** what `Requires` and `Required-by` show, from [pip show](https://pip.pypa.io/en/stable/cli/pip_show/); that `==` asks for an exact version and that the transitive ones have to be pinned too, from “Pinning the package versions”, in [Repeatable Installs](https://pip.pypa.io/en/stable/topics/repeatable-installs/), both by the Python Packaging Authority, [MIT](https://github.com/pypa/pip/blob/main/LICENSE.txt). What MarkupSafe does, from “Dependencies”, in [Installation](https://flask.palletsprojects.com/en/stable/installation/), by Pallets, [BSD-3-Clause](https://github.com/pallets/flask/blob/main/LICENSE.txt). That Jinja2 doesn’t do it by default, from [API](https://jinja.palletsprojects.com/en/stable/api/), in the Jinja documentation, and that Flask turns it on, from [Templates](https://flask.palletsprojects.com/en/stable/templating/), both by Pallets, BSD-3-Clause. Changes: summary and our own example. The outputs are from the lab’s test, run in CI on December 26, 2026 with Python 3.12.3 and pip 24.0; `[…]` marks what was cut.
