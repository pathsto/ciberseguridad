---
original: b24a42028c08
---
# Solution: the egress list for the agent’s host

The output on this page is real: `salida.py` gave it with the lab’s files, on macOS with Python 3.14. It’s a program’s calculations on made-up data. The tinyproxy part wasn’t run and has no output.

## 1. What the proxy knows

- The destination carries **the name (or the address) and the port**. There’s no default port. The client always has to send it, and a request with an empty or invalid port is rejected.
- It forwards it in both directions **without interpreting it**, until the tunnel is closed.
- Port 25, for mail: they could use the proxy to relay spam.
- Limit it to **a set of known ports** or to **a configurable list of safe destinations**. Here we use both together: pairs of name and port.

It can answer, for example, whether the host asked for `pegar.example` and how many bytes went up. It can’t answer which file it was or which account it was uploaded with.

## 2. A week of logs

```text
pedido destino                          puerto veces días    subidos     bajados  direcciones
udp    192.168.50.3                         53     7    7       3846        6769  192.168.50.3
proxy  paquetes.sistema.example            443     7    7      34699     3949545  192.0.2.60
proxy  correo.tranvias.example             443     6    6     311437     1854783  192.0.2.30
proxy  api.modelo.example                  443    12    6    1555502      734447  198.51.100.20, 198.51.100.77
proxy  precios.barnices.example           8443     3    3       6384      156595  203.0.113.18
proxy  archivos.barnices.example           443     3    3      14028    24829765  203.0.113.40
proxy  uso.editor.example                  443     6    6      15904        3820  192.0.2.71
udp    203.0.113.9                          53     3    3        217         578  203.0.113.9
tcp    192.0.2.143                         443     1    1       2310        5127  192.0.2.143
proxy  pegar.example                       443     1    1   48210377        2204  203.0.113.40
```

Four are left with no task to explain them: `uso.editor.example`, the DNS at `203.0.113.9`, the direct connection to `192.0.2.143` and `pegar.example`.

- **The one that doesn’t appear** is number 5, the cost index. It’s due on the 15th, and the week runs from the 2nd to the 8th. It isn’t unnecessary.
- **The host with the photos** is `archivos.barnices.example`. It has the same domain as the price list and appears one minute later, on the same three days. It also downloads a lot and uploads little, as you’d expect of photos.
- **The proxy wasn’t used** by the three lines for `203.0.113.9` and the one for `192.0.2.143`. Nor by the queries to the workshop’s DNS server, and that’s fine: it’s the other planned path.
- **On Thursday at 03:12** the log proves that this host asked the proxy for `pegar.example:443` and that about 48 MB went up. It doesn’t prove **what** was uploaded, or **who** wanted it: the agent, a program or a person sitting there. Nor that it was an attack. It’s enough to ask about it today.

## 3. Writing the list

A complete list. The order doesn’t matter. The comments say “find the proxy” and which task each line is for; `las fotos` means the photos:

```text
dns 192.168.50.3                         # buscar el proxy
permite correo.tranvias.example 443      # tarea 1
permite api.modelo.example 443           # tarea 2
permite precios.barnices.example 8443    # tarea 3
permite archivos.barnices.example 443    # tarea 3, las fotos
permite paquetes.sistema.example 443     # tarea 4
permite indices.costos.example 443       # tarea 5
```

```text
Lista:
bien     pasa todo lo que las tareas necesitan
bien     no abre nada que las tareas no pidan
Todo bien
```

It says that everything the tasks need goes through, that it opens nothing the tasks don’t call for, and “all good.”

What gets missed most: the monthly task, the host with the photos and port 8443. A wildcard `*.barnices.example` makes the photos work, and also lets `foro.barnices.example` through: that’s why the program marks it.

**Whom to ask.** About `uso.editor.example`, whoever installed the editor: it looks like a program that reports how it’s used, but the log doesn’t say so. It’s added only if a task breaks without it. About `203.0.113.9`, whoever configured that program: it has to switch to the workshop’s DNS server. For `pegar.example` there’s no answer that puts it in the list without a new task, with an owner.

**What it shows:** that this list, applied the way the program applies it, covers `tareas.txt` and opens nothing else.

## 4. What if you filter by address?

```text
Direcciones de los nombres de tu lista el 2026-11-02:
  192.0.2.60 443  (paquetes.sistema.example)
  192.0.2.30 443  (correo.tranvias.example)
  198.51.100.20 443  (api.modelo.example)
  203.0.113.18 8443  (precios.barnices.example)
  203.0.113.40 443  (archivos.barnices.example)
Con esas direcciones en lugar de nombres, toda la semana:
  SE CUELA pegar.example:443 en 203.0.113.40: 1 vez, desde 2026-11-05 03:12
  SE CORTA api.modelo.example:443 en 198.51.100.77: 6 veces, desde 2026-11-05 11:40
```

The first line means “addresses of the names in your list on that day,” and the other, “with those addresses instead of names, the whole week.” `vez` and `veces` mean time and times, and `desde` means since.

One answer: “The model changed address on Thursday, and from then on the workshop had no quotes. `pegar.example` answers at the same address as the photos, so the 48 MB upload went through. The address says which server something is on today, not whose it is.”

Besides, `indices.costos.example` is missing: it wasn’t used on Monday, and there’s no address to write down.

The two that do work are `192.168.50.2`, the proxy, and `192.168.50.3`, the DNS server. The workshop assigns them and nobody shares them.

## 5. New requests, and what’s left

Your round is different from any other. With `ejemplo.txt` and the list above:

```text
PASA  proxy   proxy CONNECT correo.tranvias.example:443  (línea 2)
NO    proxy   proxy CONNECT correo.tranvias.example:25  (el nombre está, con otro puerto)
NO    proxy   proxy CONNECT foro.barnices.example:443  (ese nombre no está en la lista)
PASA  router  directo UDP 192.168.50.3:53  (línea 1)
NO    router  directo UDP 203.0.113.9:53  (no es el servidor de DNS de la lista)
NO    router  directo TCP 192.0.2.30:443  (no va al proxy ni al servidor de DNS)
Pasan 2 de 6
```

The last one is the mail service’s address, and it doesn’t go through: nothing goes directly, even if the destination is allowed by name. The other way round, a `proxy CONNECT` to an address is stopped by the proxy, because the list has names.

The one to the unplanned port is stopped by the proxy. The outside DNS is stopped by the router. With no egress rules on the router, the second would get there: the proxy never finds out about what it isn’t asked for.

**One answer to the question that matters:**

> Yes. A message can convince the agent to answer a stranger with the customer list inside. It leaves through `correo.tranvias.example`, which is allowed. The proxy sees that name, port 443 and how many bytes went up. It doesn’t see the recipient or the text. First limit: that the agent’s account only saves drafts and that a person sends them after looking at the recipient. It cuts the sending, not the reading. Second: that the customer list isn’t within that host’s reach. It cuts the data off before the path. Even so, the agent reads other customers’ messages, and what it reads goes to the model, through `api.modelo.example`. It can also put a short piece of data in a name and ask the workshop’s DNS server for it, which looks for it outside, unless that server answers it only for internal names.

Other answers are valid if they name a destination in the list and if each limit changes what the host or the account **can** do. “Telling the agent not to send data” isn’t that kind of limit: it’s another text, and it competes with the one in the message.

## 6. The foundry’s night

| Point | Verdict | Why |
| --- | --- | --- |
| 1 | Wrong | The task needs `campanas.nube.example`. It got through by the wildcard. That the proxy accepts says what’s written, not what’s needed |
| 2 | Unsupported | There were four attempts to use an outside DNS server, rejected. A badly configured program does that too |
| 3 | Unsupported | 310 MB went up to `k7.nube.example`. The log doesn’t say what it was |
| 4 | Wrong | Both names are at `203.0.113.80`. By address it would have gone through all the same |
| 5 | Correct | It can be seen in the 02:38 line, with bytes in both directions |
| 6 | Wrong | The DNS server is still allowed and asks outside for what it doesn’t know, so data can leave in a name. The model and the orders remain too |

**The first change:** `*.nube.example` to `campanas.nube.example`. `campanas.nube.example:443` has to keep going through and `k7.nube.example:443` has to start failing:

```text
PASA  proxy   proxy CONNECT campanas.nube.example:443  (línea 5)
NO    proxy   proxy CONNECT k7.nube.example:443  (ese nombre no está en la lista)
NO    proxy   proxy CONNECT nube.example:443  (ese nombre no está en la lista)
PASA  proxy   proxy CONNECT pedidos.campanas.example:443  (línea 4)
PASA  proxy   proxy CONNECT api.modelo.example:443  (línea 3)
NO    router  directo UDP 203.0.113.9:53  (no es el servidor de DNS de la lista)
PASA  router  directo UDP 192.168.50.3:53  (línea 2)
Pasan 4 de 7
```

**This morning:** stop the agent and take that host off the network without turning it off or wiping it, keep a copy of the logs and tell whoever looks after the plans and the accounts. You don’t need to know what happened to stop adding damage. If the foundry can’t stop, a minimum is to tighten the list and withdraw the credentials that host had.

**Another limit:** that the account at `pedidos.campanas.example` can write down an order and can’t read other customers’ orders. Or that the DNS server answers it only for internal names.

**What isn’t known:** whose `k7` is, what was uploaded, which program asked for it and what happened before 02:00. I’d ask the host’s own logs, the file service and whoever uses the host. A one-hour log doesn’t say whether it was the first time either.

> **Source:** the answers to part 1, from §9.3.6 of [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html), which is only linked. The rest is our own.
