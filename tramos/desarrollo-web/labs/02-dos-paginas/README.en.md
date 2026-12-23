---
original: f84a2080f1e8
---
# Two pages that make sense and can be used

The lab for class 2 of Software and web development. You need a browser, a text editor and Python 3.10 or later. No `sudo`, no connection, no server and nothing to install. The cases and the data are fictional. The files keep their names and messages in Spanish; the practice explains them.

1. Copy the files in `inicial/` to a folder of your own, for example `web02`, and work there. The practice says what each one is.
2. Write `arreglos.html`, `nuevo.html` and `estilos.css`, and complete the function in `revisar.py`.
3. Do the four tests by hand: without styles, with the keyboard, clicking each label and at 320 pixels.
4. Run `sh check.sh FOLDER`. Without `sh`, for example on Windows: `py comprobar.py FOLDER`.

The checker reads the files and counts. It looks at what the practice asks for: language, `charset`, `viewport`, title, headings, table, fields with their `<label>`, button, style sheet and media query. It also tests `campos_sin_etiqueta` with four cases; to do that, it runs your `revisar.py`. It accepts a label tied with `for` or one that wraps its field.

Each line starts with `bien` (fine), `FALLA` (failure) or `MIRÁ` (look). `MIRÁ` is not a failure: it tells you there is something that can only be decided by looking. The checker does not open a browser, so it does none of the four tests and does not notice two swapped labels.

Maintenance: `sh probar.sh` builds the pages published in the class, in Spanish and in English, and checks that `check.sh` accepts them, along with other valid versions, and rejects the ones that do not comply. If it finds Chrome or Firefox with its WebDriver program, it also uses them there and compares what it measured with what the solution says; if it does not find them, it says so. It has the answers: do not use it as a reference for the exercise.
