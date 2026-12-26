---
original: 2f6f5a454d88
---
# Who makes the request

## The link that opened the panel

A fictional case, the same one throughout the class. In the repair workshop, Tomás pastes the link to a spare part’s data sheet. The workshop’s server fetches it and shows it to him:

```python
def traer_ficha(red, enlace):
    return red.abrir(enlace)
```

`traer_ficha` means “fetch the sheet”; `red`, “network”; and `enlace`, “link”. `red.abrir` is an ordinary HTTP client: it takes an address, requests the page and returns the text. With `https://fichas.repuestos.example/pantalla-6` it works well.

One day someone pastes `https://127.0.0.1/panel`, and up comes the workshop’s internal panel, which cannot be seen from outside.

`127.0.0.1` means “this same machine”. If you type it in **your** browser, it is your machine. But here the request is not made by Tomás’s browser. It is made by **the server**, and so it is the server’s machine.

That is **server-side request forgery**, or **SSRF**: someone chooses an address and gets the server to make a request that they could not make themselves. The server is somewhere else on the network. It can reach its own machine and the internal computers.

The flaw is not that the link is badly written. The **cause** is that someone else chooses the destination and nobody decided which ones the server may go to.

Having the page not show the response is not enough either. If one link takes a while and another answers at once, or if they give different errors, that already reveals something about what is inside.

## Three questions

1. Who writes the address?
2. Where does the request leave from, and what can be reached from there?
3. Are the destinations known in advance?

In the workshop: whoever does the repair writes it; it leaves from the server, which can reach the panel; and yes, they are known. The sheets always come from the same supplier.

## If the destinations are known: a list

When the third answer is yes, you write the list of what is allowed and reject the rest. This is how a similar case would look, a club that fetches the forecast from two services:

```python
from urllib.parse import urlsplit

SERVICIOS = {"clima.example", "mareas.example"}


def nombre_permitido(enlace):
    partes = urlsplit(enlace)
    return partes.scheme == "https" and partes.hostname in SERVICIOS
```

`SERVICIOS` is the list of services, and `nombre_permitido`, “allowed name”. `urlsplit` splits an address into parts. `scheme` is what goes before `://`. `hostname` is the name of the computer, in lower case and without the port.

Look at each decision:

- **It compares the name, not the whole link.** `https://otro.example/?de=clima.example` contains “clima.example” and goes somewhere else.
- **It compares it in full.** `clima.example.otro.example` starts the same way and belongs to someone else. With `in` on a set, the name has to be exactly one of the two.
- **It fixes the scheme.** `file:///…` requests nothing over the network: it reads a file on the server’s machine.
- **The list says what is allowed.** There is no need to imagine everything that is not.

`urlsplit` splits and **does not validate**: it can accept texts that another program reads differently. That is why the same function that decides should be the one that gives the parts used to connect.

Sometimes there is something even better: not receiving an address at all. If every sheet is on the same site, it is enough for Tomás to type `pantalla-6` and for the server to build the rest. What you do not receive does not have to be checked.

The list says which **name** you may talk to. In the next reading you will see what to do when it cannot be written, and what is behind a name.

> **Source:** the case where the destinations are known, comparing the name exactly, not accepting complete addresses and building the request yourself, adapted from “Case 1” in the [Server-Side Request Forgery Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). What the time and the response code reveal, and `file`, from [Server-side request forgery (SSRF)](https://developer.mozilla.org/en-US/docs/Web/Security/Attacks/SSRF), by MDN contributors, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Changes: summary, translation and our own examples. That `urlsplit` does not validate, from “URL parsing security” in [urllib.parse](https://docs.python.org/3/library/urllib.parse.html#url-parsing-security), by the Python Software Foundation, link only. The case and the programs are our own.
