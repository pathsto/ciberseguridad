---
original: eb350fa405b9
---
# From the check to the connection

## Two questions, two answers

With the check written, this seems to be enough:

```python
revisar(red.resolver(nombre))
return red.abrir(enlace)
```

`red.resolver` asks the DNS for the addresses of a name (`nombre`). `red.abrir` receives the link, not the address. So it asks the DNS again. A moment goes by between one question and the other, and the answer can be different: public the first time, internal the second. One address was checked and another was used. This is known as **DNS rebinding**.

Asking twice and comparing does not close it: the client asks a third time. What closes it is having **a single answer** and making the connection use an address from that answer:

```python
direcciones = red.resolver(nombre)
revisar(direcciones)
respuesta = red.conectar(direcciones[0], nombre, ruta, 10)
```

`conectar` connects to that address and requests the path (`ruta`). The name is still sent. The destination server needs it to know which page to give, and the certificate is checked against that name, not against the address. In a real program, find out how your HTTP client allows it; `curl`, for example, has the `--resolve` option.

## The destination that changes afterwards

The public page answers: “this has moved, it is at `https://127.0.0.1/panel`”. That is a **redirect**, and an ordinary client follows it on its own. The new address was written by the other server, and nobody checked it.

The workshop’s rule is not to follow them. If they were ever needed, each one is a new link and goes through **the whole** check, with a maximum number of hops.

This also holds for a supplier on the list. The list says whom we trust for the first request. It does not say where they may send us.

## How much and until when

A public destination can also do harm without being internal: with a huge page, or with one that sends a little now and then and never ends. Meanwhile, the server is busy.

- **Size.** You count what arrives and cut off when it goes over the maximum. The size the other side announces is someone else’s data.
- **Time.** A connection’s timeout usually applies **to each wait**. A page that sends a chunk every 4 seconds never reaches 10. You also need a **total** limit, measured from the start.

## Two functions, the same rules

The agent uses the same function as the data sheets, without the list. It does not matter who chose the link: the agent took it from a comment, and someone else wrote the comment. Asking the agent “not to open internal pages” sets no limit. The limit is in the tool.

What comes back is also someone else’s text. It is shown as text, and it is not obeyed.

## What the network adds

The program’s rules can fail, or someone may write another function tomorrow that does not use them. A filter on the network limits where that server can connect, no matter which function asked. For example: outwards, only port 443; towards the internal network, nothing.

It has its limits. A request to `127.0.0.1` **does not leave the machine**, so a filter on the router does not see it. And the filter does not know whether a public destination was the right one. They are two defences, and one does not replace the other.

What is on the other side matters too. A panel that asks for an account does not open just because the request comes from inside.

## To decide without help

A fictional case. A copy shop prints documents from a link. The program checks every address, connects to the one it checked and rejects redirects. Then it hands the page to another program that turns it into a PDF, and that program downloads by itself the images the page names. Is there any destination left that someone else chooses? Think about it before the check.

## To take away

- The server makes the request. What matters is what the server can reach.
- If the destinations are known, a list with full names. If not, only public addresses, all of them checked.
- Connect to the address you checked. Do not follow redirects. Set a limit on size and one on total time.
- The network limits what the program let through, and does not see what does not leave the machine.

> **Source:** *DNS rebinding*, connecting to the checked address without losing the name, turning off redirects and the network filter, adapted from “Case 1” and “Case 2” in the [Server-Side Request Forgery Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Redirects that evade the check and keeping the service that makes requests separate, from [Server-side request forgery (SSRF)](https://developer.mozilla.org/en-US/docs/Web/Security/Attacks/SSRF), by MDN contributors, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). That a tool’s limits do not depend on the agent, from §§1 and 2 of the [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html), by OWASP, under the same licence. Changes: summary, translation and our own examples. The limits on size and total time, the case and the programs are our own.
