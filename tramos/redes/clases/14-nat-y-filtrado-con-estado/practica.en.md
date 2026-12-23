---
original: 05e3c9e3bc92
---
# Predict what gets in and what doesn’t

**Help allowed: documentation** in parts 1 to 4: the class’s texts, the lab’s `README.en.md`, the `nft(8)` manual and the source for part 1. It’s for looking up how something is written, not for being given the finished prediction. In part 5, **no help**. Everything is free and needs no account.

It’s 190 minutes in five parts. You can stop at the end of any of them and carry on another day with what you saved under “To pick up again.” If you do it over two days, the best place to stop is after part 3.

**Before checking**, write what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence proves and something it doesn’t.

**What you need.** Paper, Python 3.9 or later and the lab folder. If you don’t have the path, run `git clone https://github.com/pathsto/ciberseguridad.git`. Then, from where you cloned it:

```sh
cd ciberseguridad/tramos/redes/labs/14-nat-y-filtrado
python3 filtro.py
```

The last command shows the ones you’re going to use. `filtro.py` reads rules and packets written in files and applies to them what you saw in the readings. **It calculates, it doesn’t observe:** it doesn’t open connections, it doesn’t look at your computer’s network and it doesn’t use `nft`. Next to each result write “calculated by a program.” Its output is in Spanish; `README.en.md` translates it.

**Only on what is yours.** The rules and tests in this practice are for your own lab router. Don’t test ports on other people’s machines.

**If something fails, don’t go on to the next step.** Write down the command and the message.

- If `python3` isn’t found, install Python from your system’s packages or from python.org.
- If `filtro.py` names a line in the file, that line is badly written or uses something the program doesn’t know. `README.en.md` says what it understands.
- If `preparar.sh` says there is already a `trabajo/` folder, rename it: your answers are in there.

## 1. Translation in the source (20 min)

1. In [RFC 3022](https://www.rfc-editor.org/rfc/rfc3022.html), find §2.2, “Overview of NAPT,” and its figure 3. Copy by hand the four source and destination groups: way there inside, way there outside, way back outside and way back inside. Mark which piece of data changed in each pair.
2. Answer with the text in front of you:
   - Which port did the machine use, and which port did the router assign it?
   - What does it use instead of the port for a `ping`?
   - According to the section’s last paragraphs, whom is what starts outside considered to be addressed to? What is the exception?
3. The text says that in that setup sessions have to start on the local network. Is that a rule someone chose to protect it, or a consequence of how translation works? Find which sentence makes you decide.

If the page doesn’t open, do points 1 and 2 with reading 1 and note that they weren’t checked against the source.

**To pick up again:** save the four groups and your answers.

## 2. Two captures of the same morning (35 min)

`capturas/dentro.txt` and `capturas/fuera.txt` show a morning at the bookshop, seen from the router’s two interfaces, inside and outside. **They aren’t captures from a network:** `filtro.py` calculated them, in an abbreviated version of `tcpdump`’s format. Each line has a label, `d1` or `f1`. The router uses these two rules, already written in `reglas/nat.nft`, and **no filter**:

```text
iifname "fuera" ip daddr 203.0.113.5 tcp dport 443 dnat to 192.168.30.80
oifname "fuera" masquerade
```

The first is the fixed rule for the `catalogo`. The second changes the source of what goes out to the router’s address.

1. **By hand**, join each inside line to the outside line that is the same packet. In the TCP ones that have it, the `seq` number doesn’t change when translated. Write down what was modified in each pair: source, destination, port.
2. With those pairs, build the table: protocol, inside, outside, who it’s talking to, and whether the conversation started inside or outside.
3. Two outside lines have no partner inside. Which ones? For each, write which entry or fixed rule is missing and whom it ended up addressed to.
4. In `f3` there is a port nobody inside used. Why? If you had only `capturas/fuera.txt`, could you say which machine sent `f1`?
5. Compare with the program’s table. It shows each entry as two lines: how the first packet came in and how the reply has to come in.

   ```sh
   python3 filtro.py tabla reglas/nat.nft paquetes/manana.txt
   ```

   To move it into your table, look at the first entry: `ida` (way there) gives you “Inside,” `192.168.30.20:51000`, and “Who it’s talking to,” `198.51.100.7:443`; the destination of `vuelta` (way back), `203.0.113.5:51000`, is “Outside.” If the conversation started outside it’s the other way round: “Inside” is the source of `vuelta`, and `ida` gives you the other two.

   There are two more entries than in yours. Which ones are they, and what is different about them?
6. **No entry.** Read `paquetes/sin-entrada.txt`: it’s three packets that aren’t replies to anything of yours. Predict, for the first two, whether they reach a machine inside. Only then:

   ```sh
   python3 filtro.py pasar reglas/nat.nft paquetes/sin-entrada.txt
   ```

   Write in two sentences what the second one shows about the claim “with NAT we’re protected.”

**To pick up again:** save the pairs, the table and the two sentences.

## 3. Which rule decides (45 min)

This is the filter in `reglas/orden.nft`. The tablet is `192.168.30.21`. The translation is the one from part 2.

```text
chain input {
    type filter hook input priority filter; policy drop;
    ct state established,related accept                              # 1
    iifname "dentro" tcp dport 22 accept                             # 2
}
chain forward {
    type filter hook forward priority filter; policy drop;
    ct state invalid drop                                            # 1
    iifname "dentro" ip saddr 192.168.30.21 tcp dport 443 accept     # 2
    iifname "dentro" ip saddr 192.168.30.21 drop                     # 3
    ct state established,related accept                              # 4
    iifname "dentro" tcp dport 443 accept                            # 5
    iifname "fuera" tcp dport 443 accept                             # 6
    iifname "dentro" udp dport 53 accept                             # 7
}
```

1. Read `paquetes/orden.txt`. **By hand**, make a table for the ten packets: state, chain, rule that decides (or policy) and whether it goes through. Do them in order: each one’s state depends on the earlier ones. If you’re unsure, after the fifth do point 2 looking only that far: a wrong state early on carries over to the rest.
2. Check with `python3 filtro.py pasar reglas/orden.nft paquetes/orden.txt`. For each difference, find which step it was in: translation, state, chain or order.
3. Without running anything, answer. Then check it in a copy, for example `reglas/orden-copia.nft`:
   - What changes if rules 2 and 3 in `forward` are swapped?
   - Which packet shows that rule 6 opens more than the `catalogo`? Which condition would you add to it?
4. **A new round.** `bash preparar.sh` sets up in `trabajo/` seven rules in random order and eight packets. Read `trabajo/ronda.nft` and `trabajo/ronda.txt` and fill in `trabajo/respuestas.txt` by hand, with the number of the rule that decides or the word `politica`. Write down how many you expect to have right and run `bash check.sh ronda`. If you don’t have Bash, use `python3 filtro.py preparar` and `python3 filtro.py comprobar ronda`.

**To pick up again:** save the two tables and your round, with the answers you corrected.

## 4. Allow only what is planned (50 min)

This is what the bookshop wants to allow, over IPv4 **and over IPv6**:

| Row | From | To | What |
| --- | --- | --- | --- |
| 1 | any machine inside | outside | TCP 443 and UDP 53, with their replies |
| 2 | outside | the `catalogo`, `192.168.30.80` and `2001:db8:30::80` | TCP 443, with its replies |
| 3 | inside | the router | TCP 22 |
| 4 | both sides | the router | the neighbor and router announcement messages IPv6 needs |
| 5 | outside | the machine that opened the connection | the notice that a packet doesn’t fit, if it’s about an open connection |
| 6 | anyone | anyone | everything else, **no** |

The table says nothing about `ping`. RFC 4890 recommends not dropping it on IPv6. Decide for yourself, write down why, and know that the checker doesn’t look at it.

1. **First look at one that fails.** `reglas/solo-ipv4.nft` meets several rows and is in a `table ip`. Predict which of the eight packets in `paquetes/seis.txt` go through and what decides each one. Check with `python3 filtro.py pasar reglas/solo-ipv4.nft paquetes/seis.txt`. Does the neighbor ones going through mean that someone allowed them?
2. Write your rules in `trabajo/reglas.nft`. The translation is already there and the chains have policy `accept`. Next to each rule, in a comment with `#`, put which row it meets. If a rule doesn’t meet any, remove it.

   Row 2 comes half done. For IPv4, in `forward`, it’s ready. You complete the IPv6 one:

   ```text
   iifname "fuera" ip daddr 192.168.30.80 tcp dport 443 accept    # row 2, IPv4
   iifname "fuera" ip6 daddr … tcp dport … accept                 # row 2, IPv6
   ```

   If you copy a form from the manual and the program doesn’t know it, that doesn’t mean it’s wrong: write it with the words in `README.en.md`.
3. **Before checking**, choose three rows. For each one, a packet that has to go through and one that doesn’t, and which rule decides them. One of the three has to be row 4 or 5.
4. Run `bash check.sh reglas` (or `python3 filtro.py comprobar reglas`). It tests 48 cases, with addresses and ports that change on each run. For each one that fails, it says the packet and what decided it. Correct **one thing at a time** and run it again: sometimes a fix uncovers another case.

   If the same case fails three times, leave the file and follow that packet by hand, as in part 3: which chain sees it? which rule matches first? If it still doesn’t work, look at how the rules in `reglas/orden.nft` are written. An unsolved row, with what you tried, can be submitted too.

   Need to stop here? Do it once no case for rows 3 and 4, which belong to `input`, fails, and save `trabajo/reglas.nft`.
5. Make a copy of your rules and delete the one for the neighbor messages. Which rows fail? On a real network, would you notice right away?

**What this result doesn’t prove:** that `nft` accepts the file, that a network works, or that **everything** else is closed. The program understands a small part of the language and tests a sample: an extra rule can open a port that isn’t in it. That’s why point 2 asks which row each rule meets.

### Optional: on your virtual machine

It’s about 40 more minutes, which **aren’t** in the 190. **This lab has not been run yet:** `laboratorio.sh`, the rules and the commands were written from the documentation. There is no reference output. You need Linux, `sudo`, `iproute2`, `procps`, `nftables`, `curl`, `tcpdump` and Python. Read the script before giving it `sudo`: it sets up three machines with network namespaces and loads the rules **only** into the simulated router.

1. `sudo bash laboratorio.sh armar` and `sudo bash laboratorio.sh cargar trabajo/reglas.nft`. If `nft` rejects a line, write down the message: it’s something the program didn’t see.
2. In another terminal, a test server on the `catalogo`, with an empty folder. It stays running; when you finish, stop it with Ctrl+C:

   ```sh
   sudo ip netns exec rd14-adentro python3 -m http.server 443 --bind :: --directory "$(mktemp -d)"
   ```

3. Predict and test from outside, first what has to work and then what doesn’t. `-m 5` cuts the wait after five seconds:

   ```sh
   sudo ip netns exec rd14-afuera curl -m 5 http://203.0.113.5:443/
   sudo ip netns exec rd14-afuera curl -m 5 'http://[2001:db8:30::80]:443/'
   sudo ip netns exec rd14-afuera curl -m 5 'http://[2001:db8:30::20]:443/'
   ```

   The third goes to the `caja`’s address. In this lab both addresses belong to the same machine and the server listens on all of them: if the second replies and this one doesn’t, it was the router that stopped it.
4. Empty what each machine remembers about its neighbors and repeat the second attempt:

   ```sh
   sudo ip -n rd14-afuera -6 neigh flush dev eth0
   sudo ip -n rd14-adentro -6 neigh flush dev eth0
   sudo ip -n rd14-r1 -6 neigh flush dev dentro
   sudo ip -n rd14-r1 -6 neigh flush dev fuera
   ```

   Then load the copy without the neighbor rule, empty again and compare.
5. To see real translation, leave a capture running on each of the router’s interfaces, in two terminals, and repeat the first attempt:

   ```sh
   sudo ip netns exec rd14-r1 tcpdump -n -i fuera tcp
   sudo ip netns exec rd14-r1 tcpdump -n -i dentro tcp
   ```

6. `sudo bash laboratorio.sh borrar`. Run this too if something was cut off halfway.

**To pick up again:** save `trabajo/reglas.nft` with its comments and, if you did the optional part, what was observed.

## 5. The radio station’s report (40 min)

**No help**, and without running `filtro.py` until the end. Fictional case.

A neighborhood radio station has a server, `aire` (`192.168.40.10` and `2001:db8:40::10`), which broadcasts on TCP 8000 and has to be available to listeners anywhere, and a `consola` (mixing console, `192.168.40.30` and `2001:db8:40::30`), which is operated from a page on TCP 8080 and must **not** be possible to open from outside. The `cabina` (booth, `192.168.40.21` and `2001:db8:40::21`) is on the same network as both. The router is `203.0.113.60` on the outside. It has a fixed rule that takes TCP 8000 to `aire`, translates what goes out and uses this filter:

```text
table inet filtro {
    chain input {
        type filter hook input priority filter; policy drop;
        iifname "lo" accept                                  # 1: what the router sends itself
        ct state established,related accept                  # 2
        meta l4proto ipv6-icmp drop                          # 3: all ICMPv6
        iifname "dentro" tcp dport 22 accept                 # 4
    }
    chain forward {
        type filter hook forward priority filter; policy accept;
        ct state established,related accept                  # 1
        iifname "fuera" tcp dport 8000 accept                # 2
        iifname "fuera" ip daddr 192.168.40.0/24 drop        # 3
    }
}
```

Whoever configured it wrote this report:

> 1. From a phone on mobile data, `http://203.0.113.60:8080/` doesn’t open. The console is closed to those outside.
> 2. The table is `inet`, so rule 3 in `forward` closes it over IPv6 too.
> 3. Just in case, I tested over IPv6 from the booth and the console opens. That’s as expected: from inside you can.
> 4. After loading the rules, IPv6 worked for a while and then stopped across the whole station. IPv4 is still fine. The provider’s IPv6 must be unstable.
> 5. I still deleted rule 3 in `input` to test, and a while later IPv6 still wasn’t working. So it wasn’t that, and I put it back.

Submit:

- a verdict on each point: what the evidence supports and what it doesn’t;
- for the console: which rule decides an attempt from outside over IPv4 to `203.0.113.60:8080`, and which one an attempt over IPv6 to `[2001:db8:40::30]:8080`;
- the two changes you would make first, in order, with the test you would run after each one, **from where**, and what you expect to see;
- something else those rules leave open and the report doesn’t mention;
- what would make you throw your explanation out, and what you can’t know from what is here.

Only then run `python3 filtro.py pasar reglas/radio.nft paquetes/radio.txt` and compare. Make your changes in a copy, one at a time, and run it again.

**To pick up again:** save your verdict before opening the solution.

> **Source:** §2.2 of [RFC 3022](https://www.rfc-editor.org/rfc/rfc3022.html), in part 1. The messages IPv6 needs, from §§4.3.1 and 4.4.1 of [RFC 4890](https://www.rfc-editor.org/rfc/rfc4890.html). The form of the rules, from [nft(8)](https://manpages.debian.org/trixie/nftables/nft.8.en.html). The lab’s commands, from [ip-netns(8)](https://manpages.debian.org/trixie/iproute2/ip-netns.8.en.html) and [veth(4)](https://man7.org/linux/man-pages/man4/veth.4.html). All of that is only linked. The cases, the rules, the packets and the program are our own.
