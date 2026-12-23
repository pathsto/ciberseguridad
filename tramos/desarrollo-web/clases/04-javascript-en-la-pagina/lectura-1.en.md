---
original: ebe4acc4032e
---
# From Python to JavaScript

## A program that travels with the page

A server sends a page and the browser shows it. If that is all there is, to see something else you have to request another page. With **JavaScript** that changes: a program arrives along with the HTML, and the browser runs it, on the computer or phone of whoever is looking.

You link it like this, in the `<head>`:

```html
<script defer src="arreglos.js"></script>
```

- `src` says which file holds the program.
- `defer` makes it wait: it runs once the browser has read the whole page. Without `defer`, from up there, the program starts before the table and the buttons exist, looks for them and finds nothing.

You already know how to program in Python. Nearly all of it is useful; what changes is the way of writing it and a few traps.

## The same program, twice

It counts how many books on a list are on loan. The data is made up. `libros` is books, `prestado` is on loan, `en estante` is on the shelf and `contar` is count.

```python
libros = ["prestado", "en estante", "prestado"]


def contar(lista, buscado):
    total = 0
    for estado in lista:
        if estado == buscado:
            total = total + 1
    return total


print("Prestados: " + str(contar(libros, "prestado")))
```

```js
const libros = ["prestado", "en estante", "prestado"];

function contar(lista, buscado) {
  let total = 0;
  for (const estado of lista) {
    if (estado === buscado) {
      total = total + 1;
    }
  }
  return total;
}

console.log("Prestados: " + contar(libros, "prestado"));
```

Both show `Prestados: 2`. Look at them line by line:

1. **`const` and `let`** create a variable. A `const` cannot be given another value; a `let` can. You will also see `var`, which is older: MDN discourages it in new code.
2. **The braces** say what is inside what. In Python, the indentation says it. In JavaScript the indentation is for the reader: if it does not match the braces, the braces win.
3. **`for (const estado of lista)`** goes over the values. There is also `for...in`, and it is not Python’s `in`: on an array it goes over the positions, `"0"`, `"1"`, `"2"`.
4. **`===`** compares. `==` also exists, but it may convert the values before comparing: `3 == "3"` is true and `3 === "3"`, false. In this class we always use `===`.
5. **`console.log`** shows a value in the **console**, a panel of the browser. The program’s errors come out there too, not on the page.
6. Lines end with a semicolon. A comment starts with `//`.
7. On MDN you will also see `(e) => { … }`: it is another way of writing `function (e) { … }`. Here we use the second one.

`else if` is written with both words. `and`, `or` and `not` are `&&`, `||` and `!`.

If you follow MDN in Spanish, a warning: there, «arreglo» means array, a list. In this application, an `arreglo` is a repair that someone asked for. Here we say “array” for the first one.

## The trap of `+`

In Python, `"Prestados: " + 2` gives an error: you have to write `str(2)`. In JavaScript it works, because `+` converts the number to a string and joins them. It is handy for putting a notice together. It gets in the way when you expected to add:

```js
"2" + 1; // "21"
```

There is no error: there is a result nobody wanted. It happens often, because **what someone types in a field always arrives as a string**, even if it looks like a number. `Number("2") + 1` gives 3.

## Opening the console

With the page open, press `F12` and choose the “Console” tab. On a Mac, if `F12` does something else, use the context menu, “Inspect”, and then the tab. In Safari you first have to turn on the features for web developers, in Settings, “Advanced”.

If an error cuts the program short, the red line says what happened, in which file and on which line. It is the first place to look when something does not respond. An empty console, on the other hand, only says that no error was left in sight.

> **Source:** variables, loops, comparison, `+` and functions, from [JavaScript language overview](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Language_overview) and from its older Spanish edition, [Una reintroducción a JavaScript](https://developer.mozilla.org/es/docs/Web/JavaScript/Guide/Language_overview); `defer`, from [`<script>`](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/script); the console, from [What are browser developer tools?](https://developer.mozilla.org/en-US/docs/Learn_web_development/Howto/Tools_and_setup/What_are_browser_developer_tools). All of them by MDN contributors, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Changes: summary, comparison with Python and our own examples.
