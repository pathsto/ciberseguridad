---
original: f5fd67538455
---
# From the root to the name, and from the copy to the change

**Help allowed: documentation** in parts 1 to 4: the texts of this class, the linked sources and the manual pages (`man dig`). It’s for looking up how something is written, not for getting the prediction done for you. In part 5, **no help**. Everything is free and needs no account.

It’s 175 minutes in five parts. You can stop at the end of any of them and continue another day with what you saved under “To pick up later”. In two sessions, the best place to stop is after part 2; in three, after part 3 as well.

**Before checking,** write what you expect to see. **Afterwards,** compare and explain the difference. Close each part with something your evidence demonstrates and something it doesn’t.

**What you need.** Paper, Python 3.9 or later and the lab folder. If you don’t have the path, run `git clone https://github.com/pathsto/ciberseguridad.git`. Then, from where you cloned it:

```sh
cd ciberseguridad/tramos/redes/labs/11-dns
python3 nombres.py
```

The last command shows the ones you’re going to use. `nombres.py` reads zones written in files and applies the rules from the class to them. **It asks your computer’s DNS nothing**, and its clock is simulated: the times are the ones each file says. Next to each result write “calculated by a program”, not “observed”. Don’t look these names up in your real DNS either: `.test` is reserved for testing, and you should expect to be told they don’t exist.

The program’s commands and messages are in Spanish. These are the ones you’ll need:

| In the program | Meaning |
| --- | --- |
| `preguntar`, `pregunta` | ask one server; a query in a script |
| `resolver` | do the whole walk |
| `reloj` | run a script with its clock |
| `raíz`, `servidor`, `zona` | root, server, zone |
| `cambia`, `borra` | changes, deletes a record |
| `calla`, `contesta` | a server goes silent, answers again |
| `no lo sé, preguntale a` | “I don’t know, ask”: a referral |
| `rechaza` | refuses the query |
| `no contesta` | doesn’t answer |
| `está en la caché` | it’s in the cache |
| `lo guarda`, `le quedan`, `hasta las` | stores it for, has left, until |
| `el resolver no consiguió una respuesta` | the resolver couldn’t get an answer |
| `quien pregunta justo antes de las … guarda … hasta las …` | whoever asks just before … stores … until … |
| `ese servidor se apaga a las …` | that server is switched off at … |
| `el trabajo empieza a las …` | work starts at … |
| `la dirección nueva todavía no atiende` | the new address isn’t serving yet |
| `el plan termina sin pasar a la dirección nueva` | the plan ends without moving to the new address |
| `al final el TTL tiene que volver a …` | at the end the TTL has to go back to … |
| `El plan cierra`, `El plan está vacío` | the plan works, the plan is empty |
| `bien`, `revisala`, `revisalo`, `sin contestar` | right, check it again, not answered |

**Choose a route** for part 4 and write it down. The other parts are the same for both:

- **With a virtual machine:** your own, with Linux and `sudo`. You start real servers, isolated, and query them with `dig`.
- **Without a virtual machine:** you read the same zone files and do the experiment in the program.

**If something fails, don’t go on to the next step.** Write down the command and the message.

- If `python3` isn’t found, install Python from your system’s packages or from python.org.
- If `nombres.py` names a line in a file, that line is written wrong. Correct it or copy the original again.
- If a file isn’t found, check with `pwd` that you’re in the lab folder.
- If `laboratorio.sh` stops while setting up, it deletes what it had done and ends. Read the message and, if you can’t solve it, continue by the route without a virtual machine.

## 1. The walk in the source (20 min)

1. In [Computer Networks: A Systems Approach](https://book.systemsapproach.org/applications/infrastructure.html), §9.3.1, read the part “Name Resolution”. Answer in your own words:
   - Which two records does the root return when it can’t answer?
   - How is the first server’s address known, if no name can be resolved yet?
   - Who does the walk in practice, the computer or the local server? Which two advantages does the book give?
2. In that example, the client is looking for `penguins.cs.princeton.edu`. Count how many servers it queries until it has the address and what it gets from each. Don’t try it against those servers: the text is enough.
3. Further up, in “Name Servers”, the book says that when the TTL expires, the server has to remove the record from its cache. Compare that with “What the TTL doesn’t guarantee”, in reading 2. Which case does the reading add?

If the book’s page doesn’t open, do points 1 and 2 with the table in reading 1 and note that you couldn’t compare them with the source.

**To pick up later:** save the answers and the list of servers.

## 2. Follow a delegation and break it (35 min)

Open `redes/bicis.txt`. It has the root’s address and three servers. Under each server are its zone, the SOA’s two numbers and its records.

1. **By hand**, fill in what each server answers if you ask **only it**, without it looking anything up for you. Use: an address, “ask…”, NXDOMAIN, NODATA or “refuses”.

   | Question | `ns-raiz` | `ns-test` | `ns-bicis` |
   | --- | --- | --- | --- |
   | `turnos.bicis.test` `A` | … | … | … |
   | `turnos.bicis.test` `AAAA` | … | … | … |
   | `fichas.bicis.test` `A` | … | … | … |
   | `otro.test` `A` | … | … | … |

2. Compare, one at a time:

   ```sh
   python3 nombres.py preguntar redes/bicis.txt ns-test turnos.bicis.test A
   ```

   In which column did you expect NXDOMAIN and there was a referral?
3. Predict the whole walk for the four questions: which servers are queried and how it ends. Check it with `python3 nombres.py resolver redes/bicis.txt turnos.bicis.test A`, and the same with the others.
4. **Three faults.** `redes/falla-a.txt`, `falla-b.txt` and `falla-c.txt` are the same network with one line wrong or missing. In all three, the bookings page doesn’t open. Read each file, without comparing it with the original yet, and write what someone asking for `turnos.bicis.test` `A` receives, on which server the fault is and which line it is. Then check with `resolver`.
5. Repair each one in a copy, for example `cp redes/falla-a.txt redes/mi-a.txt`, and resolve again. Fault A has at least **two** different repairs: find them and say what the server’s name has to satisfy in the second.
6. Which of the three can be told apart by looking only at what the resolver answers? For the ones that can’t, which server would you ask directly?

**To pick up later:** save the table, the walks and the four repairs.

## 3. Until what time (40 min)

`redes/bicis-dia.txt` is a script: queries from two resolvers, `oficina` (office) and `casa` (home), and changes in `ns-bicis`. Each resolver has its own cache, which starts empty. `calla` means that server stops answering, and `contesta`, that it answers again.

1. **Without running it**, make a table with one row per query: time, resolver, what it answers, whether it comes from the cache and until what time it’s valid. Keep two separate lists, one per resolver, with what it has stored and when it expires. The TTLs and the SOA are in `redes/bicis.txt`. The first two rows are done for you:

   | Time | Resolver | Answers | From the cache? | Valid until |
   | --- | --- | --- | --- | --- |
   | 10:00:00 | office | `203.0.113.20` | no | 10:05:00 |
   | 10:02:00 | office | `203.0.113.20` | yes | 10:05:00 |

2. Compare:

   ```sh
   python3 nombres.py reloj redes/bicis.txt redes/bicis-dia.txt
   ```

   If a row doesn’t match, look for where the difference started: it may be an earlier row.
3. With your table, explain each pair in one sentence:
   - 10:02:00 and 10:02:30: the same name, two addresses.
   - 10:04:30 and 10:04:40: the same name, one doesn’t exist and the other does.
   - 10:09:00 and 10:09:10: the server is silent for both, and for one of them it works.
4. At 10:09:30 a type that `turnos` doesn’t have is requested. Why doesn’t NODATA come out?
5. **A new round.** `bash preparar.sh` builds a random network and script in `trabajo/`. Read `trabajo/red.txt` and `trabajo/guion.txt`, and fill in `trabajo/respuestas.txt` by hand with what the resolver answers in the eight marked queries. Write down how many you expect to get right and run `bash check.sh`. It will also say that the plan from part 5 is missing: for now that’s expected. If you don’t have Bash, use `python3 nombres.py preparar` and `python3 nombres.py comprobar`.

The program doesn’t remember failures, and a real resolver remembers them for between one second and five minutes. In this script that changes no answer. Why?

**To pick up later:** save your corrected table and the round. For another round, rename `trabajo`.

## 4. The same servers, up close (45 min)

### With a virtual machine

**This lab hasn’t been run yet.** The script and the commands were written from the documentation. There’s no reference output: what counts is what you see on your machine. Read `laboratorio.sh` before giving it `sudo`. Everything stays in one network namespace, `rd11`, with no cable to the outside: three BIND servers with the zones in `zonas/` and, in front of the last one, `dnsmasq`, which stores copies. **`dnsmasq` doesn’t follow the delegation:** it asks `203.0.113.53` directly. You do the walk.

The `dnsmasq` changelog says that it doesn’t store answers from a server that doesn’t offer to look things up for others. That’s why the `bicis.test` server offers it to `dnsmasq` and to no one else. To you, it answers only for its own zone. When it finishes, `armar` checks that all four answer and that `dnsmasq` stores copies, and tells you what it found.

1. On Debian, the packages are `bind9`, `bind9-dnsutils` and `dnsmasq-base`. Installing them needs internet once, and `bind9` also starts a server on the machine, outside the lab. It isn’t needed: stop it with `sudo systemctl disable --now named`. Save `ip -br addr > antes.txt`.
2. `sudo bash laboratorio.sh armar` sets it up. With `+norecurse` you ask a server not to look things up for you:

   ```sh
   sudo ip netns exec rd11 dig +norecurse @192.0.2.53 turnos.bicis.test A
   ```

   Repeat with `198.51.100.53` and `203.0.113.53`. In each output, find `status` and the `ANSWER`, `AUTHORITY` and `ADDITIONAL` sections. Where is the referral and where is the glue record? Compare with your table from part 2 and add `fichas.bicis.test` `A` and `turnos.bicis.test` `AAAA` on the third.
3. **The copy.** Ask `dnsmasq`, write down the time and the TTL, and repeat thirty seconds later:

   ```sh
   sudo ip netns exec rd11 dig +noall +answer @10.11.0.53 turnos.bicis.test A
   ```

   The TTL has to go down. If it’s 300 both times, or if `armar` warned that copies aren’t being stored (`no está guardando copias`), don’t go on with points 4 and 5 here: they won’t give what the class predicts. Write down the output and do them by the route without a virtual machine.
4. **The change.** Predict until what time you’ll see the old address. Run `sudo bash laboratorio.sh cambiar 203.0.113.80` and ask `203.0.113.53` and `10.11.0.53`. Ask again after the time you calculated.
5. **The silence.** While the copy is still valid, run `sudo bash laboratorio.sh callar`. Predict what happens with `turnos.bicis.test` and with `nuevo.bicis.test`, both through `10.11.0.53`. Do you get a SERVFAIL or nothing? `dnsmasq` forwards and doesn’t walk: it may not match the program. Write down what you saw. Then, `sudo bash laboratorio.sh contestar`.
6. `sudo bash laboratorio.sh borrar` deletes it. Save `ip -br addr > despues.txt` and compare with `diff antes.txt despues.txt`. What do you expect?

### Without a virtual machine

1. Read the three files in `zonas/`. They’re written in the format BIND uses: `IN` is the Internet class and `;` starts a comment. In each one, mark the SOA, the NS records that delegate and the glue records. Which two records are repeated in `test.zone` and `bicis.zone`? Why are they needed on both sides?
2. Compare the files with `redes/bicis.txt`. Where does the number used to store a “no” come from?
3. Write a script of your own, `redes/mi-dia.txt`, in the format of the one in part 3 and with a single resolver. It has to show, in order: a copy used with 270 seconds to go, a change that isn’t visible yet, the first query that sees the new address and, with the server silent, one query that works and one that doesn’t. **Predict** each result and run `reloj`.
4. Change a single time in the script so that the query that worked with the server silent stops working. Say beforehand which one and why.
5. Write three things that a real query could show and this program can’t.
6. Read points 2 to 5 of “With a virtual machine”, without running them, and note which command corresponds to each line of your script.

**To pick up later:** save each prediction with its result, and whether it was observed or calculated.

## 5. The move that went wrong (35 min)

**No help.** Fictional case, with an account made up for this class.

Last month the co-op moved `turnos.bicis.test` from `203.0.113.20` to `203.0.113.80`. The record had TTL 21600, six hours. The SOA, the same numbers as in `redes/bicis.txt`. Whoever did it left this note:

> 1. At 13:30 I changed the address and, in the same save, lowered the TTL to 120. That way, by 13:32 everyone was on the new server.
> 2. At 13:35 I tried from the office and it gave the new address. The change had reached everyone.
> 3. At 15:00 I switched off the old server. Until 19:00 members kept calling because they couldn’t book. It’s DNS propagation: it takes as long as it takes and nothing can be done.
> 4. At 18:10:30 a member tried `ayuda.bicis.test`, which didn’t exist yet. I created it at 18:11:00. At 18:12:00 it still told her it didn’t exist, so the record was wrong: I deleted it and made it again right away, identical. At 18:13:00 it worked for her.

Hand in:

- an assessment of each point: what the evidence supports and what it doesn’t;
- until what time there may have been calls like those in point 3, with the calculation;
- what those members’ resolver was answering: SERVFAIL, NXDOMAIN or an address?;
- what you can’t know from this note.

**Now do it right,** with other numbers. Suppose the move is tomorrow. The record has TTL 14400 and points to `203.0.113.20`. Work starts at 09:00:00. The new server, `203.0.113.80`, only starts serving at 17:00:00. The old one is switched off at 18:00:00, and that can’t be moved. At the end, the TTL has to be back at 14400. Write the plan in `trabajo/plan.txt`, one line per change, in this form:

```text
12:34:56 cambia ns-bicis turnos.bicis.test TTL A ADDRESS
```

Alongside, on paper, note for each change the time when the last copy of what was there before expires. There are many plans that work. If `trabajo/` isn’t there, run `bash preparar.sh` first.

Only then run `bash check.sh`. If it says `revisalo` (check it again), read which copy survives and redo that calculation before changing the time. The plan working out doesn’t say your assessment is right.

**To pick up later:** save your assessment and your plan before opening the solution.

> **Source:** the questions in part 1, about §9.3.1 of [Computer Networks: A Systems Approach](https://book.systemsapproach.org/applications/infrastructure.html), by Larry Peterson and Bruce Davie. The lab commands, from [dig(1)](https://manpages.debian.org/trixie/bind9-dnsutils/dig.1.en.html), [dnsmasq(8)](https://manpages.debian.org/trixie/dnsmasq-base/dnsmasq.8.en.html), [ip-netns(8)](https://manpages.debian.org/trixie/iproute2/ip-netns.8.en.html) and the [BIND manual](https://bind9.readthedocs.io/en/stable/chapter3.html). Whom recursion is offered to, from `allow-recursion` in the [BIND reference](https://bind9.readthedocs.io/en/stable/reference.html). Which answers `dnsmasq` says it doesn’t store, from version 2.61 in its [changelog](https://sources.debian.org/src/dnsmasq/2.91-1%2Bdeb13u2/CHANGELOG/). All of that is only linked. The cases, the zones and the program are our own.
