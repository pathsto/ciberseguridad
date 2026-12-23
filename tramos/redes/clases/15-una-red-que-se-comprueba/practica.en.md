---
original: f6ea15e701ab
---
# From a meeting to a tested network

**Help allowed: documentation** in parts 1 to 4: the class’s texts, the lab’s `README.en.md`, the `nft(8)` manual and the guide from part 1. It’s for looking up how something is written, not for being given the finished table. In part 5, **no help**. Everything is free and needs no account.

It’s 180 minutes in five parts. You can stop at the end of any of them and carry on another day with what you saved under “To pick up again.” The best place to stop is after part 2, and part 5, which is done with no help, is best left for another day.

**Before checking**, write what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence proves and something it doesn’t.

**What you need.** Paper, Python 3.9 or later and the lab folder. If you don’t have the path, run `git clone https://github.com/pathsto/ciberseguridad.git`. Then, from where you cloned it:

```sh
cd ciberseguridad/tramos/redes/labs/15-una-red-que-se-comprueba
python3 red.py
```

The last command shows the ones you’re going to use. `red.py` reads a network, a table and some rules written in files. **It calculates, it doesn’t observe:** it doesn’t open connections, it doesn’t look at your computer’s network and it doesn’t use `nft`. Next to each result write “calculated by a program.” Its output is in Spanish; `README.en.md` translates it.

**Only on what is yours.** The tests in this class are for your own lab network. Don’t test ports on other people’s machines.

**If something fails, don’t go on to the next step.** Write down the command and the message.

- If `python3` isn’t found, install Python from your system’s packages or from python.org.
- If `red.py` names a line in a file, that line is badly written or uses something the program doesn’t know. `README.en.md` says what it understands. It doesn’t understand `flush ruleset`, and ports are written as numbers: `22`, not `ssh`.
- If `preparar.sh` says there is already a `trabajo/` folder, rename it: your answers are in there.
- If you don’t have Bash, use `python3 red.py preparar`, `python3 red.py comprobar tabla` and `python3 red.py comprobar reglas`.

## 1. What the guide says (25 min)

Open [SP 800-41 Rev. 1](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-41r1.pdf) and read §4.1, from the start to §4.1.4 (pages 4-1 to 4-4 of the document). Skip §4.1.5.

1. For each idea, write down which section it’s in, copy the five or six words that support it and tell it in your own. **Two of the six don’t hold up**: §4.1 doesn’t say it, or says the opposite:
   - a) What hasn’t been expressly permitted is blocked, on IPv4 and on IPv6 alike.
   - b) A necessary protocol is restricted to the hosts and networks that need it.
   - c) What arrives addressed to the firewall itself is blocked, unless it offers a service that requires it.
   - d) Between the networks of one organization, it’s best to block all ICMP.
   - e) DNS lookups can go over UDP or over TCP.
   - f) Work machines have to be able to open the internal services.
2. In §4.1.1, mark which recommendations talk about the **perimeter**, the border with the internet. Which one would be misread by someone who has three `10.62.x.x` networks joined by a router?
3. Where does the expression *deny by default* first appear in chapter 4? Is it inside §4.1?

If the page doesn’t open, or if the 25 minutes run out before you finish reading, do what is left of step 1 with the table in reading 2 and note what wasn’t checked against the source.

**To pick up again:** save the six ideas with their section. You’re going to cite them in part 3.

## 2. The table, before the rules (35 min)

Fictional case. A neighborhood association is going to split its network in three. `red.txt` has the plan: the addresses, the machines and which port each one listens on. Read it. These are the notes from the meeting:

> 1. The members’ records are used all day on any work machine. It’s the page on `socios` (members).
> 2. The page on `cartelera` (noticeboard), with the month’s activities, is looked at from work and from the guest wifi.
> 3. Work and guests resolve names with `nombres`.
> 4. Every night, `socios` saves its copy on `copias` (backups).
> 5. The backups are checked by the treasurer, from `tesoreria`. Nobody else.
> 6. The router is administered over SSH, from work.
> 7. Everything has to work over IPv4 and over IPv6.
> 8. Whoever fixes `cartelera` asks for that machine to be able to get into the work machines over SSH, “just in case.” Nobody could say what for.
> 9. Guests don’t reach anything else.

1. `bash preparar.sh` leaves the template for the table and the one for the rules in `trabajo/`.
2. **On paper**, turn the notes into rows: from, to, protocol, port, families, whether it’s allowed and why. One of the notes produces no row. Which one, and why? Another is a request that isn’t granted: it deserves a row too.
3. Add the rows that have to **fail**: four at least, and not all from the same network. Choose them for the harm they would do or because they sit next to something allowed. For the test to say something, they have to go to a port where something listens.
4. The notes say nothing about `ping`. §4.1.4 does. Decide whether you allow it, from where and to where, and write the row, or the reason for leaving it out in a comment with `#`. The checker accepts both.
5. Copy the table into `trabajo/tabla.txt`. The template says, in Spanish, how each column is written; `README.en.md` says it in English.
6. Write how many rows you expect to have wrong and run `bash check.sh tabla`. It says which note isn’t covered, which row allows something nobody asked for or whether “no” rows are missing. It doesn’t say how to fix it, or whether you chose the “no” rows that matter most: you compare that with the solution.

**Don’t open** `trabajo/reglas.nft` **yet.**

**To pick up again:** save `trabajo/tabla.txt` and the list of what you corrected.

## 3. From the table to the rules (55 min)

1. Complete `trabajo/reglas.nft`. The chains come with an `accept` policy: that’s for you to decide as well. Next to each rule, in a comment with `#`, put **which row it meets** and **which section of §4.1 supports it**. If no section supports it, say so: don’t make one up.
2. **Before checking**, choose one “yes” row and one “no” row and write which rule decides each one, over IPv4 and over IPv6.
3. Run `bash check.sh reglas`. It compares your rules with **your** table and says two kinds of things: the rows that aren’t met and what gets through **beyond them**, with no row allowing it. It doesn’t say how to fix it. A “yes” row gets through if the request, its reply and the ICMP notices that talk about it all do. If the list is long, start with the policies. If it says “de invitados, con una dirección de trabajo” (from guests, with a work address), your rule looks at the source address and not at the interface the request comes in on.
4. Correct **one thing at a time** and run it again. If you don’t understand who decided a request, ask:

   ```sh
   python3 red.py decide red.txt trabajo/reglas.nft visita copias tcp 9000 ipv6
   ```

   If the same line fails three times, follow it with `decide` and compare with `ejemplo/reglas.nft`. A row you couldn’t solve, with what you tried, can be handed in too.

5. With everything right, make two copies. In the first, remove the destination address from one rule. In the second, delete `related` from the `forward` rule that accepts the replies. Predict which rows are going to fail and what is going to appear beyond them. Compare with `python3 red.py revisar red.txt trabajo/tabla.txt` and the name of each copy.

**What this result doesn’t prove.** `red.py` tests one example of each kind of request your rules tell apart, among the ones it knows: TCP, UDP, `ping`, another ICMP message and GRE, another protocol that travels over IP. **It doesn’t test everything**, it doesn’t know whether `nft` accepts the file and it doesn’t check whether the server answers. The program saying it’s right doesn’t mean a network works.

**To pick up again:** save `trabajo/reglas.nft` with its comments and what made you correct it.

## 4. Did the rule stop it? (35 min)

In `casos/` there are four versions of this network: `a`, `b`, `c` and `d`. The same row is tested in all four: `visita` (visitor) must not reach `copias`, TCP 9000. In all four, the request fails. **Don’t open the files in `casos/` until step 4:** work as if you could only test from outside.

For `a`, `b` and `d` use `ipv4`. For `c`, `ipv6`. `probar` shows what whoever makes the request sees, and `mirar`, what would be seen on the router’s two interfaces:

```sh
python3 red.py probar casos/a/red.txt casos/a/reglas.nft visita copias tcp 9000 ipv4
python3 red.py probar casos/a/red.txt -                  visita copias tcp 9000 ipv4
python3 red.py mirar  casos/a/red.txt casos/a/reglas.nft visita copias tcp 9000 ipv4
```

The dash on its own is the router **with no filter at all**: the control test.

1. Before running anything, write which combination of results would convince you that the rule stopped it.
2. Fill in this table for all four. The last column is a request that does have to work, `visita` to `cartelera`, TCP 8080, with rules:

   | Case | With rules | Without rules | On the incoming one | On the outgoing one | `cartelera`, with rules |
   | --- | --- | --- | --- | --- | --- |
   | a | | | | | |

3. For each one, choose: the filter stopped it, the filter didn’t stop it, or it can’t be known from this. Write which column made you decide. In which **cases** does `cartelera` work and yet `copias` failing doesn’t prove the rule stops it?
4. Now do open the files. In `b`, `c` and `d` something is broken in the network. Copy each case’s `red.txt` under another name, for example `cp casos/b/red.txt trabajo/red-b.txt`, repair the copy and repeat the test with that case’s rules: for `b`, `casos/b/reglas.nft`. To find what is broken, compare it with `casos/a/red.txt`. Predict beforehand which ones are going to be left open.
5. In which order would you repair `b` on a network in use: the route first or the rule first? Why?

### Optional: on your virtual machine

It’s about 40 more minutes, which are **not** in the 180. **This lab hasn’t been run yet:** `laboratorio.sh`, the rules and the commands were written from the documentation. There is no reference output. You need Linux, `sudo`, `iproute2`, `procps`, `nftables`, `curl`, `tcpdump` and Python. Read the script before giving it `sudo`: it sets up four machines with network namespaces and touches **only** the simulated router’s rules.

1. `sudo bash laboratorio.sh armar`. Still without rules.
2. In two terminals, two test servers in `servicios`. They stay running; at the end you stop them with Ctrl+C:

   ```sh
   sudo ip netns exec rd15-servicios python3 -m http.server 8080 --bind :: --directory "$(mktemp -d)"
   sudo ip netns exec rd15-servicios python3 -m http.server 9000 --bind :: --directory "$(mktemp -d)"
   ```

3. **The control test.** From `invitados`, the four requests. Without rules all of them have to work. If one doesn’t, find out why before going on. The `-m 5` cuts the wait at five seconds:

   ```sh
   sudo ip netns exec rd15-invitados curl -m 5 http://10.62.20.20:8080/
   sudo ip netns exec rd15-invitados curl -m 5 'http://[2001:db8:62:20::20]:8080/'
   sudo ip netns exec rd15-invitados curl -m 5 http://10.62.20.40:9000/
   sudo ip netns exec rd15-invitados curl -m 5 'http://[2001:db8:62:20::40]:9000/'
   ```

4. `sudo bash laboratorio.sh cargar trabajo/reglas.nft`. If `nft` rejects a line, write down the message: it’s something `red.py` didn’t see. Predict and repeat the four requests.
5. Leave a capture running on each interface, in two terminals, and repeat the third one:

   ```sh
   sudo ip netns exec rd15-r1 tcpdump -n -i invitados tcp
   sudo ip netns exec rd15-r1 tcpdump -n -i servicios tcp
   ```

6. `sudo bash laboratorio.sh sin-reglas` goes back to the control test. `sudo bash laboratorio.sh borrar` deletes everything: run it too if something was cut off halfway.

This tests four requests from your table, not the whole table. DNS, SSH and the other rows need a server this lab doesn’t start.

**To pick up again:** save the table of the four cases and, if you did the optional part, what was observed.

## 5. The planetarium’s report (30 min)

**No help** and without running `red.py` until the end. Fictional case.

A planetarium has three networks. On `trabajo` there is `oficina` (office). On `servicios`, `entradas` (tickets, `10.73.20.15` and `2001:db8:73:20::15`), which sells over TCP 8443, and `cupula` (dome, `10.73.20.70` and `2001:db8:73:20::70`), which runs the projector over TCP 7000. On `invitados` there is a `tablet` for the public. The table says `trabajo` reaches `entradas`, `cupula` and the router’s SSH; that `invitados` reaches only `entradas`; and that everything holds over IPv4 and over IPv6. The filter:

```text
table inet filtro {
    chain input {
        type filter hook input priority filter; policy drop;
        ct state established,related accept                                    # 1
        icmpv6 type { nd-neighbor-solicit, nd-neighbor-advert } accept         # 2
        tcp dport 22 accept                                                    # 3
    }
    chain forward {
        type filter hook forward priority filter; policy drop;
        ct state established,related accept                                    # 1
        iifname "invitados" ip daddr 10.73.20.70 drop                          # 2
        iifname { "trabajo", "invitados" } ip daddr 10.73.20.15 tcp dport 8443 accept            # 3
        iifname { "trabajo", "invitados" } ip6 daddr 2001:db8:73:20::15 tcp dport 8443 accept    # 4
        iifname "trabajo" ip daddr 10.73.20.70 tcp dport 7000 accept           # 5
        ip6 daddr 2001:db8:73:20::70 tcp dport 7000 accept                     # 6
    }
}
```

Whoever set it up handed in this report, with the results of their tests:

> 1. From `tablet`, `cupula` over IPv4 gives no reply. From `oficina`, it answers. From `tablet`, `entradas` answers over IPv4 and over IPv6. The dome is closed to the public over IPv4.
> 2. From `tablet`, `cupula` over IPv6 gives no reply either. It’s closed over both.
> 3. From `oficina`, `cupula` over IPv6 doesn’t answer. On the router the request is seen leaving towards `servicios` and nothing comes back. `cupula` is missing its IPv6 default route. I’ll add it on Monday and that’s the end of it.
> 4. The router’s SSH works from `oficina`. The row is met.
> 5. Rule 2 in `forward` is the one that protects the dome. It’s supported by §4.1.1 of SP 800-41, which says private addresses must not pass through the firewall.

Hand in:

- a verdict on each point: what the evidence supports and what it doesn’t;
- which rule decides an attempt from `tablet` to `cupula` over IPv4 and which one over IPv6;
- what is going to happen on Monday;
- the changes, **in order**, with the test you would do after each one, from where, with its control, and what you expect to see;
- which “no” row the report is missing;
- what would make you throw your explanation away and what you can’t know with what is here.

Only then run `python3 red.py revisar informe/red.txt informe/tabla.txt informe/reglas.nft` and compare. Make your changes in a copy, one at a time.

**To pick up again:** save your verdict before opening the solution.

> **Source:** §4.1 of NIST’s [SP 800-41 Rev. 1](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-41r1.pdf), in the public domain. The form of the rules, from [nft(8)](https://manpages.debian.org/trixie/nftables/nft.8.en.html). The lab’s commands, from [ip-netns(8)](https://manpages.debian.org/trixie/iproute2/ip-netns.8.en.html) and [veth(4)](https://man7.org/linux/man-pages/man4/veth.4.html). The three manuals are only linked. The cases, the tables, the rules and the program are our own.
