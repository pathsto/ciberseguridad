---
original: d3600af0ae46
---
# Solution: the notes on the change

The wrong ones are **2**, **4** and **6**. The answers from `tunel.py` come from the files in `quesos/`: they show what those files say, not a network. `pasa` means it gets through and `no pasa` that it doesn’t; `regla` is rule and `política`, policy.

## The three wrong ones

**2. The tunnel accepts it.** The hut’s `AllowedIPs` includes `10.34.50.0/24`, and `10.34.50.77` is in there. The tunnel doesn’t know which machines exist: it looks at whether the address is on that key’s list. **Smallest test:**

```sh
python3 tunel.py entra quesos refugio 10.34.50.77
```

It gives `el túnel lo acepta` (the tunnel accepts it). Towards `camaras`, something else stops it: with `filtro.nft`, `conecta quesos refugio 10.34.50.77 10.34.30.12 8080` gives `no pasa (el filtro: forward, política drop)`. With `abierto.nft`, it gets through. **What was needed:** reading the `/24` network and asking who stopped it, not only whether it got through.

**4. That line is on the machine of the person you want to limit.** It decides what the laptop sends through the tunnel for as long as it says that. Whoever uses it, or a program that takes control of it, can change it. The router gets no notice. **Evidence:** in the router’s `wg0.conf`, the `distribuidor` peer has only its own address, and no destination. **Smallest test:** the connection that would arrive with the line changed, with the first filter:

```sh
python3 tunel.py conecta quesos distribuidor 10.34.99.3 10.34.30.11 8443 quesos/wg0.conf quesos/abierto.nft
```

It gives `pasa (el filtro: forward, regla 2)`. With `quesos/filtro.nft` it gives `no pasa (el filtro: forward, política drop)`: that limit is on the router’s side. **What was needed:** asking who can edit each limit.

**6. The router doesn’t see what goes inside that connection.** SSH port forwarding travels encrypted in the connection to port 22, and the second half leaves from `puente`, which is on the same network as the services: it doesn’t cross the router. **Evidence:** the technician’s line allows forwarding to `10.34.30.12:8080`. **Smallest test:** ask for that destination with their key and look at both ends. In `ssh/salidas.txt` there’s a trial like it, with another key: one connection from the supplier to `puente`, port 2222, and a separate one from `puente` to a service. **What was needed:** separating “I didn’t see it” from “it didn’t happen”. To find out you have to look at the logs on `puente` and on `camaras`. It may be that they didn’t use it today: what’s wrong is the “so”.

## The correct ones that look like them

- **1** is correct: `AllowedIPs`, on the router, looks at the source. `conecta` with `abierto.nft` gives `pasa`.
- **3** is correct and looks like 2: both are about a source in the tunnel. Sabina’s address is on Sabina’s list and not on the distributor’s, and it’s dropped before reaching the filter.
- **5** is correct. On `afuera` nobody checked that address: it’s a number written by whoever sent the packet.
- **7** is correct and looks like 6. Here the one deciding is `puente`, which does see the request: `permitopen` names only `10.34.30.12:8080`.
- **8** is correct: rule 1 accepts whatever continues a connection without looking at whether it would be allowed to start today.
- **9** is correct: nothing changed for the other peers. You do have to test that they still work.
