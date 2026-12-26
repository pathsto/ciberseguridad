---
original: 490b20709b3d
---
# A version is a name

## What you did not write also runs

A fictional case, the same one throughout the class. A workshop repairs phones. A small Python program writes the quote for each repair. It starts like this:

```python
from taller_fechas import sumar_habiles
from taller_importes import mostrar
from taller_plantillas import completar
```

Those three lines bring in **packages**: code that someone else wrote and that somebody installed with `pip`, Python’s installer. From then on they run inside the program, with its same permissions. If the program can read the customers’ data, so can the package.

A package can bring others. `taller-plantillas` uses `taller-textos`, which the program never names. It is an **indirect dependency**. It gets installed all the same and it runs all the same.

## What `==` says

The workshop writes down what to install in a file, `requirements.txt`:

```text
taller-plantillas==2.3.0
taller-textos==1.0.3
```

`==` **pins** the version. It is a good habit: without it, each installation could bring whichever version came out that day. But those lines give a name and a number. They do not say what code is inside.

The number is written by whoever builds the package. A **wheel**, the most common format, is a `.whl` file: a zip with the code and a few details. Two different files can both say `taller-textos`, `1.0.3`.

When can that happen? pip does not always look in the same place. It can use **PyPI**, the public index, or a company’s copy of the packages, which is called a **mirror**, or a folder. In a mirror or a folder, anyone who can write there can replace a file and leave it the same name. It can also be a mistake, with no bad intent.

## The list that travels inside is not enough

Each wheel carries a file, `RECORD`, with the hash of what it holds. A **hash** is a short fingerprint of the content: if one letter changes, the fingerprint changes.

The format says that whoever installs has to compare that list with the content. pip does not: if someone changes the code and leaves the old list, it installs it all the same.

And comparing it would not be enough either. Whoever changes the code can redo the list too, because it is in the same zip. It is as in class 2 of Introduction to security, where the closing hashes were kept apart: **the reference is useful if whoever could make the change cannot write to it.**

## A worked case

The reference has to be on your side, in the file kept with your program:

```text
taller-textos==1.0.3 \
    --hash=sha256:08b3333856d6f26180db822313ed22089dbe4b07c04cd235655cb18350830c5e
```

The backslash `\` says that the line continues below. Let’s read what happens when pip uses it:

1. It looks for a `taller-textos` that says `1.0.3`.
2. It computes the SHA-256 hash of the whole file it found.
3. It compares it with the one in your file. If it is different, it stops and installs nothing.

Whoever changes the package on the mirror can redo `RECORD`. But there is no known way to build another file with this same hash. And if they cannot write to your repository, they cannot correct your `requirements.txt` either.

As soon as one line has `--hash`, pip demands it on all of them, indirect ones included. If one is missing, it does not install. That makes sense: the package without a hash would be the door left open. The `--require-hashes` option asks for the same thing even if the file has none, so it warns you if someone deleted them all.

## What a hash does not say

A match means: **it is the same file that was written down that day**. It does not say the file is good. If it already had a flaw that day, the hash will make sure you always install the flaw.

> **Source:** hash-checking mode, that it is all or nothing, and that a hash that comes from the same index does not protect against a change, adapted from “Hash-checking Mode” in [Secure installs](https://pip.pypa.io/en/stable/topics/secure-installs/), by the pip developers, [MIT](https://github.com/pypa/pip/blob/main/LICENSE.txt) licence. The wheel format and `RECORD`, from [Binary distribution format](https://packaging.python.org/en/latest/specifications/binary-distribution-format/), in the Python Packaging User Guide, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/). That pip does not compare `RECORD` is shown by the lab’s automated test, with pip 24.0. That indirect dependencies count too, from “Description” in [A03:2025 Software Supply Chain Failures](https://top10.owasp.org/2025/A03_2025-Software_Supply_Chain_Failures/), by OWASP, [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/). Changes: summary, translation and our own examples. The case and the packages are made up.
