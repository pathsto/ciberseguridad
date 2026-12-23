---
original: 24dccd98b54e
---
# The notes on the change

Fictional case. Whoever tidied up the dairy’s remote access left these notes. The network is the one in the readings: `sabina` (`10.34.99.2`), `distribuidor` (the distributor, `10.34.99.3`) and `refugio` (the hut, `10.34.99.4`, with the network `10.34.50.0/24` behind it) come in through the tunnel. In `servicios` are `recetas` (`10.34.30.11`), `camaras` (`10.34.30.12`), `pedidos` (`10.34.30.13`) and `puente` (`10.34.30.20`), which has SSH. The files are in `quesos/` (cheeses), in the lab:

- `wg0.conf`, the tunnel on the router, just as it was loaded;
- `abierto.nft` (open), the first filter, which accepted everything that comes in through `wg0`;
- `filtro.nft`, the current one, with one rule per person.

The chamber technician comes in to `puente` from outside. Their line in `authorized_keys` starts like this:

```text
restrict,port-forwarding,permitopen="10.34.30.12:8080",command="/usr/bin/false"
```

**Three of the nine notes are wrong.**

For each one, decide whether it’s correct. For each one you mark as wrong, write **the evidence that refutes it** and **the smallest test** that shows it: a packet or a connection, what you expect and, if you ran it, what it gave. For the correct ones, write what supports them.

The tests are run like this, from the lab’s folder. The second one ends with the tunnel configuration and the filter you want to use:

```sh
python3 tunel.py entra quesos refugio 10.34.99.4
python3 tunel.py conecta quesos distribuidor 10.34.99.3 10.34.30.13 8443 quesos/wg0.conf quesos/filtro.nft
```

> **Notes on the change**
>
> 1. With the first filter, the distributor could open a connection to `recetas`. The tunnel didn’t stop it, because the source was its own.
> 2. If a packet arrives with the hut’s key and source `10.34.50.77`, the tunnel drops it: the list of machines has none with that address.
> 3. If the distributor sends a packet with Sabina’s address to `camaras`, it doesn’t get through, even though Sabina’s rule would allow it.
> 4. On the distributor’s laptop I put `AllowedIPs = 10.34.30.13/32`. Even in other hands, it can’t reach `recetas`, not even with the first filter.
> 5. A rule without `iifname "wg0"`, looking only at Sabina’s address, would also be met by a packet coming in through `afuera` with that address written on it.
> 6. Today the router logged a single connection from the technician, to `puente`, port 22. So they didn’t use any other service today.
> 7. If the technician asks to forward a port to `pedidos`, `puente` refuses, even though both machines are on the same network.
> 8. When testing Sabina’s removal, I first took out only her filter rule. A connection that was already open kept working.
> 9. Removing Sabina didn’t require changing the distributor’s configuration or the hut’s: each one’s only peer is the router.

The next person will work with these notes: whatever you don’t correct, they’ll believe.
