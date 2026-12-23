---
original: 41215977d422
---
# The street organ workshop

**Help allowed: documentation** in parts 1 to 5: the class’s texts, the lab’s `README.en.md` and the manuals `wg(8)`, `nft(8)` and `sshd(8)`. It’s for looking up how something is written, not for being given the answer. In part 6, **no help**. Everything is free and needs no account.

That’s 180 minutes in six parts. You can stop at the end of any of them and carry on another day with what you saved under “To pick up later”. The best place to stop is after part 3, and part 6, which is without help, is best done on another day.

**Before checking**, write down what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence proves and something it doesn’t.

**What you need.** Paper, Python 3.9 or later and the lab’s folder. If you don’t have the path, run `git clone https://github.com/pathsto/ciberseguridad.git`. Then, from where you cloned it:

```sh
cd ciberseguridad/tramos/seguridad-redes/labs/06-acceso-remoto
python3 tunel.py
bash preparar.sh
```

The second command shows the ones you’ll use. The third sets up `trabajo/` (work) with four files to complete. `tunel.py` reads files and **calculates, it doesn’t observe:** it opens no connections and doesn’t use WireGuard, `nft` or SSH. Next to each result write “calculated by a program”.

The files and the output are in Spanish. `pasa` means it gets through and `no pasa` that it doesn’t; `bien` is right and `MAL`, wrong; `se descarta` means it’s dropped, `el túnel` is the tunnel, `el filtro`, the filter, `regla`, rule, `política`, policy, and `falta`, missing. In part 5, `el servidor lo acepta` means the server accepts it, and `el servidor lo rechaza`, that it refuses it.

**Only on what is yours.** The networks, the keys and the people in this practice are made up. Don’t try any of this against other people’s machines, and don’t use these keys on a real one.

**If something fails, don’t go on to the next step.** Write down the command and the message.

- If `python3` isn’t found, install Python from your system’s packages or from python.org.
- If `tunel.py` names a line of the file, that line is badly written or uses something the program doesn’t know. The `README.en.md` says what it understands. The program not knowing it doesn’t mean it’s wrong: write it with the words on that list.
- If `preparar.sh` says there’s already a `trabajo/` folder, rename it: your answers are in there.
- If you don’t have Bash, use `python3 tunel.py preparar` and `python3 tunel.py comprobar` with `paquetes`, `filtro`, `baja` or `ssh`.

## 1. What WireGuard says, in its own words (20 min)

Open the [WireGuard page](https://www.wireguard.com/) and read “Cryptokey Routing”, with its two example configurations.

1. For each idea, say whether the section supports it. If it does, copy the five or six words that show it. **Two of the five aren’t there:**
   - a) When sending, the list of allowed addresses works like a routing table.
   - b) When receiving, that same list works as an access control.
   - c) The list says which services on the network each peer can use.
   - d) A filter can ask “does it come from this IP, on this interface?” and trust the answer.
   - e) If a machine is lost, its key stops being valid on its own after a while.
2. The section says that administrators don’t need complicated firewall extensions. Does it say they don’t need a firewall? Quote the sentence.
3. In the server example, what happens if the peer `gN65…` sends a packet with source `10.192.122.4`? Which line decides it?

If the page doesn’t open, do point 3 with this configuration: the peer `gN65…` has `AllowedIPs = 10.10.10.230/32`, and `TrMv…` has `10.192.122.4/32, 192.168.0.0/16`. Note what was left unchecked.

**To pick up later:** save the five ideas with their quotes.

## 2. Which peer each packet goes to (30 min)

Fictional case. A workshop restores street organs, the crank instruments that used to be played in the street. `irma` works at the home of whoever owns the instrument, `bruno` keeps the accounts from his, and a `camioneta` (van) comes and goes with a tablet and a label printer. All three come in to the workshop over WireGuard. In `organillos/` (street organs) there are:

| File | What it is |
| --- | --- |
| `red.txt` | the router’s interfaces, the machines and the three peers |
| `permisos.txt` | what has to get through |
| `wg0.conf` | the tunnel, on the router |
| `paquetes.txt` | ten packets: five that leave through `wg0` and five that come in |

The machines: `dibujos` holds the drawings of the mechanisms, `cuentas` the accounts, `piezas` the spare parts, `puente` is the SSH server and `impresora`, the printer in the van.

1. **On paper**, make the table of the tunnel: each peer with its addresses, over IPv4 and over IPv6. One of them has a `/28` network. What’s the first address in that network, and the last?
2. Complete `trabajo/paquetes.txt`. For the ones that leave (`sale`), which peer they go to, or `nadie` (nobody). For the ones that come in (`entra`), `acepta` (accepts) or `descarta` (drops): only what the tunnel does, without thinking about the filter yet.
3. Note how many you expect to have right and run `bash check.sh paquetes`. It says which ones aren’t, not why. To look at one:

   ```sh
   python3 tunel.py sale organillos 10.61.40.5
   python3 tunel.py entra organillos irma 10.61.99.11
   ```

   The first takes the case and the destination. The second, the case, the peer whose key it arrived with and the source it carries inside.
4. Packet **i** carries an address that belongs to nobody at the workshop. Where could it have come from, with no ill intent on anyone’s part?
5. Someone reads packet **h**, sees `acepta` and says: “so the printer can get into `cuentas`”. What have they still not looked at?

**To pick up later:** save your table of the tunnel and `trabajo/paquetes.txt`.

## 3. Each person, on a single service (45 min)

`trabajo/filtro.nft` is the router’s filter, half done. The `input` chain is finished. In `forward` there are five rules: 1, 2 and 3 are fine too, and 5 is `irma`’s, over IPv4.

1. **The test, before.** `organillos/conexiones.txt` has 20 connections: 8 that have to get through and 12 that don’t. Read it and predict which ones come out wrong with the filter as it is. Then:

   ```sh
   python3 tunel.py probar organillos
   ```

   Each line says who decided: the tunnel, or the filter and with which rule.
2. Which rule let `irma` through to `dibujos`? Was it the one you expected? What would change if you added the missing ones **without touching anything else**?
3. Leave in `forward` only what `permisos.txt` asks for, over IPv4 and over IPv6. `bruno`’s over IPv4 is started for you:

   ```text
   iifname "wg0" ip saddr 10.61.99.12 ip daddr … tcp dport … counter accept comment "T2 bruno"
   ```

   `counter` counts the packets the rule decides and `comment` keeps a note next to it. They don’t change what gets through.
4. **Before checking**, choose one necessary connection and one that isn’t, and write which rule decides each.
5. Run `bash check.sh filtro`. It answers two things: whether everything in the table gets through and whether anything else does. It doesn’t say how to fix it.
6. Correct **one thing at a time**. To see who decided a connection, with your file:

   ```sh
   python3 tunel.py conecta organillos irma 10.61.99.11 10.61.30.12 8443 organillos/wg0.conf trabajo/filtro.nft
   ```

   It takes the case, who sends it, the source, the destination, the port, the tunnel configuration and the filter. If the same line fails three times, leave it written down with what you tried: that gets submitted too.
7. Repeat the test from point 1 with your filter: `python3 tunel.py probar organillos organillos/wg0.conf trabajo/filtro.nft`. Look at 17 and 18: both carry someone else’s address. Who stops each one?
8. Make a copy of your filter, remove `iifname "wg0"` from one rule and use `conecta` to see what happens if the connection comes from `afuera` with that person’s address.

**What this result doesn’t prove.** `check.sh` tests one example of each kind of connection that your rules, the table and the tunnel distinguish. It doesn’t look at `ping`, and it doesn’t know whether `nft` accepts the file or whether each service also asks for its own password.

**To pick up later:** save what made you correct it and a copy of `trabajo/filtro.nft` under another name: in part 4 you’re going to change it.

## 4. A laptop has been lost (25 min)

It’s `bruno`’s. He doesn’t know where he left it. Until he has another one, he won’t be working remotely.

1. Before touching anything, write what you’d cut off first and why, and which connections have to keep working afterwards.
2. Make the removal (`baja`) in `trabajo/wg0.conf` and in `trabajo/filtro.nft`. Run `bash check.sh baja` and then the whole list. `sin-bruno` (without bruno) says that his must not get through now:

   ```sh
   python3 tunel.py probar organillos trabajo/wg0.conf trabajo/filtro.nft sin-bruno
   ```

3. Those files aren’t the running router. Write the exact command that takes `bruno` out of the running interface, what each word does and which command shows you he’s no longer there. Save it in your notes: there’s nowhere to run it here.
4. Test the two half-done removals, with `conecta` and the path to `cuentas`: only the new filter with the earlier tunnel (`organillos/wg0.conf`), and only the new tunnel with the copy of your filter from part 3. Do both stop a **new** connection? How do they differ for one that was already open, and for whoever gets that address next year?
5. Does anything have to change on `irma`’s laptop or on the tablet? And what else was on the lost one?

**To pick up later:** save the two files and your command.

## 5. The other door: SSH (30 min)

Two suppliers don’t use the tunnel. They come in over SSH to the `visitas` account on the server `puente` and from there, with port forwarding, they reach what they need: `fuelles` (bellows), `piezas`, TCP 8080; `rodillos` (rollers), `dibujos`, TCP 8443. `ssh/authorized_keys` has the two lines, and `ssh/salidas.txt`, a trial with them on a real SSH server.

1. Read only `ssh/authorized_keys`. Which of the two looks more limited? Write what each one can reach.
2. Open `ssh/salidas.txt`. In the trial everything ran on a single machine, and each machine in the case is an address `127.0.30.x`: `piezas`, which is `10.61.30.13`, is `127.0.30.13` there. Which one allows forwarding to any service? Quote the line that shows it and the one that shows the other doesn’t.
3. Look at the trial’s `ss` list, which shows the open connections as `de` (from) … `a` (to). `127.0.50.7` plays the supplier. The other one was opened by `sshd`, on `puente`. The note below the list explains why it leaves from `127.0.0.1` there: on a single machine the system gives it that address, and at the workshop it would leave from `puente`’s, `10.61.30.20`. Which of the two does the workshop’s router see, standing between the internet and `puente`? Why can’t the filter from part 3 stop the other one?
4. Correct the `fuelles` line in `trabajo/authorized_keys`: only `piezas`, TCP 8080, and nothing else. Don’t change the key or the other line. Predict, and check with `bash check.sh ssh`. To ask about one destination:

   ```sh
   python3 tunel.py redirige trabajo/authorized_keys fuelles 10.61.30.12 8443
   ```

5. What does `permitopen` leave without a limit? Look for it at the end of `salidas.txt`. What closes it?

**To pick up later:** save your line and your three quotes.

### Optional: the tunnel on your virtual machine

That’s about 40 more minutes, which **aren’t** in the 180. **This lab hasn’t been run yet:** `laboratorio.sh` and its commands were written from the documentation, and there’s no reference output. You need Linux, `sudo`, `iproute2`, `procps`, `nftables`, `wireguard-tools` and Python. Read the script before giving it `sudo`: it sets up the router and the three machines with network namespaces, which are separate networks inside the same machine, and generates new keys that are deleted with them. Don’t use them for anything else.

1. `sudo bash laboratorio.sh armar` (set up). It shows each peer’s public key: they’re this run’s, not the ones in `wg0.conf`.
2. `sudo bash laboratorio.sh probar` (test), still without a filter. The ones that shouldn’t have got through come out as `MAL`: that’s the control test. If a necessary one doesn’t open, find out why before going on.
3. `sudo bash laboratorio.sh cargar trabajo/filtro.nft` (load), or the copy you saved in part 3, and `probar` again.
4. Take `bruno` out of the interface, with the key `armar` showed: `sudo ip netns exec sr06-r1 wg set wg0 peer 'KEY' remove`. Predict and run `sudo bash laboratorio.sh probar sin-bruno`.
5. `sudo bash laboratorio.sh ver` (see) shows the router’s tunnel and filter. Is there anything left of `bruno`?
6. `sudo bash laboratorio.sh borrar` (delete). Run this too if something stopped halfway.

`probar` skips what comes from outside and what uses someone else’s address: that remains only calculated.

## 6. The marble workshop’s report (30 min)

**No help** and without running `tunel.py` until the end. Fictional case.

A workshop cuts marble. In `servicios` are `cortes` (cuts, `10.72.30.11`), `facturas` (invoices, `10.72.30.12`), `panel` (`10.72.30.13`), which shows and **stops** the machines, and `entrada` (entrance, `10.72.30.20`), with SSH. This is what’s needed:

| Row | From | To | Port |
| --- | --- | --- | --- |
| M1 | `gerardo` | `cortes` | TCP 8443 |
| M2 | `nora` | `facturas` | TCP 8443 |
| M3 | outside | `entrada` | TCP 22, the company that maintains the saws |

Yesterday the crane’s tablet (`grua`), which used `panel`, was lost. This is the `wg0.conf` file after yesterday’s change:

```text
[Peer]                                                        # gerardo
PublicKey = GERARDO/clave/inventada/para/la/clase/////0=
AllowedIPs = 10.72.99.0/24

[Peer]                                                        # nora
PublicKey = NORA/clave/inventada/para/la/clase////////0=
AllowedIPs = 10.72.99.12/32
```

This is what the router answers today to `sudo wg show wg0 allowed-ips` (made-up output, in the form the command has):

```text
GERARDO/clave/inventada/para/la/clase/////0=	10.72.99.0/24
NORA/clave/inventada/para/la/clase////////0=	10.72.99.12/32
GRUA/clave/inventada/para/la/clase////////0=	10.72.99.13/32
```

The `forward` filter, with policy `drop`:

```text
ct state established,related accept                                             # 1
iifname "wg0" ip saddr 10.72.99.11 ip daddr 10.72.30.11 tcp dport 8443 accept   # 2
iifname "wg0" ip saddr 10.72.99.12 ip daddr 10.72.30.12 tcp dport 8443 accept   # 3
iifname "wg0" ip saddr 10.72.99.13 ip daddr 10.72.30.13 tcp dport 8080 accept   # 4
iifname "afuera" ip daddr 10.72.30.20 tcp dport 22 accept                       # 5
```

And the saw company’s line on `entrada`, which should only be good for looking at `panel`, TCP 8080:

```text
restrict,port-forwarding ecdsa-sha2-nistp384 AAAA… sierras
```

Whoever made the change handed in this report:

> 1. I deleted the crane’s block from `wg0.conf`. The lost tablet can’t get in any more.
> 2. Nora reaches `facturas` and not `cortes`. I tested it with two new connections from her laptop.
> 3. Rule 4 is still there, but it does no harm: without the crane’s key, nobody can use the address `10.72.99.13`.
> 4. The saw company can only reach `entrada`: rule 5 opens that machine and port 22 for them, and nothing else.

Submit:

- a verdict on each point: what the evidence supports and what it doesn’t;
- what happens **today** and what will happen when the router restarts and reads the file, if nobody changes anything else. Both times, look at who can reach `panel`;
- the changes you’d make, **in order**, with the test you’d do after each one, from where, and what you expect to see;
- what would make you throw your explanation out and what you can’t know from what’s here.

Only then run both and compare. `en-uso.conf` (in use) is what `wg show` showed:

```sh
python3 tunel.py probar marmol marmol/en-uso.conf marmol/filtro.nft
python3 tunel.py probar marmol
```

**To pick up later:** save your verdict before opening the solution.

> **Source:** “Cryptokey Routing”, on the [WireGuard page](https://www.wireguard.com/). The form of the commands and of `wg show`, from [wg(8)](https://manpages.debian.org/trixie/wireguard-tools/wg.8.en.html); that of the rules, from [nft(8)](https://manpages.debian.org/trixie/nftables/nft.8.en.html); the options on each line, from [sshd(8)](https://manpages.debian.org/trixie/openssh-server/sshd.8.en.html). The commands in the optional lab, also from [ip-netns(8)](https://manpages.debian.org/trixie/iproute2/ip-netns.8.en.html) and [ip-link(8)](https://manpages.debian.org/trixie/iproute2/ip-link.8.en.html). All of them are only linked. The cases, the keys, the tables and the program are our own.
