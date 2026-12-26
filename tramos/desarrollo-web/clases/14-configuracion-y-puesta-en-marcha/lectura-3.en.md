---
original: 4bb3a46e8f7f
---
# A clean folder and a list

## “It works on my machine”

In your folder there are things the code doesn’t bring: the virtual environment with its packages, the database, your terminal’s variables. Your application works **with all of that**. Whoever receives it has only what you stored in Git.

To see it through their eyes, you **clone** it. `git clone source destination` creates in `destination` a copy of the repository, with its commits. The files Git ignores don’t go, nor do the ones you never stored. Neither do uncommitted changes.

Then you open a **new terminal** and do only what the README says, to the letter. The terminal matters: in the usual one your variables are still set, and a README that forgot to name them would look complete. Each time you have to guess something, a line is missing. You correct it in the source repository, not in the clone, and start again with another clone.

## A server to leave running

`flask run` starts the development server, which Flask’s documentation asks you not to use in production, that is, to give a real service. **Waitress** is a server made for that, written in Python, and it works on Windows, macOS and Linux. That it’s suitable for production doesn’t make the application suitable: the one in the practice lacks, among other things, HTTPS and a full defence against requests made from other sites (CSRF).

```python
from waitress import serve

serve(app, host="127.0.0.1", port=8050)
```

`host` says which of the machine’s addresses it listens on. With `127.0.0.1`, it only answers programs on that same machine. And if you don’t write it, the default value is `0.0.0.0`: **all** the addresses, including the one the rest of the network uses. It’s a default value that gives no warning: in your browser it looks the same.

## Asking it whether it’s all right

A **status route** answers whether the service can work. A person can check it, or a program that keeps watch. If it always says yes, it only proves that the server answers.

To know about the database you have to use it, and **how** you use it matters. In SQLite, `SELECT 1` doesn’t read any table: it answers fine even if the file is empty. Reading a row from a table the application needs says more. If that fails, the answer is **503**, *Service Unavailable*: the server is answering and can’t deliver right now.

The reason doesn’t go in the response. The error page tells whoever is visiting that something failed; the path of the file, the query and the line of the program stay in the server’s terminal.

## Two instances

An **instance** is a copy of the program running with its configuration. The same code can have two at once, each with its database and its port. How do you show that they don’t mix? You change something in one and look at the other.

In the browser there’s a surprise. Cookies are stored by machine name, **without telling ports apart**. If two instances on `127.0.0.1` use a cookie with the same name, signing in to the second overwrites the first one’s. The databases are still separate; what’s shared is the browser.

## To decide without help

Fictional case: a school’s parents’ association runs its raffles with an application like this one. Decide what happens in each situation and what you’d look at to check it. The reading doesn’t solve it.

- The README says “install it and run `servir.py`”. Whoever wrote it tested it in a new clone, in the terminal they always work in, and it worked first time.
- `/estado` answers 200. The raffles page gives a 500 error.
- Two instances have different ports. A raffle is added in one and appears in the other.

## To take with you

- The code is the same everywhere; what changes comes in from outside and is read in one place.
- If something is missing that nobody will notice, the program doesn’t start and says which.
- Reading a value isn’t using it: you check the effect, with both values.
- A README is tested when it’s enough in a new clone, with a new terminal.

> **Source:** Waitress and `host`, from [Waitress](https://flask.palletsprojects.com/en/stable/deploying/waitress/), by Pallets, [BSD-3-Clause](https://github.com/pallets/flask/blob/main/LICENSE.txt), and from [Arguments to waitress.serve](https://docs.pylonsproject.org/projects/waitress/en/stable/arguments.html), by Pylons Project, which is only linked. The 503, from [503 Service Unavailable](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/503), by MDN contributors, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Changes: translation, summary and our own examples. That cookies aren’t separated by port, from [§8.5 of RFC 6265](https://www.rfc-editor.org/rfc/rfc6265.html#section-8.5), and `git clone`, from its [manual](https://git-scm.com/docs/git-clone); both are only linked. The point about `SELECT 1` was checked in the lab’s test.
