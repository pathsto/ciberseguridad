---
original: f22ffc2a7339
---
# On the other side: two clients

## A button that asks without changing pages

A form sends the data and the browser shows another page. With `fetch`, the page’s JavaScript makes the request and decides what to show:

```js
async function retirar() {
  const respuesta = await fetch("/api/semillas/4/retiros", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ sobres: 2 }),
  });
  const datos = await respuesta.json();
}
```

- **`await`** waits for the result before going on. It can only be used in a function that starts with `async`, and while it waits, the page keeps responding.
- **`JSON.stringify`** turns the object into text. **`respuesta.json()`** goes the other way.
- **`Content-Type`** has to be written. If the body is a string and nothing else is said, the browser sends it as `text/plain`, even if there’s JSON inside.
- **The cookie goes on its own** when the address belongs to the same application. There’s no token to send.

## `fetch` doesn’t complain about a 403

A request can go wrong in two ways, and `fetch` treats them differently:

- **A response arrived with an error**, for example a 403. For `fetch` that’s a finished request: there was a response. The program carries on to the next line. You have to look at `respuesta.ok`, which is true only if the code is between 200 and 299.
- **No response arrived**, because the server is closed or the network was cut. Then there is an error, and it’s caught with `try` and `catch`.

A button that says “Done” without looking at `ok` lies in the first case. In the second, be careful with what you claim: the response not arriving doesn’t say whether the server did what was asked or not.

The Python library we’re going to use, `urllib`, does the opposite. `urlopen` stops the program with `HTTPError` when a 403 arrives. That error brings the code and the body, and it can be caught:

```python
try:
    with urllib.request.urlopen(pedido, timeout=10) as respuesta:
        return respuesta.status, json.load(respuesta)
except urllib.error.HTTPError as error:
    return error.code, json.load(error)
```

`timeout=10` is how many seconds it waits without hearing anything before giving up.

## What a form never sends

A form always sends text. In JSON, on the other hand, a value can be a text, a number, `true`, a list or `null`. The function that checked the form did `datos["nombre"].strip()`. With `{"nombre": 5}`, `strip` doesn’t exist and the server answers 500: it says the fault is its own when the problem was in the data.

The shared rule also has to look at what type each thing is. It’s the only part of the function that changes: the page keeps sending text and doesn’t notice the difference.

## Changing without breaking anyone

The API already has clients, and you don’t control them. Two changes that look alike in the code aren’t the same for them:

- **Adding a field.** Whoever reads only what they know carries on as before. It isn’t guaranteed: a client that demands exactly certain fields breaks. That’s why the contract should warn that others may appear, or say it won’t happen.
- **Renaming a field.** Whoever reads it breaks, and nobody else. In Python, looking up a key that isn’t there gives `KeyError`. In JavaScript it gives `undefined`, with no error at all: the program carries on, and if that’s put on the page with `textContent`, the place is left empty.

Both changes return 200. Looking at codes isn’t enough to see them: you need a test that compares the fields.

## To decide without help

Fictional case: an irrigation-turns API answers `{"id": 8, "cantero": "B", "hora": "07:30"}` (`cantero` is a garden bed and `hora`, the time). It’s used by a page, which shows `cantero` and `hora`, and by a program that opens a valve at the `hora`. For each change, decide who it breaks and how they would find out. The reading doesn’t solve it.

- `"litros": 40` (litres) is added.
- `cantero` is renamed `sector`.
- `hora` keeps its name, but its value is now `450`: the minutes since midnight.

## To take with you

- The contract is written first: what each operation receives, what it returns and which code it fails with. What goes out is what’s on the list, not what the database brought.
- The page and the API call the same rule and permission functions.
- 401: I don’t know who you are. 403: I know who you are and you can’t. 404: it isn’t there, or I can’t tell you.
- The page uses its cookie, and the program, its token. The token never reaches the browser.
- A correct code doesn’t say the data is correct. Each client looks at what arrived.

> **Source:** `fetch`, `ok`, the type that’s sent if nothing is said and same-origin cookies, from “Checking response status”, “Setting a body” and “Including credentials”, in [Using the Fetch API](https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API/Using_Fetch), in English, by MDN contributors, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/); the Spanish edition, [Uso de Fetch](https://developer.mozilla.org/es/docs/Web/API/Fetch_API/Using_Fetch), is older and doesn’t have everything. `HTTPError`, from [urllib.error](https://docs.python.org/3/library/urllib.error.html), and the JSON types, from [RFC 8259](https://www.rfc-editor.org/rfc/rfc8259.html), which are only linked. Changes: translation, summary and our own examples.
