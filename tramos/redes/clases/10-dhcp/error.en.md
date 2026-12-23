---
original: 88b40fae7271
---
# The clinic’s notes

Fictional case. Whoever fixed the reception laptop left these notes for the next person. The network is the one in `redes/veterinaria.txt`: `10.40.0.0/24`, with the router at `10.40.0.1` and the server, `10.40.0.2`, which hands out the addresses and resolves the names. `recepcion` receives `10.40.0.114` for 8 hours. Appointments is `10.40.7.20` and is in another network. There are no filters. **Three of the nine statements are wrong.**

For each statement, decide whether it’s correct. For each one you mark as wrong, write **the evidence that refutes it** and **the smallest test** that shows it: a command or a run of `dhcp.py`, what you expect it to give and, if you ran it, what it gave. For the correct ones, write what supports them.

> **Notes for maintaining the network**
>
> 1. The DISCOVER goes to everyone because `recepcion` doesn’t know who hands out the addresses. The router doesn’t pass it on to another network: to use a server on another network, you need a machine that forwards it.
> 2. If the mask delivered is `255.255.0.0`, `recepcion` can’t reach anything outside the clinic, because it never uses the router.
> 3. The fact that `recepcion` prints proves that its address works on this network. It says nothing about the router it received.
> 4. The server is `dnsmasq` and it doesn’t run on the router. If no one writes the router option, it delivers its own address, and whoever receives it can’t get out of this network.
> 5. With a wrong DNS server, `recepcion` may reach appointments if you type `10.40.7.20`, even though the name fails.
> 6. If the server doesn’t answer the renewal request at 4 hours, `recepcion` is left without an address and starts over with a DISCOVER.
> 7. A capture on `recepcion` that shows only a REQUEST and an ACK may come from a complete request: the machine remembered its address, or was renewing it.
> 8. If `recepcion` shows `169.254.20.5`, it didn’t get its configuration. That alone doesn’t tell you whether the server is off, whether the request didn’t reach it or whether it has no addresses left.
> 9. To fix a router that was delivered wrong, it’s enough to correct it on the server: `recepcion` starts using it at that moment.

The next person is going to work with these notes: whatever you don’t correct, they’ll believe.
