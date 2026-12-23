---
original: f644c6c7ed11
---
# A program also takes commands

## The shell in the middle

When Tomás finishes, he prints a label with the repair’s title. Another program makes it, and the workshop calls it like this, in a cut-down version:

```python
orden = f'python3 etiquetador.py --numero {numero} "{titulo}"'
subprocess.run(orden, shell=True)
```

`subprocess` is Python’s module for calling other programs. With `shell=True`, the text goes first to the shell, which reads it whole and decides what to run. The title is pasted in there.

`Pantalla de 6" partida` (“Cracked 6" screen”) is an ordinary title. Its quote closes the one the program opened, and the shell can no longer read the command. `$(touch marca.txt)` is worse: between `$(` and `)` the shell expects a program, runs it and puts the result in its place. `touch marca.txt` only creates an empty file, and it is enough to see that **something nobody programmed was run**.

The double quotes do not stop it. In a Bash script, `"$carpeta"` is safe because the shell has already read the command when it puts the value in. Here Python pasted the title **before**: the shell receives a single text and does not know which part was the title.

## A list instead of a text

`subprocess.run` also accepts a list: the program and its arguments, one per place.

```python
subprocess.run([sys.executable, "etiquetador.py", "--numero", str(numero), titulo])
```

`sys.executable` is the Python that is running. `str` turns the number into text, because all arguments are text. Without `shell=True`, Python calls the program directly. There is nobody to read `$(`, `;` or the quotes: the title arrives whole, in its place.

**A list on its own guarantees nothing** if the first program is a shell. `["sh", "-c", "..." + titulo]` pastes the data into a command again.

On Windows there is an exception: `.bat` and `.cmd` files may end up in a shell even if you pass a list. The Python documentation warns about it.

## The second reader

One title is left: `--copias=99`. With the list, nothing extra is run. But the label program has an option `--copias` (copies), and it receives an argument written the same way. Out come 99 labels with no title. This is **argument injection**: the data did not call another program, and it changed what this one does.

Many programs accept `--` as a special argument. It means “the options end here; what follows is data”:

```python
[sys.executable, "etiquetador.py", "--numero", str(numero), "--", titulo]
```

The title arrives as it is, even if it starts with a hyphen. Not every program understands it: you have to look at each one’s documentation and try it. Python programs that use `argparse`, like this one, do.

Notice how many readers there were: the shell and the program. One is taken out, and the other is told where the command ends.

Before all that, one question: do you need to call another program at all? If Python already comes with a function that does it, there is no command to build.

## What the agent proposes

The workshop has an agent that turns “show me the cheap ones” into a filter:

```python
{"campo": "costo", "operador": "<", "valor": "10000"}
```

`campo` is the field, `operador` the operator and `valor` the value. It is convenient to paste the three parts into the query. Who wrote them? A model, which may have made a mistake or repeated something it read in a repair’s title, written by another person. It does not matter which of the two: it is someone else’s text, and it is treated as such.

Asking the agent “not to send anything dangerous” separates nothing. What separates is in your program, and you already know the pieces. Look at the three parts and decide which one can travel as a parameter and which ones are chosen from a list. You will write it in the practice.

## If it cannot be separated yet

Having the account the program uses for the database only read what it needs, or the process unable to write in other folders, **limits the damage**. It does not fix the cause: the data is still read as a command. Both go in, and one does not replace the other.

## To take away

- There is injection when someone else’s data is read as part of a command. Ask who reads it, which part is someone else’s and whether it travels separately.
- Values go as parameters. Columns and operators are chosen from a list written by you.
- Data that is stored, or proposed by an agent, is still someone else’s. It is separated where it is used.
- When calling a program: a list of arguments, no shell, and `--` before the data if the program accepts it.

> **Source:** avoiding calling another program, separating the arguments, argument injection, `--` and limiting permissions, adapted from the [OS Command Injection Defense Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/OS_Command_Injection_Defense_Cheat_Sheet.html), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.en). Changes: summary, translation and our own examples. What `shell=True` does and the Windows exception, from “Security Considerations” in [subprocess](https://docs.python.org/3/library/subprocess.html#security-considerations); `--` in `argparse`, from its [documentation](https://docs.python.org/3/library/argparse.html); both by the Python Software Foundation, link only. The case and the programs are our own.
