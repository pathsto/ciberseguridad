---
original: 5cecd29b74a1
---
# The sail loft’s filter

**Help allowed: documentation** in parts 1 to 4: the class’s texts, the lab’s `README.md`, the `nft(8)` manual and the guide in part 1. It’s for looking up how something is written, not for being given the finished review. In part 5, **no help**. Everything is free and needs no account.

That’s 185 minutes in five parts. You can stop at the end of any of them and carry on another day with what you saved under “To pick up later”. The best place to stop is after part 2, and part 5, which is without help, is best done on another day.

**Before checking**, write down what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence proves and something it doesn’t.

**What you need.** Paper, Python 3.9 or later and the lab’s folder. If you don’t have the path, run `git clone https://github.com/pathsto/ciberseguridad.git`. Then, from where you cloned it:

```sh
cd ciberseguridad/tramos/seguridad-redes/labs/04-revisar-un-filtro
python3 revisar.py
bash preparar.sh
```

The second command shows the ones you’ll use. The third sets up `trabajo/` (work), with a sheet and a copy of the rules. `revisar.py` reads a network, a table and some rules written in files. **It calculates, it doesn’t observe:** it opens no connections, doesn’t look at your computer’s network and doesn’t use `nft`. Next to each result write “calculated by a program”.

The files and the output are in Spanish. `pasa` means it gets through and `no pasa` that it doesn’t; `bien` is right and `MAL`, wrong; `regla` is rule, `política`, policy, and `falta`, missing.

**Only on what is yours.** The networks in this practice are made up. Don’t test connections against other people’s machines or change the filter of a network you don’t manage.

**If something fails, don’t go on to the next step.** Write down the command and the message.

- If `python3` isn’t found, install Python from your system’s packages or from python.org.
- If `revisar.py` names a line of the file, that line is badly written or uses something the program doesn’t know. The `README.en.md` says what it understands. The program not knowing it doesn’t mean it’s wrong: write it with the words on that list.
- If `preparar.sh` says there’s already a `trabajo/` folder, rename it: your answers are in there.
- If you don’t have Bash, use `python3 revisar.py preparar`, `python3 revisar.py comprobar revision` and `python3 revisar.py comprobar reglas`.

## 1. What the guide says, and what it doesn’t (25 min)

Open [SP 800-41 Rev. 1](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-41r1.pdf) and read §5.2.2 (pages 5-4 and 5-5 of the document) and §5.5 (pages 5-7 and 5-8).

1. For each idea, note which section it’s in, copy the five or six words that support it and put it in your own words. **Two of the six aren’t in those sections:**
   - a) Rules have to be as specific as possible about the traffic they control.
   - b) A rule that has counted no packets since the last review can be removed.
   - c) A rule’s comment helps someone else know why it was made.
   - d) A log is kept of decisions and of changes to the rules.
   - e) Each rule has a date, and stops applying when it arrives.
   - f) It’s best to review at regular intervals, and not only in an audit or an emergency.
2. §5.2.2 advises putting the rules that match most often as high as possible, so that the firewall runs faster. In a list where the first match decides, when does moving a rule change the result, and when doesn’t it?
3. §5.5 says that lists get more complicated over time. What does it ask you to look at in each review, besides the rules?

If the page doesn’t open, or if the 25 minutes are up and you still have reading left, do point 2 with what you know and note what was left unchecked.

**To pick up later:** save the six ideas with their section.

## 2. What each rule does (45 min)

Fictional case. A sail loft cuts and sews sails for boats. Its router joins three networks, `oficina` (office), `taller` (workshop) and `servidores` (servers), and gives no way out to the internet. Today is 18 March 2027 and it’s your turn to review the filter. In `veleria/` there are five files to read:

| File | What it is |
| --- | --- |
| `red.txt` | the three networks and their machines |
| `permisos.txt` | what has to get through, with the owner of each row |
| `tareas.txt` | what runs on its own, and when |
| `actual.nft` | today’s rules, with their counters and since when they’ve been counting |
| `trafico.txt` | the connections that rule 3 of `forward` accepted |

The machines: `diseno` is design, `cuentas` is accounts, `corte` is the table that cuts the cloth, `tableta` is the tablet, `medidor` measures the rolls, `moldes` holds the patterns, `pedidos` the orders and `copias` the backups.

1. Read the four `input` rules, the chain that sees what is addressed to the router itself. They’re fine and don’t need touching: 3 and 4 are the model of how to write one.
2. **On paper**, for each `forward` rule, from 3 to 10: which row it meets, whether another one decides first and whether it allows something no row asks for. There’s one that never decides because another shadows it, one that is repeated and one that is too broad.
3. Three rules have their counter at zero. For each one, write a connection that meets all its conditions and which rule you think decides it. Then ask. The last four values are the interface it comes in through, the source, the destination and the port:

   ```sh
   python3 revisar.py decide veleria veleria/actual.nft oficina 10.47.10.22 10.47.30.40 22
   ```

4. One of those three is needed. Which file shows it? What do you have to work out with the dates?
5. Fill in `trabajo/revision.txt`. It takes these words in Spanish: `tapada N` (shadowed: it never decides, because rule N decides first and orders the opposite), `repetida N` (repeated: it never decides, because rule N decides first and orders the same), `amplia` (too broad: it lets through something no row asks for, even with a true source) and `sirve` (useful: it decides something and isn’t too broad, even if its counter is at zero). Note how many you expect to have right and run `bash check.sh revision`. It says which ones aren’t, not why.
6. Cross `trafico.txt` with `permisos.txt`. Two lines have no row. What would you do with each? One of the two shows something about a rule you’ve already reviewed: what? And the other way round, which of the office’s permissions weren’t seen in those nine days?

**To pick up later:** save `trabajo/revision.txt` and what you were going to ask, and whom.

## 3. Narrow the filter (55 min)

1. **The test, before.** `veleria/conexiones.txt` has 25 connections: 11 that have to get through (`si`) and 14 that don’t (`no`). Read it and predict which ones go wrong with today’s rules. Then:

   ```sh
   python3 revisar.py probar veleria
   ```

2. Edit the `forward` chain in `trabajo/reglas.nft`, which starts as a copy of the current one. It has to meet `permisos.txt`, and nothing more. You can delete the counters’ numbers: `counter` on its own starts from zero.

   Row P2 comes half done:

   ```text
   iifname "oficina" ip saddr 10.47.10.21 ip daddr 10.47.30.20 tcp dport 8443 counter accept comment "motivo: P2 guardar moldes; dueño: diseño; revisar: …"    # IPv4
   iifname "oficina" ip6 saddr … ip6 daddr … tcp dport … counter accept comment "…"                                                                          # IPv6
   ```

3. Give each rule that names an interface, an address or a port a `comment` with `motivo: …; dueño: …; revisar: YYYY-MM-DD`, or, in English, `reason: …; owner: …; review: YYYY-MM-DD`. At the sail loft the review is set, at most, a year ahead. For row P5, choose a date by which there’ll be something to look at.
4. **Before checking**, choose one necessary connection and one that isn’t, and write down which rule decides each, over IPv4 and over IPv6.
5. Run `bash check.sh reglas`. It answers four things: whether everything necessary gets through (`todo lo necesario pasa`), whether anything extra does (`no pasa nada que ninguna fila pida`), whether there are rules that never decide (`todas las reglas deciden algo`) and whether any comment is missing (`cada regla tiene motivo, dueño y fecha`). It doesn’t say how to fix it. The lines that say **“un origen imposible ahí”** (a source that’s impossible there) belong to part 4: leave them for now.
6. Correct **one thing at a time**. If you don’t understand who decided something, ask with `decide` and your file. If the same line fails three times, leave it written down with what you tried: that gets submitted too.
7. Make a copy of your file and delete one IPv6 rule from it. Predict what will fail and check it with `python3 revisar.py probar veleria` and the name of the copy.

**What this result doesn’t prove.** `check.sh` tests one example of each kind of connection that your rules and the table distinguish: TCP, UDP, ICMP error messages and one other protocol. It doesn’t look at `ping`, and it doesn’t know whether `nft` accepts the file or whether the server answers. And it compares with the table: if the table is missing a row, the filter cuts that task off and the program says it’s fine.

**To pick up later:** save `trabajo/reglas.nft` and what made you correct it.

## 4. The source, and how to go back (30 min)

1. Predict what happens, with **your** rules, if a connection comes in through `taller` claiming to come from `diseno` and going to `pedidos`, TCP 8080, over IPv4 and over IPv6. And one that comes in through `oficina` claiming to come from `corte`, towards `moldes`, TCP 8443? Check it with `decide`.
2. Add the rejection of sources that can’t come from each interface, for all three and for both families. Decide where it goes and why. These rules carry a reason, an owner and a date too.
3. Run `bash check.sh` until both parts come out right. Then repeat the test from part 3 with your file: `python3 revisar.py probar veleria trabajo/reglas.nft`. Compare line by line with the earlier one. `check.sh` tests only new connections: it doesn’t warn you if your source rules ended up below the `established` one. Check that yourself, against the reason you gave in point 2.
4. Does a machine in `taller` that uses `corte`’s address reach `moldes`? Which rule would prevent it?
5. Write `trabajo/vuelta.txt` as if you were going to load this into the sail loft’s router, which you reach over SSH from `diseno`:
   - the exact commands to save what is there, check the new file without loading it and leave the way back scheduled, and what each one does;
   - which five connections you test first, from where, and which one would make you go back;
   - what you won’t be able to confirm that day, and which date you write down to look at it.

### Optional: on your virtual machine

That’s about 40 more minutes, which **aren’t** in the 185. **This lab hasn’t been run yet:** `laboratorio.sh`, `conectar.py` and the commands were written from the documentation, and there’s no reference output. You need Linux, `sudo`, `iproute2`, `procps`, `nftables` and Python. Read the script before giving it `sudo`: it builds the three networks and the router with network namespaces, and touches **only** the simulated router’s rules.

1. `sudo bash laboratorio.sh armar` and `sudo bash laboratorio.sh probar`. With no rules yet, every connection has to open: the ones that shouldn’t get through come out as `MAL`. It’s the control test. If one doesn’t open, find out why before going on.
2. `sudo bash laboratorio.sh cargar veleria/actual.nft` and then `sudo bash laboratorio.sh guardar`: it’s your copy for going back.
3. `sudo bash laboratorio.sh cargar trabajo/reglas.nft`. If `nft` rejects a line, write down the message: it’s something `revisar.py` didn’t see. Predict and repeat `probar`.
4. `sudo bash laboratorio.sh ver` shows what is loaded, with the counters. Which rule counted `medidor`’s connection? Do your `comment`s appear? And what you wrote after `#`?
5. `sudo bash laboratorio.sh volver`, and `probar` again: the extra ones have to get through again.
6. `sudo bash laboratorio.sh borrar`. Run this too if something was cut short halfway.

`probar` skips the connections with an impossible source: those remain only calculated.

**To pick up later:** save `trabajo/reglas.nft`, `trabajo/vuelta.txt` and the two tests.

## 5. The ice factory’s report (30 min)

**No help**, and without running `revisar.py` until the end. Fictional case.

An ice factory has three networks. In `planta` (plant) are `camara` (`10.83.10.11`), which measures the cold, and `balanza` (`10.83.10.12`), the scale that weighs the bags. In `despacho` (dispatch), `mostrador` (the counter, `10.83.20.21`) and `reparto` (delivery, `10.83.20.22`). In `servicios` (services), `temperaturas` (`10.83.30.11`) and `etiquetas` (labels, `10.83.30.12`). All of them also have IPv6, except `balanza`. This is what’s needed:

| Row | From | To | Port | Families |
| --- | --- | --- | --- | --- |
| H1 | `camara` | `temperaturas` | TCP 8443 | IPv4 and IPv6 |
| H2 | `balanza` | `etiquetas` | TCP 9100 | IPv4 |
| H3 | `mostrador` | `temperaturas` | TCP 8443 | IPv4 and IPv6 |

The earlier filter, with the counters for nine days. The policy is `drop`:

```text
ct state established,related accept                                                     # 1:  96110
ct state invalid drop                                                                   # 2:     12
iifname "planta" oifname "servicios" accept                                             # 3:   5220
iifname "planta" ip daddr 10.83.30.12 tcp dport 9100 drop                               # 4:      0
iifname "planta" ip saddr 10.83.10.12 ip daddr 10.83.30.12 tcp dport 9100 accept        # 5:      0
iifname "despacho" ip daddr 10.83.30.11 tcp dport 8443 accept                           # 6:    188
iifname "despacho" ip6 daddr 2001:db8:83:30::11 tcp dport 8443 accept                   # 7:     95
```

Whoever reviewed it loaded a new filter, with no machines working, and submitted this report:

> 1. Rules 4 and 5 have their counter at zero: they never decided anything. I left them where they were, because they make no difference.
> 2. Rule 3 was too broad. In its place I put `iifname "planta" ip saddr 10.83.10.11 ip daddr 10.83.30.11 tcp dport 8443 accept`. I tested with a new connection from `camara` to `temperaturas`, over IPv4, and it gets through. Everything in the plant still works.
> 3. Rules 6 and 7 add up to 283 packets. They’re used, so they’re fine as they are.
> 4. I put `iifname "despacho" ip saddr != 10.83.20.0/24 drop` first. From `despacho`, nobody can pass themselves off as another machine any more.
> 5. Before changing anything, I saved what was there with `nft -s list ruleset > antes.nft`. If something fails tomorrow, I run `nft -f antes.nft` and it’s back as it was.

Submit:

- a verdict on each point: what the evidence supports and what it doesn’t;
- what will happen tomorrow, when the plant starts working, and which rule decides each thing that fails;
- the changes you’d make, **in order**, with the test you’d run after each one, from where, and what you expect to see;
- what would make you throw your explanation away, and what you can’t know from what is here.

Only then run these two and compare. Make your changes in a copy of `hielo/propuesta.nft`, one at a time:

```sh
python3 revisar.py probar hielo
python3 revisar.py probar hielo hielo/propuesta.nft
```

**To pick up later:** save your verdict before opening the solution.

> **Source:** §§5.2.2 and 5.5 of [SP 800-41 Rev. 1](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-41r1.pdf), by NIST, public domain. The form of the rules, from [nft(8)](https://manpages.debian.org/trixie/nftables/nft.8.en.html). The rejection of sources, from §3 of [RFC 2827](https://www.rfc-editor.org/rfc/rfc2827.html). The lab’s commands, from [ip-netns(8)](https://manpages.debian.org/trixie/iproute2/ip-netns.8.en.html) and [veth(4)](https://man7.org/linux/man-pages/man4/veth.4.html). The RFC and the manuals are only linked. The cases, the tables, the rules and the program are our own.
