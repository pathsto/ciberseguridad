---
original: 936c14e056d5
---
# Solution: the street organ workshop

Compare it with yours after you’ve written it. Whatever says “calculated” came from `tunel.py`. The `wg` commands and the optional part **were not run**, and no filter was loaded on a machine.

## 1. What WireGuard says

| Idea | Is it there? | Words that support it |
| --- | --- | --- |
| a | yes | *behaves as a sort of routing table* |
| b | yes | *behaves as a sort of access control list* |
| c | **no** | it talks about IP addresses inside the tunnel, not about services or allowed destinations |
| d | yes | *is it from this IP? on this interface?* |
| e | **no** | it doesn’t say a key expires; you have to remove it |

**Point 2.** It doesn’t say that. It says “complicated firewall extensions” aren’t needed and that whoever administers it can ask a simple question. The firewall is what asks that question.

**Point 3.** It’s dropped. `10.192.122.4` is on `TrMv…`’s list, and the packet arrived with the key of `gN65…`, which has only `10.10.10.230/32`.

## 2. Which peer each packet goes to

`10.61.40.0/28` runs from `10.61.40.0` to `10.61.40.15`.

| Packet | Answer | Why |
| --- | --- | --- |
| a | `bruno` | it’s his address |
| b | `camioneta` | it’s in its `/28` network |
| c | `nadie` | `10.61.99.14` is in the tunnel’s network, but no peer has it |
| d | `irma` | it’s her address over IPv6 |
| e | `nadie` | `10.61.40.20` is outside: the `/28` ends at 15 |
| f | `acepta` | it’s her own |
| g | `descarta` | it’s `bruno`’s |
| h | `acepta` | it’s in the van’s `/28`, even though no known machine uses it |
| i | `descarta` | it isn’t on anyone’s list |
| j | `descarta` | it’s `bruno`’s, over IPv6 |

**Point 4.** `192.168.1.30` looks like that laptop’s address on `bruno`’s home network. A program may have used it as the source, or something may need configuring on his side. A drop doesn’t prove ill intent.

**Point 5.** The tunnel accepting a packet says that the source belongs to that key. The filter still has to be looked at: does any rule allow the printer to go to `cuentas`? No row in the table asks for it.

## 3. The filter

**Before, 14 of 20:** the 8 necessary ones get through, and so do 6 of the others, all of them because of rule 4, the provisional one. It was 4 that let `irma` through, not her own rule, which is below it. If you add the missing ones without removing 4, nothing changes: 4 decides first.

You have to **remove 4** and add five rules. `forward` ends up like this:

```text
ct state established,related counter accept
iifname "afuera" ip daddr 10.61.30.20 tcp dport 22 counter accept comment "T5 proveedores"
iifname "servicios" ip saddr 10.61.30.13 ip daddr 10.61.40.5 tcp dport 9100 counter accept comment "T4 etiquetas"
iifname "wg0" ip saddr 10.61.99.11 ip daddr 10.61.30.11 tcp dport 8443 counter accept comment "T1 irma"
iifname "wg0" ip6 saddr 2001:db8:61:99::11 ip6 daddr 2001:db8:61:30::11 tcp dport 8443 counter accept comment "T1 irma"
iifname "wg0" ip saddr 10.61.99.12 ip daddr 10.61.30.12 tcp dport 8443 counter accept comment "T2 bruno"
iifname "wg0" ip6 saddr 2001:db8:61:99::12 ip6 daddr 2001:db8:61:30::12 tcp dport 8443 counter accept comment "T2 bruno"
iifname "wg0" ip saddr 10.61.99.13 ip daddr 10.61.30.13 tcp dport 8080 counter accept comment "T3 camioneta"
iifname "wg0" ip6 saddr 2001:db8:61:99::13 ip6 daddr 2001:db8:61:30::13 tcp dport 8080 counter accept comment "T3 camioneta"
```

**After, 20 of 20.** These are also valid: another order among the permissions, `oifname "servicios"` as well as the address, no `counter` or `comment`, or an `accept` policy with a `drop` at the end. These aren’t: `ip saddr 10.61.99.0/24`, which makes all three the same, or leaving the van without `ip saddr`, which lets the printer in too.

**17 and 18.** 17 arrives with `irma`’s key and `bruno`’s address: **the tunnel** stops it. 18 arrives through `afuera` with `irma`’s address: there’s no tunnel there to check it, and **the filter** stops it, because the rule asks for `iifname "wg0"`. Without that condition, `conecta` gives `pasa`.

## 4. The removal

**First** I’d cut off the key on the running interface: it stops new connections and also the ones already open. Starting by loading the filter without his rules is also valid: it stops new ones, and the open ones carry on until you remove the key. Then whatever is left, including the file. These have to keep working: `irma` to `dibujos`, `camioneta` to `piezas`, `piezas` to the printer and the suppliers to `puente`.

In `wg0.conf`, `bruno`’s whole block is deleted: `[Peer]`, `PublicKey` and `AllowedIPs`. In the filter, his two rules. With `sin-bruno`, 20 of 20.

```sh
sudo wg set wg0 peer 'BRUNO/clave/inventada/para/la/clase///////0=' remove   # on wg0, the peer with that key, take it out
sudo wg show wg0 allowed-ips                                                 # his key must no longer appear
```

It’s also valid to apply the corrected file without cutting off the others, from a root terminal: `wg syncconf wg0 <(wg-quick strip wg0)`. `wg-quick strip` shows the file without what `wg` doesn’t understand, and `syncconf` changes only the differences. Taking the interface down and up again removes him too, but it cuts everyone off for a moment.

**The half-done removals.** Both stop a new connection, calculated:

| What was changed | New connection from `bruno` to `cuentas` | One already open | Whoever gets that address |
| --- | --- | --- | --- |
| only the filter | `no pasa (el filtro: forward, política drop)` | carries on, because of rule 1 | inherits nothing |
| only the tunnel | `no pasa (el túnel: la clave de bruno no está en la configuración)`: his key isn’t in the configuration | stops getting through | inherits `bruno`’s permission |

The column on the open connection comes from reading rule 1 and what `remove` does: `tunel.py` calculates only new connections.

**Point 5.** Nothing changes on the other two: their only peer is the router, and its private key wasn’t on the laptop. You do have to check that they work. On the lost one there may have been saved passwords, the `cuentas` session open, SSH keys and downloaded invoices. None of that is closed with `wg`.

## 5. SSH

**Point 1.** At first glance, `fuelles`’s looks like the shorter and more closed one: `command` only lets it run `/usr/bin/false`, a program that does nothing. But `command` says nothing about port forwarding.

**Point 2.** `fuelles`’s. With it, the request to `127.0.30.12`, which is `cuentas`, answers `hola, soy cuentas` (hello, I’m cuentas). With `rodillos`’s, the same request gives `administratively prohibited`, and `puente` logged that it refused it.

**Point 3.** The router sees only the one from `127.0.50.7` to `puente`, port 2222, which at the workshop is 22. The other one was opened by the SSH server, which runs on **`puente`**, towards `cuentas`. In the trial it says `127.0.0.1` because everything is a single machine; at the workshop it would say `10.61.30.20`. Both are in `servicios`: that traffic doesn’t cross the router, and its filter doesn’t see it. Encrypting the first one well is exactly what prevents looking inside.

**Point 4.** A line that works, without the key:

```text
restrict,port-forwarding,permitopen="10.61.30.13:8080",command="/usr/bin/false" ecdsa-sha2-nistp384 …
```

Adding only `permitopen` to the existing one is also valid: it limits the destinations of `-L`. Without `restrict`, other kinds of forwarding remain allowed, and `check.sh` says so. `restrict,permitopen=…` without `port-forwarding` isn’t valid: `restrict` closes port forwarding and `permitopen` doesn’t reopen it. Nor is `port-forwarding` before `restrict`: the last one counts.

**Point 5.** `permitopen` looks at where `puente` connects when asked with `-L`. It doesn’t look at `-R`, which makes `puente` **listen** on a port and send whatever arrives to the supplier. In the trial, `rodillos` managed it. `AllowTcpForwarding local` in `sshd_config` closes it, and you can see it in the last line. And if a line had no `command`, whoever holds the key could run their own forwarding program on `puente`: that’s why the manual says closing port forwarding isn’t enough if a terminal remains.

Another defence is to limit what `puente` can open towards its neighbours, with a filter on that same machine, and to have each service ask for its own login.

## 6. The marble workshop’s report

**Point by point.**

1. **The first part is true and the second doesn’t follow.** The block isn’t in the file, but `wg show` shows what the interface uses today, and the crane’s key is still there. The tablet gets in and, because of rule 4, reaches `panel`, which stops machines.
2. **Correct, for what it tested.** Two new connections, one that has to get through and one that doesn’t, from the stated place. It matches rule 3 and the policy.
3. **False, and it will get worse after the restart.** `10.72.99.13` is inside `gerardo`’s `/24`. Today he can’t use it, because the crane’s `/32` is more specific. When the crane leaves the table, that address becomes his, and rule 4 lets him reach `panel`.
4. **False.** Rule 5 opens `entrada`, port 22, and port forwarding travels inside that. The line has `port-forwarding` without `permitopen`: it reaches everything `entrada` can, including `facturas`. It has no `command` either: they can run programs on `entrada`.

**Who reaches `panel`,** calculated with the two files, plus the SSH line:

| | Today | After the restart |
| --- | --- | --- |
| the lost tablet | **yes**, rule 4 | no: its key is gone |
| `gerardo`, with the crane’s address | no: dropped in the tunnel | **yes**, rule 4 |
| the saw company | yes, over SSH | yes, over SSH |

The list gives 6 of 7 both times. The number is the same and the failure is a different one.

**The changes, in order.** First, what’s happening now:

| Change | Test | What I expect |
| --- | --- | --- |
| 1. Remove rule 4 and load the filter | I can’t test with the tablet; I look at `sudo nft list ruleset` | the rule isn’t there. From now on, the policy drops a new connection to `panel` through the tunnel |
| 2. `sudo wg set wg0 peer 'GRUA/clave/inventada/para/la/clase////////0=' remove` | `sudo wg show wg0 allowed-ips` | two keys are left. Anything it had open is cut off too |
| 3. `gerardo` with `AllowedIPs = 10.72.99.11/32`, on the interface and in the file | from his laptop, to `cortes`; and with a trial restart, `wg show` again | it gets through, and the two lists say the same |
| 4. The saw company’s line: `restrict,port-forwarding,permitopen="10.72.30.13:8080",command="/usr/bin/false"` | with that key, forwarding to `panel` and to `facturas` | the first works, and `entrada` refuses the second |
| 5. `nora` to `facturas`, and to `cortes` | from her laptop, with new connections | the first gets through and the second doesn’t |

Doing 2 first is also valid: it cuts off the tablet sooner, and opens `gerardo`’s path for a few minutes. What’s best avoided is leaving 4 and the `/24` together.

For a change on the interface to last, it also goes in the file. For `gerardo`, on the interface: `sudo wg set wg0 peer 'GERARDO/clave/inventada/para/la/clase/////0=' allowed-ips 10.72.99.11/32`.

**What would change my mind** is `wg show` being from another router or from before the change, or `sshd_config` forbidding port forwarding for that account. **It can’t be known** whether anyone has used the tablet since yesterday, whether `gerardo` knows he has the whole network, or what the company got into over SSH. For the first, `sudo wg show wg0 latest-handshakes` would say when that key last completed a handshake with the router. Look at it before step 2: once the peer is removed, that information goes with it.
