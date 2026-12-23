---
original: 354d91ae9b29
---
# The filter and the new row

The lab for class 4 of Software and web development. You need a browser, a text editor and Python 3.10 or later. No `sudo`, no connection, no server and nothing to install. The cases and the data are fictional. The files keep their names and messages in Spanish; the practice explains them.

1. Copy the files in `inicial/` to a folder of your own, for example `web04`, and work there. The practice says what each one is.
2. Do the comparison between `comparar.py` and `comparar.js`.
3. Complete the filter in `arreglos.js` and write, at the end, the program that adds a row.
4. Run `sh check.sh FOLDER`. Without `sh`, for example on Windows: `py comprobar.py FOLDER`.

The checker copies your `arreglos.js` to a temporary folder, opens `pruebas.html` there in Chrome, Chromium or Edge, without a window, and shows the result. It does not change your files or use the network. If it does not find a browser, it tells you so: open `pruebas.html` with yours, which runs the same tests and shows the result at the bottom. With the environment variable `NAVEGADOR` you can tell it which one to use.

It looks at what happens on the page, not at how it is written: it accepts any program that does what the practice asks for. Each line starts with `bien` (fine), `FALLA` (failure) or `MIRÁ` (look). `MIRÁ` is not a failure: it tells you that you used `innerHTML`, and that it is worth checking where the text comes from. It does not test how the page looks, or with the keyboard, or what a server would do.

Maintenance: `sh probar.sh` takes the program published in the class and checks that `check.sh` accepts it, along with other valid versions, and rejects the ones that do not comply. If it finds Chrome or Firefox with its WebDriver program, it also uses the page there and compares what it saw with what the solution says; if it does not find them, it says so. It has the answers: do not use it as a reference for the exercise.
