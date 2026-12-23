---
original: cf866f7d9b90
---
# Who’s on my network?

**Help allowed: documentation** in parts 1 to 4: the class texts, the book chapter and the `ipaddress` guide. It’s for looking up how something is written, not for getting the result. In part 5, **no help**. Everything is free and needs no account.

It’s 180 minutes in five parts: you can stop at the end of any of them and go on another day with what you kept in “To pick up later”.

The calculations are done **by hand**, on paper. Python comes in afterwards, to compare. **Before checking**, write down what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence proves and something it doesn’t.

None of this touches a network: no program opens a connection or changes your machine’s configuration. All the cases are fictional.

**What you need.** Python 3 (`python3 --version`; on Windows it may be `py --version`) and a copy of this path, with `git clone https://github.com/pathsto/ciberseguridad`. You can do it on your computer or on the virtual machine from the Architecture stage.

The lab keeps its Spanish names and messages: `escuela` (school), `aulas` (classrooms), `oficina` (office), `visitas` (guests), `cooperativa` (cooperative), `planta` (plant), `camaras` (cameras), `bien` (fine), `MAL` (wrong). Its README is also in English and explains each message.

**If something fails:**

- If you don’t have Python or can’t install it, do the same calculations and check them another way. In part 2, write in binary the number where the cut falls. In parts 3 and 4, make a table with the first and last address of each network and go through the four conditions. Write “calculated”, not “run”.
- If `reparto.py` says it couldn’t read something, that isn’t a mistake in your plan: check the file name and that each line has a name, a space and a network with its prefix.
- If your calculation and the program don’t match, don’t change your calculation to make it fit: first find the step where they part ways.

## 1. By hand and in binary (30 min)

1. Convert to binary, with eight places: 192, 40, 96, 130 and 7. Convert each one back to decimal to check it.
2. Convert to decimal: `10101000`, `00010000` and `11111100`.
3. For each address, write down the first and last address of its network:
   - `192.168.10.75/27`
   - `192.168.10.75/28`
   - `10.44.13.200/21`
4. In [Computer Networks: A Systems Approach, §3.3.5](https://book.systemsapproach.org/internetworking/basic-ip.html#subnetting-and-classless-addressing), read from “What subnetting means to a host” to Table 12, and the paragraph that starts with “CIDR requires a new type of notation”. If “class B” or “class C” comes up, read on: they’re fixed sizes from an earlier scheme and you don’t need them.
   - What two pieces of information does machine H1 have configured? Write them in slash notation.
   - The book does the calculation from H1 to H2. Do the one from H2 to H1 yourself, with the same mask.
   - The book says that all the machines on a network are configured with the same mask. Does any step of the calculation check that this is so?

   If the book page doesn’t open, go on to part 2, which uses only the readings, and note that item 4 was left undone.

**To pick up later:** keep the three networks and your answers about the book.

## 2. Six pairs, two questions each (45 min)

For each pair, answer separately: Does A see B on its network? Does B see A on its own? Write down each one’s network, from the first address to the last. Complete the whole table before using Python.

| Pair | A | B | Does A see B? | Does B see A? |
| --- | --- | --- | --- | --- |
| 1 | `192.168.33.70/26` | `192.168.33.120/26` | | |
| 2 | `192.168.33.130/25` | `192.168.33.120/25` | | |
| 3 | `10.7.12.40/22` | `10.7.15.200/22` | | |
| 4 | `172.20.5.10/16` | `172.20.200.10/24` | | |
| 5 | `192.168.33.10/27` | `192.168.33.20/28` | | |
| 6 | `10.7.1.5/24` | `10.7.1.9/28` | | |

1. Open Python with `python3` and type this function. `ip_interface` holds an address with its prefix: `.ip` is the address and `.network` is its network. The function’s name means “sees it on its network”; `propia` is the machine’s own address and `otra`, the other one’s.

   ```python
   from ipaddress import ip_interface

   def lo_ve_en_su_red(propia, otra):
       return ip_interface(otra).ip in ip_interface(propia).network

   ```

2. Why does the function use the prefix of `propia` and not that of `otra`? Answer before going on.
3. Try it with the case from reading 2: `lo_ve_en_su_red('192.168.10.20/24', '192.168.10.200/25')`. Then swap the two. If it doesn’t give `True` and `False`, check the function before using it.
4. Check the twelve cells. For each one that doesn’t match, look at `ip_interface('…').network` and find the step where you went wrong.
5. In the pairs that disagree, say who each machine delivers its packet to. What information would tell you which of the two has the wrong prefix?
6. In pair 6 the prefixes are different and both see each other. Find an address, with /24, that A sees on its network and B doesn’t. Check it.

**To pick up later:** keep the table with your predictions and what Python gave.

## 3. Three networks for the school (50 min)

The music school has the block `192.168.40.0/24` and needs three networks, joined by a router:

| Network | Machines, not counting the router |
| --- | --- |
| `aulas` | 90 |
| `oficina` | 40 |
| `visitas` | 20 |

1. **By hand:** decide each network’s prefix and where it starts. Write down the first address, the last one and how many can be assigned. Go through the four conditions from reading 3, one by one.
2. Prepare the lab:

   ```sh
   cd ciberseguridad/tramos/redes/labs/02-direcciones-y-prefijos
   bash preparar.sh
   ```

3. Write your plan in `trabajo/escuela.txt`, one line per network: the name, a space and the network with its prefix. Write down what you expect the program to answer and check it:

   ```sh
   python3 reparto.py casos/escuela.txt trabajo/escuela.txt
   ```

   The program doesn’t compare with a stored answer: it checks the conditions.
4. **Another plan.** Make a different one, also valid, in which `aulas` doesn’t take the same place. Save it in `trabajo/escuela-2.txt` and check it with the same command, changing the file name.
5. **Break it on purpose.** Copy your first plan to `trabajo/roto.txt` and make these three changes, one at a time, going back to the original in between:
   - make `oficina` start in a place where it can’t start;
   - put `visitas` inside `oficina`;
   - give `oficina` a prefix one bit longer.

   Before each test, write down which message or messages you expect. If one appears that you didn’t expect, or one you expected is missing, explain why.
6. Compare two options for `visitas`: /26 and /27. Which one is better if `visitas` may grow to 45 machines? And if a fourth network, for 20, may be needed? Choose one and write down what you lose with it.

**To pick up later:** keep the three files in `trabajo/` and your predictions.

## 4. A cooperative, a tight fit (25 min)

A cooperative that packs honey has the block `10.20.8.0/23` and three networks joined by a router: `planta`, 126 machines; `oficina`, 62; `camaras`, 30.

Make the plan by hand, write it in `trabajo/cooperativa.txt`, write down what you expect and check it:

```sh
python3 reparto.py casos/cooperativa.txt trabajo/cooperativa.txt
```

Then answer: the cooperative wants to add a fourth network, for 30 machines, without moving any of the other three. Does it fit in your plan? Show it with the addresses that are left free.

Finish with `bash check.sh`, which checks both files. It exits with 0 only if both meet the conditions.

**To pick up later:** keep the plan and the answer about the fourth network.

## 5. The club’s plan (30 min)

On paper, with no help and no Python. Fictional case.

A neighborhood club has the block `172.20.0.0/22`. This is the plan, which has been reviewed and is the one that counts:

| Network | Plan | Router |
| --- | --- | --- |
| Courts | `172.20.0.0/23` | `172.20.0.1` |
| Bar | `172.20.2.0/25` | `172.20.2.1` |
| Cameras | `172.20.2.128/26` | `172.20.2.129` |

This is what each machine has configured. `turnos` handles the bookings, `control` is the control desk, `molinete` is the turnstile, `caja` is the till and `heladera` is the fridge:

| Machine | Network it belongs to | Address | Default gateway |
| --- | --- | --- | --- |
| `turnos` | Courts | `172.20.1.250/23` | `172.20.0.1` |
| `control` | Courts | `172.20.0.30/23` | `172.20.0.1` |
| `molinete` | Courts | `172.20.0.12/24` | none |
| `caja` | Bar | `172.20.2.100/25` | `172.20.2.1` |
| `heladera` | Bar | `172.20.2.127/25` | `172.20.2.1` |
| `camara-1` | Cameras | `172.20.2.190/26` | `172.20.2.129` |
| `camara-2` | Cameras | `172.20.2.200/26` | `172.20.2.129` |

The manager says: “`control` talks to the turnstile just fine. `turnos` sends it a request and never gets the reply. I think the problem is `turnos`, which has an odd number: 1.250, when the other two start with 0. I’ll give it `172.20.0.250` and that’s that.” The turnstile’s log shows the requests from `turnos`, with its address.

1. Explain why `control` communicates with the turnstile and `turnos` doesn’t. Say in which direction it breaks.
2. Would the manager’s proposal make `turnos` and the turnstile communicate? Does it fix the cause? Find a valid Courts address that would still have the problem.
3. Check the seven machines against the plan. For each one that’s wrong, write the evidence and the smallest change that corrects it. Separate what the plan proves is wrong from what you’d have to ask about.
4. What would you look at after correcting, and on which machines, to be able to say that it’s right?

**To pick up later:** keep your verdict with the evidence for each machine.

---

When you finish, paste your tables, the plans, what the program answered and your verdict from part 5. Then you can open the reference solution.
