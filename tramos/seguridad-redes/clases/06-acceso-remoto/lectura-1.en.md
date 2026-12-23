---
original: 1e8df6f50bf7
---
# The key says who it is, not where it can go

## Three machines that aren’t there

Fictional case. A mountain cheese dairy has three machines in `servicios` (services): `recetas` (recipes), `camaras`, which shows the temperature of the chambers where the cheese ripens, and `pedidos` (orders). Three machines use them from far away:

- `sabina`’s laptop, to look at `camaras` at night;
- the one belonging to the `distribuidor` (distributor), to enter data in `pedidos`;
- the router at the `refugio` (hut), a chamber higher up the mountain, which logs its temperature in `camaras`.

They come in with **WireGuard**, a program that sets up encrypted tunnels. A **tunnel** carries whole packets inside others: on the internet you see UDP traffic between two machines, and what’s inside is encrypted. At each end one more network interface appears, here called `wg0`. Machines connected this way are called **peers**.

Each machine has a pair of keys. The **private** one never leaves it. The **public** one is handed out, and it’s used to recognise the machine: only whoever has the private key can prove that that public key is theirs.

## Worked example: what the configuration says

This is what the dairy’s router has, without its private key. The public keys are made up, and it shows:

```text
[Interface]
Address = 10.34.99.1/24
ListenPort = 51820

[Peer]
# sabina
PublicKey = SABINA/clave/inventada/para/la/clase//////0=
AllowedIPs = 10.34.99.2/32

[Peer]
# distribuidor
PublicKey = DISTRIBUIDOR/clave/inventada/para/la/clase0=
AllowedIPs = 10.34.99.3/32

[Peer]
# refugio
PublicKey = REFUGIO/clave/inventada/para/la/clase/////0=
AllowedIPs = 10.34.99.4/32, 10.34.50.0/24
```

`[Interface]` is the router itself: its address inside the tunnel and the UDP port it listens on. There’s one `[Peer]` for each machine that can come in. `/32` is a single address. The hut also has a small network behind it, `10.34.50.0/24`.

**`AllowedIPs`** is the line to read slowly, because it works in both directions:

| The packet | What WireGuard looks up in the table | If it isn’t found |
| --- | --- | --- |
| **leaves** the router through `wg0` | the **destination** address: which peer does it belong to? It encrypts it for that one | it’s dropped |
| **comes in** encrypted and can be decrypted | the **source** address it carries inside: does it belong to the key it arrived with? | it’s dropped |

Four packets:

1. **Leaves towards `10.34.50.8`.** It’s in the hut’s network: it’s encrypted for `refugio`.
2. **Leaves towards `10.34.51.8`.** It isn’t on any list. It’s dropped, even though it looks like the previous one.
3. **Comes in with the distributor’s key and says it’s from `10.34.99.3`.** That’s its own: it’s accepted.
4. **Comes in with the distributor’s key and says it’s from `10.34.99.2`.** That one is Sabina’s. It’s dropped, even though the packet is properly encrypted.

The fourth one shows something valuable. On an ordinary network, anyone can write someone else’s address as the source. Whatever comes out of `wg0` has already been through this check: if it says `10.34.99.2`, whoever has Sabina’s key sent it.

If two peers have overlapping networks, the more specific one gets it: between `/24` and `/32`, the `/32`. An address belongs to only one peer at a time.

## What that line doesn’t say

Go back to the third packet. The tunnel accepted it. Where was it going?

The table doesn’t ask. It could be going to `pedidos`, which is what the distributor needs, or to `recetas`, which isn’t. To WireGuard it’s all the same: the source is fine. `AllowedIPs` sounds like “which addresses this machine can reach”, and on the router it means something else: **which addresses it can use as its own**.

The dairy’s first filter said, for whatever crosses the router: `iifname "wg0" accept`. That is, accept everything that comes in through `wg0`. With that filter, a connection from the distributor to `recetas`, TCP 8443, **gets through**.

These are two questions, and each has its place:

- **Who is it?** The key answers that, and `AllowedIPs` ties it to an address.
- **What can it reach?** Nobody has answered that yet. Something else has to: a filter, and then each service with its own login.

It’s the same idea you’ve already used with accounts: being authenticated isn’t being authorised. With a tunnel it’s easier to forget, because setting it up takes work and, once it’s running, security feels like it’s done.

> **Source:** what WireGuard does with what leaves and what comes in, from “Simple Network Interface” and “Cryptokey Routing”, on the [WireGuard page](https://www.wireguard.com/), and from §§2 and 3 of the [paper that introduces it](https://www.wireguard.com/papers/wireguard.pdf), by Jason A. Donenfeld. What each field is, from [wg(8)](https://manpages.debian.org/trixie/wireguard-tools/wg.8.en.html); `Address`, from [wg-quick(8)](https://manpages.debian.org/trixie/wireguard-tools/wg-quick.8.en.html). That the more specific network wins, from the `find_node` function in [`allowedips.c`](https://github.com/torvalds/linux/blob/v6.12/drivers/net/wireguard/allowedips.c), in Linux 6.12. All of them are linked and not copied. That having access to one resource doesn’t give access to the others, from §2.1 of NIST’s [SP 800-207](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-207.pdf), in the public domain. The case is our own, and the results were calculated by `tunel.py`, the program in the practice.
