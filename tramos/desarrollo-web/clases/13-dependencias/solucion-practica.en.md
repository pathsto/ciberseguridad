---
original: 148e73901344
---
# A reference solution

There’s more than one correct solution. Compare reasons and results, not lines. The outputs are from the lab’s test, run in CI on December 26, 2026 with Python 3.12.3 and pip 24.0.

## 1. Read and prepare

- With the versions pinned and no hashes, pip trusts the place it downloads the packages from and the connection’s certificate chain. It also counts on nobody changing a file without changing the version; the page notes that PyPI protects against that.
- The sentence: “Specifying `--hash` against any requirement will activate this mode globally”. A single hash turns on the check for all of them.
- There are seven packages. Nobody promises that the versions will match `en-uso.txt`.

## 2. Count and ask why

In this run Werkzeug didn’t match: 3.1.9 instead of 3.1.8. pip chose it. Flask 3.1.2 asks for `werkzeug>=3.1.0`, and that day the newest one that met it was 3.1.9. Later on there may be more.

| Package | Requested by | What for, in this application |
| --- | --- | --- |
| Flask | me | Links each address with its function |
| Werkzeug | Flask | Reads the HTTP requests, builds the responses and understands `<int:numero>` |
| Jinja2 | Flask | Fills in the templates |
| MarkupSafe | Flask, Jinja2, Werkzeug | Escapes the text that goes into the HTML |
| itsdangerous | Flask | Signs data, such as the session cookie. This application doesn’t use it |
| click | Flask | Provides the `flask` command. This application adds none of its own |
| blinker | Flask | Internal signals between parts of the program. This application doesn’t use them |

The application not using something doesn’t mean it can be removed: Flask imports those packages anyway. And if Flask stopped requesting MarkupSafe, it would still be there, because of Jinja2 and Werkzeug.

**What this doesn’t show:** that anyone has reviewed those packages.

## 3. Pin, save and repeat

- The MarkupSafe file is the only one that names a Python version and a system. The others end in `py3-none-any`: Python 3, any system.
- The click hash is on the PyPI page. It says your file is the one PyPI publishes. It doesn’t say the code is good, and it’s the same place you downloaded it from: if someone controlled PyPI, they could change both things. What protects you from then on is that the hash is written down on your side.
- The packages don’t go in Git because they’re heavy, they depend on the system and they can be downloaded again. What’s needed to recognize them is in the list. Anyone who needs to install without internet keeps the folder somewhere else.
- `venv-2` ended up with the seven versions in `en-uso.txt`, and the six tests passed.

Your list has a single hash for MarkupSafe, the one for your system. For it to work on others you have to add the hashes of those files: the checker accepts several.

**What this doesn’t show:** that the installation works on another system or with another Python version.

## 4. One hash fewer

- It downloads none. pip ends with an error, names MarkupSafe, and `aparte` is left empty. Deleting the whole line doesn’t work either: Flask requests it anyway, and the error says it’s missing `==`.
- The hash it offers belongs to the file pip has just received. If someone had changed it, it would offer the changed file’s. It’s fine to copy it after comparing it with another source, not instead of comparing it.
- In `venv-2` there’s no error: it answers `Requirement already satisfied`. pip didn’t look at any file again. That’s why the list is tested in an empty environment.
- The two sentences, for example: “It assures that the file is the same one I calculated the hash from. It doesn’t assure that the package is well made, or that the file was the right one when I wrote it down”.

## 5. Update for a reason

| | Does it affect this application? | What shows it |
| --- | --- | --- |
| a | No | `session` doesn’t appear in `app.py` or in the templates |
| b | Only if it runs on Windows | `/static/estilos.css` goes through `safe_join` |
| c | No | It doesn’t use `ProfilerMiddleware` |
| d | Yes | `/arreglos/<int:numero>`, with 5000 digits |
| e | No | It doesn’t read `request.authorization` |
| f | Yes | `POST /arreglos`, with more than 500 kB |

With the new versions and without touching `app.py`, two requests change:

| Request | Before | After |
| --- | --- | --- |
| A 5000-digit number | 500 | 404 |
| A 600 kB form | 413 | 422 |

One test fails, `test_formulario_enorme`: it expected 413 and got 422. **Werkzeug was the one keeping the promise**, with a limit the application never asked for. The new version stopped applying it to this format. The 422 comes from our 2000-character rule: the form is rejected all the same, but only after reading it whole, whatever its size.

The reference decision is to ask for the limit explicitly, in `create_app`:

```python
    app.config["MAX_CONTENT_LENGTH"] = 500_000
```

- A lower number works too, as long as a 2000-character detail fits. With emojis that’s about 24 kB: each one takes four bytes, and in this format each byte is written with three characters. So does a check of your own before each request, one that answers 413.
- Changing the test to 422 makes it pass and breaks the promise.
- Staying on 3.1.8 for a while is a possible decision, if the reason is written down. It wasn’t what the practice asked for.
- That line works just as well with Werkzeug 3.1.8. That’s why saving it in an **earlier** commit is fine too. In a later one it isn’t: there’d be a commit with the test broken in between.

**The 500 that remains** is the application’s. A 30-digit number gets through the converter, and SQLite can’t store an integer that large. Werkzeug’s notes don’t mention that case. It can be fixed in another commit, with a maximum in the route: `<int(max=9223372036854775807):numero>` answers 404.

A possible reason for the commit:

```
Move Flask to 3.1.3 and Werkzeug to 3.1.9

A number thousands of digits long in the address gives 404, not 500.
Werkzeug no longer limits these forms to 500 kB: the limit is now
in app.py, with MAX_CONTENT_LENGTH.
```

If you have to go back tomorrow, `git revert` brings back the versions and the line together. You still have to install again. In the test, the old code on the new environment went back to giving 422 with the 600 kB form: the mix is left with no limit at all.

**What this doesn’t show:** that nothing else changed. The tests and `mirar.py` look at what they look at. Nor does it say which security advisory to deal with first: that’s another task.

## 6. The theater group’s scripts

1. **False.** pip doesn’t check what’s already installed. You can see it in its answer, `Requirement already satisfied`, and check it by installing in an empty environment.
2. **True.** The list has a single hash for MarkupSafe, the one for the Linux file. Windows gets a different file. You add its hash; you don’t remove the others.
3. **False.** Matching PyPI says it’s the published file. A version with flaws also has a hash that matches. You look at the notes for later versions: fixed errors are listed there.
4. **True.** All seven are pinned and have a hash. If a file doesn’t match or isn’t there, pip ends with an error instead of choosing another.
5. **False.** The 800 kB script, which goes in today, will get a 413. A change being an improvement doesn’t mean it won’t break a valid use.

**The lines:** B affects it, and the request is sending the longest script. D matters because of B: it gives a way to solve it. A doesn’t affect it, because they use Python 3.12. Neither does C, because they don’t use `OrderedMultiDict`.

**The test:** send an 800 kB text and check that it’s saved whole. In the lab’s test, a form that size gave 200 with today’s versions and 413 with the ones Ramiro wants.

**The change:** set `app.config["MAX_FORM_MEMORY_SIZE"]` above the longest script, for example at 1 000 000. With that value, the 800 kB one went in and a 1200 kB one gave 413. `MAX_CONTENT_LENGTH` alone isn’t enough: in those versions, the 500 kB limit still applies. The commit holds the list, that line and the test.

It’s also reasonable to look at later versions before deciding. With Flask 3.1.3 and Werkzeug 3.1.9 the script goes in without configuring anything, because the limit no longer applies to that format. But then there’s none, and it’s worth setting one with `MAX_CONTENT_LENGTH`.

> **Source:** the quoted sentence, from “Hash-checking Mode”, in [Secure installs](https://pip.pypa.io/en/stable/topics/secure-installs/), by the Python Packaging Authority, [MIT](https://github.com/pypa/pip/blob/main/LICENSE.txt). What each package is for, from “Dependencies”, in [Installation](https://flask.palletsprojects.com/en/stable/installation/); the options, from [Configuration Handling](https://flask.palletsprojects.com/en/stable/config/); the changes, from the notes for [Flask](https://flask.palletsprojects.com/en/stable/changes/) and [Werkzeug](https://werkzeug.palletsprojects.com/en/stable/changes/), by Pallets, BSD-3-Clause. Changes: summary. The cases are our own.
