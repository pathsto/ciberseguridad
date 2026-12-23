---
original: f80e1818d4a9
---
# Solution: the application’s guide

The wrong ones are **3**, **5** and **7**.

## The three wrong ones

**3. It gives 405, not 404.** The address has the form of a route; what doesn’t match is the method. **Evidence:** in part 5, `405 METHOD NOT ALLOWED` arrived, with `Allow` and the methods it does accept. **Smallest test:** `python pedir.py POST /arreglos/7`. The difference is useful: a 404 sends you to check the address, and here the address is fine. **What was needed:** separating the two comparisons Flask makes, the form and the method.

**5. The code doesn’t come from the text.** If the function returns a page and nothing else, Flask answers 200. **Evidence:** in the vet’s code, `ver_turno` returns `no-esta.html` and appointment 70 gave 200, whether it’s there or not. **Smallest test:** in `ver_arreglo`, change the `abort` to `return "Ese arreglo no está"`, start the server again and request `/arreglos/99`: 200 arrives. Afterwards, leave it as it was. **What was needed:** asking who chooses the code.

**7. It’s the other way round.** If the signs can be read, the browser received them as text: the template escaped them. **Evidence:** the HTML of `/arreglos/12` says `&lt;b&gt;`. In `/pegado/12`, where nobody escaped, the signs can’t be read and SALIDA is in bold. **Smallest test:** `python pedir.py GET /arreglos/12`. Whoever follows this sentence will “fix” the template with `|safe`, and that does break something. **What was needed:** looking at what arrived and not only at what’s seen.

## The correct ones that look like them

- **1 and 2** talk about the 404s and both are correct. They’re told apart by the text: only the one for `/arreglos/99` carries the function’s `description`.
- **4** is correct: what changes is the data the function passes to it.
- **6** looks like 7 and is correct: escaping happens when the page is built, and the data stays as it was written.
- **8** is correct for the practice’s server. Debug mode restarts it by itself, but it opens the debugger.
- **9** is correct. To see it, with the environment activated, `python -c "print(open('../README.md', encoding='utf-8').readline())"` reads a file from outside the folder.

Shortcuts don’t work: there are pairs with both correct, 5 has no partner and the wrong ones are neither the longest nor the shortest.

> **Source:** that a function returning text answers 200, from “About Responses”, and that templates escape by themselves, from “Rendering Templates”, in [Quickstart](https://flask.palletsprojects.com/en/stable/quickstart/), by Pallets, [BSD-3-Clause](https://github.com/pallets/flask/blob/main/LICENSE.txt). The case is our own.
