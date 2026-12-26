---
original: 53c85075a010
---
# Solution: the dependency guide

The wrong ones are **3**, **6** and **8**.

## The three wrong ones

**3. It installs none.** With a single hash in the list, pip demands one from every package and ends with an error. **Evidence:** in part 4, the `aparte` folder was left empty, and the documentation calls it “all-or-nothing”. **Smallest test:** in an empty environment, install with `sin-uno.txt` and run `pip freeze`: it shows nothing. **What it took:** reading whether the output ends in `ERROR` or in `Successfully installed`.

**6. What’s already installed isn’t checked again.** pip sees the version, answers `Requirement already satisfied` and looks at no file. **Evidence:** in part 4, `sin-uno.txt` went through without an error in `venv-2`. **Smallest test:** in a copy of the list, change one hash to 64 zeros and install twice: in the full environment it ends well; in an empty one, `DO NOT MATCH THE HASHES`. **What it took:** asking which file it could have compared.

**8. The last digit changes answers too.** **Evidence:** the two outputs of `mirar.py` without touching `app.py`: the 5000-digit number went from 500 to 404, and the 600 kB form, from 413 to 422. **Smallest test:** run `mirar.py` in `venv-2` and in `venv-3`, with the earlier `app.py`. With the limit in place one difference remains, the number’s. **What it took:** reading the notes and not the number.

## The correct ones that look like them

- **1 and 2** are both correct, and they’re about different things: which version arrives and which file arrives.
- **4** is correct. A package having several hashes doesn’t contradict each package needing its own.
- **5** is correct: it recognizes the file, it doesn’t judge it. Statement 6 fails somewhere else: in when the comparison is made.
- **7** is correct, and it looks like 8: both say “it changes nothing for us”. Statement 7 gives a reason that can be checked, by looking for `session` in the code. Statement 8 deduces it from a number.
- **9** is correct: Git brings the file back; the environment isn’t in Git.

Shortcuts don’t work: there are pairs where both are correct, 3 has no partner, and the wrong ones are neither the longest nor the shortest.

> **Source:** “Hash-checking Mode”, in [Secure installs](https://pip.pypa.io/en/stable/topics/secure-installs/), by the Python Packaging Authority, [MIT](https://github.com/pypa/pip/blob/main/LICENSE.txt), and the change notes for [Flask](https://flask.palletsprojects.com/en/stable/changes/) and [Werkzeug](https://werkzeug.palletsprojects.com/en/stable/changes/), by Pallets, BSD-3-Clause. The case is our own.
