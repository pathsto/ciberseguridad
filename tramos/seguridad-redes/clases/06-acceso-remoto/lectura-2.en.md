---
original: 1688af27f6a5
---
# The other limit, and how a machine is retired

## One rule per person

The dairy’s router replaced its first filter with this one. It’s written for **nftables**, the Linux filter, and this is the `forward` chain, which sees whatever crosses the router. Rules are read from top to bottom, the first one that matches decides and, if none matches, the policy decides. Here it’s `drop`.

```text
ct state established,related accept                                             # 1
iifname "wg0" ip saddr 10.34.99.2 ip daddr 10.34.30.12 tcp dport 8080 accept    # 2
iifname "wg0" ip saddr 10.34.99.3 ip daddr 10.34.30.13 tcp dport 8443 accept    # 3
iifname "wg0" ip saddr 10.34.99.4 ip daddr 10.34.30.12 tcp dport 8080 accept    # 4
iifname "afuera" ip daddr 10.34.30.20 tcp dport 22 accept                       # 5
```

`afuera` (outside) is the internet interface. Rule 2 reads: whatever comes in through `wg0`, comes from Sabina (`saddr`, source), goes to `camaras` (`daddr`, destination) and asks for TCP port 8080 (`dport`) gets through. It has four conditions, and each one closes something:

| If you remove | This gets through too |
| --- | --- |
| `iifname "wg0"` | a packet that arrived from the internet and **says** it’s from `10.34.99.2` |
| `ip saddr` | any of the three machines in the tunnel |
| `ip daddr` | Sabina, to port 8080 on any other machine |
| `tcp dport` | Sabina, to every port on `camaras` |

The first is the least obvious. The address `10.34.99.2` proves who it is **only if the packet came out of the tunnel**, because that’s where WireGuard checked it. On another interface it’s a number anybody could have written. That’s why they go together: this address, through this interface.

The dairy uses only IPv4. If the tunnel also carried IPv6, it would need three more rules with `ip6 saddr` and `ip6 daddr`: `ip` doesn’t see IPv6.

## Two paths that get forgotten

- **To the router itself.** What goes to `10.34.99.1`, the router’s address in the tunnel, doesn’t cross anything: the `input` chain looks at it, not `forward`. If `input` accepts everything, anyone in the tunnel can try the router’s SSH.
- **From one remote machine to another.** A packet from the distributor to Sabina’s laptop comes in through `wg0` and goes out again through `wg0`. It crosses the router, so `forward` looks at it. With `iifname "wg0" accept`, it gets through.

## For you to complete: the limit on the other side

The distributor’s laptop has a configuration too. Its only peer is the router:

```text
[Peer]
PublicKey = …
Endpoint = 203.0.113.34:51820
AllowedIPs = 10.34.30.13/32
```

Someone proposes: “It says there that it only goes to `pedidos`. That’s enough, no filter needed”.

On that side, `AllowedIPs` decides what the laptop sends through the tunnel: with that line, whatever goes to `recetas` doesn’t enter it. That’s true **as long as nobody changes it**. Complete the reason before going on: who can edit that file, and what would the router do if the line said `0.0.0.0/0`, which means “any”?

## When a computer is lost

Sabina loses the laptop. The private key is in it. Four things have to be done, and each one closes something different:

1. **Remove her peer from the running interface.** On the router:

   ```sh
   sudo wg set wg0 peer 'SABINA/clave/inventada/para/la/clase//////0=' remove
   ```

   `wg set wg0` changes the `wg0` interface on the spot; `peer` says which one, by its public key, and `remove` takes it out. From then on the router doesn’t recognise what arrives encrypted with that key, and drops it without replying.
2. **Remove her `[Peer]` from the file,** `/etc/wireguard/wg0.conf`. The interface and the file are two things. If you change only the interface, a restart brings back what the file says. If you change only the file, the lost key **still gets in** until the file is read again. Also check whether the file says `SaveConfig = true`: in that case, shutting down the interface overwrites it with whatever was in use.
3. **Remove her rule from the filter.** Nobody uses it any more today. But if in a year’s time that address goes to someone else, they inherit the permission.
4. **Think about what else was on that laptop:** saved passwords, SSH keys, open sessions. The tunnel was one door; the others are closed separately.

The order matters. Removing **only** the rule isn’t enough: rule 1 lets connections that were already open carry on. Removing the peer stops those too, because their packets are no longer decrypted.

The other two don’t need to be touched at all. Each one’s only peer is the router, and the router’s key hasn’t changed: the lost laptop had the public one, not the private one. You check anyway: after the removal, `distribuidor` reaches `pedidos` and `refugio` reaches `camaras`, with new connections.

To see which keys the interface accepts now, rather than what the file says, there’s `sudo wg show wg0 allowed-ips`: it shows one line per peer, with its public key and its addresses.

> **Source:** that the interface plus the address identify the sender, from “Cryptokey Routing”, on the [WireGuard page](https://www.wireguard.com/); that it doesn’t reply to those it doesn’t know, from §5.1 of the [paper](https://www.wireguard.com/papers/wireguard.pdf). `set … remove`, `show` and `allowed-ips`, from [wg(8)](https://manpages.debian.org/trixie/wireguard-tools/wg.8.en.html); `SaveConfig`, from [wg-quick(8)](https://manpages.debian.org/trixie/wireguard-tools/wg-quick.8.en.html). The rules, from [nft(8)](https://manpages.debian.org/trixie/nftables/nft.8.en.html). The manuals are only linked. That whoever sets up the tunnel can limit which machines are reached through it, from §2.2.1 of NIST’s [SP 800-46 Rev. 2](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-46r2.pdf), in the public domain. The case is our own; the table of conditions was calculated by `tunel.py`. The `wg` commands in this reading **were not run** to write the class.
