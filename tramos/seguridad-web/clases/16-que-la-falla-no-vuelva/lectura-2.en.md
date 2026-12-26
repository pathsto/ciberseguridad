---
original: 53860b81c3fc
---
# A searcher that reads the code

## Searching for text and searching for shape

You already have the cause in one sentence. How do you find it across the whole program?

Searching for a text, for example with `grep`, is quick and sometimes enough. But a text does not know what it is: a function’s name looks the same in a call, in a comment and in a message.

Python can read a program **without running it** and turn it into a tree. The module is called `ast`, for *abstract syntax tree*. Each part of the code is a node:

| In the code | In the tree |
| --- | --- |
| `def ver(numero):` | `FunctionDef`, with `name`, `args`, `decorator_list` and `lineno`, the line number |
| `abort(404)` | `Call`. Its `func` is a `Name`, with the name in `id` |
| `con.execute(...)` | `Call`. Its `func` is an `Attribute`, with the name in `attr` |
| `"SELECT 1"` | `Constant` |

Comments are not in the tree.

## A worked example

Cause: “data pasted into a query”. Shape: a call to `execute` whose first value is not a fixed text.

```python
import ast
from pathlib import Path

for archivo in sorted(Path("taller").rglob("*.py")):
    for nodo in ast.walk(ast.parse(archivo.read_text(encoding="utf-8"))):
        if (isinstance(nodo, ast.Call) and isinstance(nodo.func, ast.Attribute)
                and nodo.func.attr == "execute" and not isinstance(nodo.args[0], ast.Constant)):
            print(f"{archivo.name}:{nodo.lineno}")
```

`archivo` is file, `nodo` is node and `taller` is the workshop’s folder.

1. `rglob` goes through the files in the folder.
2. `ast.parse` builds each one’s tree, and `ast.walk` visits all its nodes.
3. `isinstance` asks what kind each node is. We want the calls to something that ends in `.execute`.
4. If the first value is a constant, nothing is pasted in. If it is not, it shows where.

On the repair workshop used in the practice it says this:

```text
listados.py:33
reparaciones.py:111
reparaciones.py:26
```

They are three places **to look at**, not three flaws. In the first, the order of the list is pasted in, and it was checked beforehand against a fixed list. In the second, the name of a column, which comes from another fixed list. In the third, the query is chosen from a dictionary written in the program. All three are **false alarms**: they have the shape and not the cause.

The searcher cannot know that. It points, and a person decides.

## What to do with a false alarm

If you delete it from the output and carry on, the next person investigates it again. If you change the rule so that it does not bother you, it may stop seeing a flaw. The most useful thing is a short list of **accepted** places, each with its reason. That way the searcher keeps warning about everything else, and the reason can be argued with.

## What it cannot see

There are also flaws that do not have the shape. This searcher does not notice if:

- the data is pasted in a file that is not Python, such as a template;
- the query is run under another name, such as `executemany`;
- the data is not pasted into a query but into the command for another program.

A searcher that flags nothing says just one thing: in what it read, nothing has **that** shape. Before believing it, try it with a bad example written by you. One that never flags anything also ends with no warnings.

## Complete the reasoning

In the practice you look for another cause: “a route receives a repair’s number and does not ask whose it is”. One piece of that searcher looks at whether a function receives a parameter with a certain name:

```python
def recibe(funcion, nombre):
    return nombre in [____ for parametro in funcion.args.args]
```

`recibe` means “receives” and `nombre`, “name”. `funcion.args.args` is the list of parameters, and each one keeps its name in `arg`. Think about what goes in the gap, and what would happen with a route that receives that number another way, for example after the `?` in the address.

> **Source:** what each node holds and what `parse` and `walk` do, from [ast: Abstract Syntax Trees](https://docs.python.org/3/library/ast.html), Python documentation; link only. The searcher, its limits and the examples are our own. The output comes from these same programs, in the repository’s CI.
