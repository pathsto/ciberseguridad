---
original: d87fb4b6fbcc
---
# Predict the way there and the way back

**Help allowed: documentation** in parts 1 to 4: the class texts, the manual pages (`man ip-route`, `man tcpdump`) and the source in part 1. It’s for looking up how something is written, not for being given the prediction ready-made. In part 5, **no help**. Everything is free and needs no account.

It’s 175 minutes in five parts. You can stop after any of them and go on another day with what you saved under “To pick up later.”

**Before checking**, write down what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence proves and something it doesn’t.

**What you need.** Paper, Python 3.9 or later and the lab folder. If you don’t have the repository, run `git clone https://github.com/pathsto/ciberseguridad.git`. Then, from where you cloned it:

```sh
cd ciberseguridad/tramos/redes/labs/04-tabla-de-rutas
python3 rutas.py
```

The last command shows the four you’re going to use. `rutas.py` reads tables written in files and applies the rule to them. It doesn’t open connections or look at your computer’s network. Its output is in Spanish: `la incluye` is “covers it,” `usa` is “uses,” `conectada` is “connected,” `IDA` is “way there,” `VUELTA` is “way back,” `LLEGA` is “arrives,” `NO LLEGA` is “doesn’t arrive,” `ninguna fila incluye a` is “no row covers,” `no está en una red conectada a` is “isn’t in a network connected to” and `el pedido no llegó, así que … no contesta` is “the request didn’t arrive, so … doesn’t reply.”

**Choose an option** for part 4 and write it down. The other parts are the same for both:

- **With a virtual machine:** your own, with Linux, `sudo`, `iproute2`, `ping` and `tcpdump`. You set up the real network, with network namespaces.
- **Without a virtual machine:** the same network in a file, traced with `rutas.py`. Next to each result write “calculated by a program,” not “observed.”

**If something fails, don’t go on to the next step.** Write down the command and the message.

- If `python3` isn’t found, install Python from your system’s packages or from python.org.
- If `rutas.py` names a line of the file, that line is written wrong. Correct it or copy the original again. `has host bits set` means that the address isn’t the first one in its network: it’s `10.0.0.0/30`, not `10.0.0.1/30`.
- If `laboratorio.sh` stops, it deletes what it had set up and ends. Run `sudo bash laboratorio.sh borrar`, read the message and, if you can’t solve it, go on with the option without a virtual machine.
- If you set up the network again, stop the capture and start it over: the old one stayed in the namespace that was deleted and won’t show anything.

## 1. The rule in the source (20 min)

1. In [Computer Networks: A Systems Approach](https://book.systemsapproach.org/internetworking/basic-ip.html), find the end of §3.3.5, “IP Forwarding Revisited.” Write down the rule in your own words and which row each of the two destinations in the book’s example uses.
2. Further up, in the same §3.3.5, below table 12, the book describes forwarding with a loop: it goes through the rows and delivers the packet when one matches. Write down which row that loop would use for `171.69.10.5` if the table had the 16-bit row first and then the 24-bit one. Does it match the rule at the end? What would you change in the loop? If the book’s page doesn’t open, do step 3 with reading 1 and write down that steps 1 and 2 were left unchecked.
3. Open `rutas.py` and find the function `elegir`. Which part marks and which part chooses? What does it return if it marked none?

**To pick up later:** save the rule in your own words and the corrected loop.

## 2. Choosing the row (35 min)

This is the table of the router `central`. It’s also in `redes/central.txt`.

| Destination | Next hop |
| --- | --- |
| `172.16.0.0/24` | connected |
| `10.20.0.0/30` | connected |
| `10.20.0.4/30` | connected |
| `0.0.0.0/0` | `172.16.0.254` |
| `172.16.0.0/16` | `10.20.0.2` |
| `172.16.40.0/22` | `10.20.0.6` |
| `172.16.42.0/24` | `10.20.0.2` |
| `172.16.42.64/26` | `172.16.0.9` |

A `/22` leaves the last 2 bits of the third number free: it brings together four consecutive values, here 40 to 43. A `/26` splits the last number into four blocks of 64. A `/30` has four addresses.

1. **By hand**, make a table with four columns: destination, rows that cover it, row used and next hop. Complete it for these eight: `172.16.0.77`, `172.16.41.5`, `172.16.42.10`, `172.16.42.100`, `172.16.42.130`, `172.16.44.1`, `172.17.0.1` and `10.20.0.6`.
2. Compare, one at a time:

   ```sh
   python3 rutas.py elegir redes/central.txt central 172.16.0.77
   ```

   If it doesn’t match, find at which step the difference was: marking or choosing.
3. Without running anything, answer what changes for the eight destinations if the `172.16.42.0/24` row is deleted, and what changes if the default route is deleted. Check it with a copy of the file, for example `redes/central-copia.txt`.
4. **A new round.** `bash preparar.sh` sets up a random table and six destinations in `trabajo/`. Read `trabajo/ronda.txt` and fill in `trabajo/respuestas.txt` by hand, with the full prefix of the row, such as `172.16.0.0/16`, or the word `ninguna` (none). The rows of the connected networks aren’t written: they come from each `interfaz` line. Write down how many you expect to get right and run `bash check.sh`. If you don’t have Bash, use `python3 rutas.py preparar` and `python3 rutas.py comprobar`.

**To pick up later:** save the two tables and your round, with the answers you corrected. For another round, rename `trabajo`.

## 3. Three identical silences (35 min)

The print shop has four machines in a row: till (`caja`), `r1`, `r2` and plotter. In the three variants below the same thing happens: the `ping` from the till to the plotter gets no reply. Assume that no error notice reaches the till.

The interfaces are always these: till `192.168.10.20/24`; `r1` `192.168.10.1/24` and `10.0.0.1/30`; `r2` `10.0.0.2/30` and `192.168.20.1/24`; plotter `192.168.20.30/24`. Both routers forward. These are the rows that are **not** for connected networks:

| Machine | Variant A | Variant B | Variant C |
| --- | --- | --- | --- |
| till | `/0` via `192.168.10.1` | `/0` via `192.168.10.1` | `/0` via `192.168.10.1` |
| r1 | `192.168.20.0/24` via `10.0.0.2` | none | `192.168.20.0/24` via `10.0.0.2` |
| r2 | none | `192.168.10.0/24` via `10.0.0.1` | `192.168.10.0/24` via `10.0.0.1` |
| plotter | `/0` via `192.168.20.1` | `/0` via `192.168.20.1` | `/0` via `192.168.20.254` |

`/0` is the default route, `0.0.0.0/0`. No machine has the address `192.168.20.254`.

1. For each variant, write the way there and the way back machine by machine: which destination it looks up, which row it uses and who it hands the packet to. Mark where it breaks.
2. For each variant, predict what a capture at the plotter’s interface would show: does the request come in?, does the reply try to go out?
3. Check the traces:

   ```sh
   python3 rutas.py recorrer redes/imprenta-a.txt caja plotter
   ```

   and the same with `imprenta-b.txt` and `imprenta-c.txt`. If the way there doesn’t arrive, the program doesn’t trace the way back: there is no reply to send. To check your prediction for that way back, trace from the other end, from `plotter` to `caja`, and look only at the `IDA`.
4. Write the smallest repair for each one: on which machine, which row and why. Make it in a copy of the file and trace it again. A new line is written like the ones already there: `ruta 192.168.10.0/24 via 10.0.0.1`.
5. If all you know is that the request comes in at the plotter, which variants are still possible? What else do you have to look at in that capture to tell them apart?

**To pick up later:** save the six traces and the three repairs.

## 4. A reply that doesn’t come back (45 min)

The network is smaller: `caja`, the till (`192.168.10.20`), a single router `r1` (`192.168.10.1` and `192.168.20.1`) and `plotter` (`192.168.20.30`). Something is missing.

### With a virtual machine

**This lab has not been run yet.** The script and the commands were written from the documentation. There is no reference output: what you see on your machine is what counts. Read `laboratorio.sh` before giving it `sudo`. Each machine is a network namespace, and each cable, a pair of virtual interfaces (`veth`). Everything stays inside `rd4-caja`, `rd4-r1` and `rd4-plotter`.

1. On the machine, outside the lab, save `ip route > antes.txt` and `ip -br link >> antes.txt`.
2. Set up the network and look at it: `sudo bash laboratorio.sh armar` and `sudo bash laboratorio.sh ver`. Write out the three tables. **Predict** the way there and the way back, and what will be seen on the plotter.
3. Open another terminal and leave the capture running:

   ```sh
   sudo ip netns exec rd4-plotter tcpdump -n -i eth0 icmp
   ```

   In the first one, to the router first and then to the plotter:

   ```sh
   sudo ip netns exec rd4-caja ping -c 3 -W 1 192.168.10.1
   sudo ip netns exec rd4-caja ping -c 3 -W 1 192.168.20.30
   ```

   Compare. Which trip fails? Which line of the capture shows it?
4. Add the missing row and repeat the `ping`, with the capture still running. Before that, write down the command and which machine it goes on. It has this form: `sudo ip -n <namespace> route add default via <router>`.
5. **Now break the way there.** Run `sudo ip -n rd4-caja route del default`. Predict what the till sees and what the capture sees, and run the `ping`. Is it the same symptom as in step 3? Put the row back.
6. **And now forwarding.** Run `sudo ip netns exec rd4-r1 sysctl -w net.ipv4.ip_forward=0`. Predict the `ping` from the till to `192.168.10.1` and to `192.168.20.30`. Check both and set it back to 1.
7. **The longest prefix, asked of the kernel.** Add a row towards a router that doesn’t exist: `sudo ip -n rd4-caja route add 192.168.20.128/25 via 192.168.10.2`. Predict the row for `192.168.20.30` and for `192.168.20.200`, and check it with `sudo ip -n rd4-caja route get` and each address.
8. Stop the capture with Ctrl+C and run `sudo bash laboratorio.sh borrar`. Save `ip route` and `ip -br link` again in `despues.txt` and compare with `diff antes.txt despues.txt`. What do you expect?

### Without a virtual machine

1. Copy the network: `cp redes/taller.txt redes/taller-copia.txt`. Read it and write out the three tables, with the rows of the connected networks. **Predict** the way there and the way back.
2. Run `python3 rutas.py recorrer redes/taller-copia.txt caja plotter` and compare. Which trip fails?
3. In the copy, add the missing row, on the machine it belongs to, and repeat.
4. **Now break the way there.** Delete the till’s route, predict and trace. On a real computer, would the till wait in silence or get an error at once? Look it up in reading 1. Put the row back.
5. **And now forwarding.** Change the word `router` to `equipo` in front of `r1`: that way the program treats it as a machine that doesn’t forward. Predict the trace to the plotter and to `r1` (`recorrer redes/taller-copia.txt caja r1`). Put the word back.
6. **The longest prefix.** Add `ruta 192.168.20.128/25 via 192.168.10.2` to the till. Predict the row for `192.168.20.30` and for `192.168.20.200`, and check it with `elegir`.
7. Write down three things a real capture could show and this program can’t.
8. Read steps 4 to 7 of “With a virtual machine,” without running them, and write down which Linux command matches each change you made in the copy.

**To pick up later:** save each prediction with its result, and whether it was observed or calculated.

## 5. The plant nursery’s report (40 min)

**No help** and without running `rutas.py` until the end. Fictional case.

A plant nursery has two shops. In the first, `172.20.1.0/24`, is the counter computer, `172.20.1.15`. In the second, `172.20.2.0/24`, are the irrigation controller, `172.20.2.40`, and a camera, `172.20.2.200`. A month ago the link between the shops was changed: now `r1` and `r2` join them. The two old routers were removed. These are the complete tables, before anyone touched them:

| Machine | Destination | Next hop |
| --- | --- | --- |
| counter | `172.20.1.0/24` | connected |
| counter | `0.0.0.0/0` | `172.20.1.1` (r1) |
| r1 | `172.20.1.0/24` | connected |
| r1 | `10.30.0.0/30` | connected |
| r1 | `172.20.2.0/24` | `10.30.0.2` (r2) |
| r1 | `172.20.2.128/25` | `172.20.1.9` |
| r2 | `10.30.0.0/30` | connected |
| r2 | `172.20.2.0/24` | connected |
| r2 | `0.0.0.0/0` | `10.30.0.1` (r1) |
| irrigation | `172.20.2.0/24` | connected |
| irrigation | `0.0.0.0/0` | `172.20.2.1` (r2) |
| camera | `172.20.2.0/24` | connected |
| camera | `0.0.0.0/0` | `172.20.2.9` |

Both routers forward. From the counter, the `ping` to the irrigation controller gets a reply and the `ping` to the camera doesn’t. Whoever looked into it wrote this report:

> 1. The irrigation controller replies, so `r1`, `r2` and the link work.
> 2. The irrigation controller and the camera are in the same network, `172.20.2.0/24`. If one replies, the path works for both.
> 3. So the camera is off. Someone has to go and turn it on.
> 4. Just in case, I added the row `172.20.2.0/24` via `172.20.1.1` on the counter computer. It still doesn’t work: that confirms the above.

Hand in:

- a verdict on each point: what the evidence supports and what it doesn’t;
- the way there and the way back between the counter and the camera, machine by machine;
- the changes, in order, to make it work, with the observation you would make **after each one** and what you expect to see at the counter and at the camera’s interface;
- what would make you throw your explanation away;
- what you can’t know from these tables.

Only then compare with `python3 rutas.py recorrer redes/vivero.txt mostrador camara` (`mostrador` is the counter and `camara`, the camera). Make your changes in a copy, one at a time, and trace again after each one. If it still doesn’t arrive after a change, look at which trip breaks now before undoing it. If you change two things together and it works, you don’t know which one was needed.

**To pick up later:** save your verdict before opening the solution.

> **Source:** the rule and the loop in part 1, from [Computer Networks: A Systems Approach](https://book.systemsapproach.org/internetworking/basic-ip.html), by Larry Peterson and Bruce Davie. The lab commands, from [ip-netns(8)](https://manpages.debian.org/trixie/iproute2/ip-netns.8.en.html), [veth(4)](https://man7.org/linux/man-pages/man4/veth.4.html), [ip-route(8)](https://man7.org/linux/man-pages/man8/ip-route.8.html) and the [Linux kernel documentation](https://docs.kernel.org/networking/ip-sysctl.html). All of that is only linked. The cases, the tables and the program are our own.
