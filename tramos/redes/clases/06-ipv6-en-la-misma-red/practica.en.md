---
original: cbbfb79144c4
---
# Where it comes from and how far it reaches

**Help allowed: documentation** in parts 1 to 4: the class texts, the manual pages (`man ip-address`, `man ip-neighbour`, `man tcpdump`) and the sources in part 1. It’s for looking up how something is written, not for being given the prediction ready-made. In part 5, **no help**: only the table of lines in the lab’s `README.en.md`. Everything is free and needs no account.

It’s 170 minutes in five parts. You can stop after any of them and go on another day with what you saved under “To pick up later.”

**Before checking**, write down what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence proves and something it doesn’t.

**What you need.** Paper, Python 3.9 or later and the lab folder. If you don’t have the repository, run `git clone https://github.com/pathsto/ciberseguridad.git`. Then, from where you cloned it:

```sh
cd ciberseguridad/tramos/redes/labs/06-ipv6
python3 red6.py
```

The last command shows the ones you’re going to use. `red6.py` reads networks written in files and applies the class’s rules. **It calculates, it doesn’t observe:** it doesn’t open connections or look at your computer’s network.

Its commands and its output are in Spanish. This is what you’ll need:

| In Spanish | In English |
| --- | --- |
| `escribir`, `formar`, `direcciones` | write, build, addresses |
| `probar`, `pedir`, `preparar`, `comprobar` | test, request, prepare, check |
| `estable`, `temporal`, `--sin-ipv4` | stable (and opaque), temporary, without IPv4 |
| `forma fija` | fixed form |
| `la arma el equipo solo`, `puesta a mano` | the machine builds it by itself, set by hand |
| `prefijo que anuncia r1` | prefix advertised by `r1` |
| `parte final hecha con la MAC`, `estable y opaca`, `temporal` | final part made with the MAC, stable and opaque, temporary |
| `IDA`, `VUELTA`, `LLEGA`, `NO LLEGA` | way there, way back, arrives, doesn’t arrive |
| `lo entrega en el cable mostrador, sin router` | delivers it on the counter cable, with no router |
| `es para él`, `conectada` | it’s for this machine, connected |
| `no tiene ruta de IPv6 hacia` | has no IPv6 route to |
| `nadie en el cable mostrador tiene` | nobody on the counter cable has |
| `falta decir por qué interfaz` | you still have to say through which interface |
| `NOMBRE: … contesta`, `no contesta` | name: … answers, doesn’t answer |
| `PUERTO: … acepta`, `rechaza` | port: … accepts, rejects |
| `pero recepcion no se entera` | but `recepcion` doesn’t find out |
| `el pedido no llegó`, `ANDA`, `NO ANDA` | the request didn’t arrive, it works, it doesn’t work |

**Choose an option** for the first half of part 4 and write it down. The rest is the same for both:

- **With a virtual machine:** your own, with Linux, `sudo`, `iproute2`, `ping`, `tcpdump` and `radvd`. You set up the real network, with network namespaces.
- **Without a virtual machine:** the same network in a file. Next to each result write “calculated by a program,” not “observed.”

**If something fails, don’t go on to the next step.** Write down the command and the message.

- If `python3` isn’t found, install Python from your system’s packages or from python.org.
- If `red6.py` names a line of the file, that line is written wrong. Correct it or copy the original again.
- If `laboratorio.sh` fails, read the message. If it names `radvd.log`, open it **before** deleting. Then run `sudo bash laboratorio.sh borrar`, also if you stopped it with Ctrl+C. If you can’t solve it, go on with the option without a virtual machine.
- If you set up the network again, the capture you had stops. Start it over.

## 1. The steps in the source (20 min)

1. In [RFC 4862](https://www.rfc-editor.org/rfc/rfc4862.html), read §4, “Protocol Overview,” without §4.1. In your own words, make an ordered list of what a machine does from the moment the interface comes up until it has a global address.
2. Answer with the text in front of you:
   - What happens if the link-local address is a duplicate?
   - Does the machine have to wait for the router to build the link-local address? Look for the last paragraph.
   - Is the advertisement always enough for the machine to build a global address? What does it depend on?
3. In [RFC 8064](https://www.rfc-editor.org/rfc/rfc8064.html), read §3, which is two paragraphs. What does it recommend doing by default and what does it recommend not doing? The word is `SHOULD`: is that enough to claim what your computer does?

If a page doesn’t open, make the list with reading 3 and write down that it was left unchecked.

**To pick up later:** save the list and the answers.

## 2. Writing and reading (30 min)

1. **By hand**, bring these six to the fixed form. Next to each one, write down which step of the rule decided.
   - `2001:0DB8:0020:0000:0000:0000:0000:0030`
   - `2001:0db8:0000:0000:0A00:0000:0000:0010`
   - `2001:0db8:0010:0000:9b07:0000:0000:0000`
   - `2001:0db8:0000:0042:0420:0011:0abc:0001`
   - `2001:db8::a:0:0:b`
   - `fe80:0:0:0:0:0:0:1`
2. Check them one at a time:

   ```sh
   python3 red6.py escribir 2001:0DB8:0020:0000:0000:0000:0000:0030
   ```

3. **By hand**, build the link-local address of a machine with the MAC `00:00:5e:00:53:30`, with the first way in reading 3. Check it with `python3 red6.py formar fe80::/64 mac 00:00:5e:00:53:30`.
4. **A new round.** `bash preparar.sh` sets up eight random exercises in `trabajo/`. Read `trabajo/ronda.txt` and complete `trabajo/respuestas.txt` by hand. `abreviar` asks for the fixed form; `completar`, for the eight groups of four digits; `link-local`, for the one a machine with that MAC builds; `sale-de-la-mac`, whether that address comes from **that** MAC: answer `yes` or `no`. Write down how many you expect to have right and run `bash check.sh ronda`. If you don’t have Bash, use `python3 red6.py preparar` and `python3 red6.py comprobar ronda`. In the review, `bien` is “right”; `sin contestar`, “unanswered”; `revisala`, “look at it again”; `es otra dirección`, “it’s another address”; and `es la misma dirección, pero no es la forma fija`, “it’s the same address, but not the fixed form.”

**To pick up later:** save your round, with the ones you corrected and which step the mistake was in. For another round, rename `trabajo`.

## 3. Where each address comes from (30 min)

1. Predict, for each pair, whether the two final parts will be the same. Only then run the commands.

   | | First | Second |
   | --- | --- | --- |
   | A | `formar 2001:db8:10::/64 mac 00:00:5e:00:53:10` | `formar 2001:db8:20::/64 mac 00:00:5e:00:53:10` |
   | B | `formar 2001:db8:10::/64 estable eth0 clave-de-caja` | the same command, again |
   | C | `formar 2001:db8:10::/64 estable eth0 clave-de-caja` | `formar 2001:db8:20::/64 estable eth0 clave-de-caja` |
   | D | `formar 2001:db8:10::/64 temporal` | the same command, again |

   Each one is run like this: `python3 red6.py formar 2001:db8:10::/64 mac 00:00:5e:00:53:10`.

2. A laptop is used in the morning at a café and in the afternoon at a library. A site sees it in both places. With each way, can it tell that it’s the same machine **from the final part alone**? Use the pairs that apply.
3. Open `redes/imprenta.txt`. The lab’s `README.en.md` explains each kind of line. **Before running anything**, write down which IPv6 addresses each interface of `caja`, `r1` and `plotter` will have, and where each one comes from: by hand, with the MAC, stable and opaque, or temporary. You don’t need to calculate the hashes: write “hash.”
4. Check with `python3 red6.py direcciones redes/imprenta.txt caja`, and the same with `r1` and `plotter`.
5. Answer:
   - Why doesn’t `r1` build a global address from the advertisement?
   - The plotter has two global addresses. Which would you put in `caja`’s configuration, and what would happen to the other if the network card is changed?

**To pick up later:** save the table of addresses with their origin.

## 4. The print shop without IPv4 (50 min)

It’s two halves of 25 minutes. With a virtual machine, the first takes about 45, not counting installation: those 20 extra minutes are optional and aren’t part of the 170. To shorten it, leave step 6 for another day.

### First half, with a virtual machine

**This lab hasn’t been run yet.** The script and the commands were written from the documentation. There is no reference output: what you see on your machine is what counts. Read `laboratorio.sh` before giving it `sudo`. Everything stays inside `rd6-caja`, `rd6-r1` and `rd6-plotter`.

1. On the machine, outside the lab, save `ip addr > antes.txt` and `ip -6 route >> antes.txt`.
2. The MACs are the ones in the file `redes/imprenta.txt`, but here the kernel builds the final parts. Write down which addresses you expect on `caja`. Then: `sudo bash laboratorio.sh armar` (set up) and `sudo bash laboratorio.sh ver` (show). Does the final part come from the MAC? Where does the IPv6 default route point?
3. In another terminal, leave a capture running:

   ```sh
   sudo ip netns exec rd6-caja tcpdump -n -i eth0 icmp6
   ```

   In the first one, **write down beforehand** which messages will appear until the first `ping` goes out. Then empty the neighbor table and send the `ping`, all in a single command:

   ```sh
   sudo sh -c 'ip -n rd6-caja -6 neigh flush dev eth0; ip netns exec rd6-caja ping -c 3 -W 1 fe80::200:5eff:fe00:5301%eth0'
   ```

   In the capture, look at what comes just before the first `echo request`. **Since it hasn’t been run, we can’t guarantee which of these two cases you’ll see:**

   - **The question appears:** a `neighbor solicitation` from `caja` and a `neighbor advertisement` from `r1`. Write down which address the question goes to and compare its ending with the one you were looking for.
   - **It doesn’t appear:** `caja` already knew `r1`’s physical address. Look further up for a message sent by `r1`, such as a `neighbor solicitation`: it may have carried it. This lab’s `router advertisement` messages don’t. Write down which one it was and repeat the command once.

   In both cases, `sudo ip -n rd6-caja -6 neigh` has to show `r1` with its MAC, `00:00:5e:00:53:01`. They go in a single command so that nothing arrives in between.
4. Predict and test three more: `2001:db8:20::30`, `192.168.20.30` and `fe80::200:5eff:fe00:5330%eth0`.
5. Run `sudo bash laboratorio.sh sin-ipv4`, which removes IPv4. Predict the four addresses in steps 3 and 4 and test them again. If one fails, write down whether an error appears at once or you have to wait.
6. Run `sudo bash laboratorio.sh armar opaca` and `ver`. What changed in `caja`’s addresses? Are its two final parts the same as each other?
7. If a capture was left running, stop it with Ctrl+C. Run `sudo bash laboratorio.sh borrar` (delete). Save `ip addr` and `ip -6 route` again in `despues.txt` and compare with `diff antes.txt despues.txt`. What do you expect? The seconds left until an address or a route expires (`valid_lft` and `expires`) change on their own.

### First half, without a virtual machine

1. For each destination, write down whether `caja` will get a reply **with** IPv4 and **without** IPv4, and why:
   - `fe80::200:5eff:fe00:5301%eth0`, `r1`’s link-local address at the counter;
   - `fe80::200:5eff:fe00:5330%eth0`, the plotter’s;
   - `192.168.20.30`;
   - `2001:db8:20::30`.
2. Check the eight results. The second command first removes IPv4 from every machine:

   ```sh
   python3 red6.py probar redes/imprenta.txt caja 2001:db8:20::30
   python3 red6.py --sin-ipv4 probar redes/imprenta.txt caja 2001:db8:20::30
   ```

3. Look at the `IDA` and the `VUELTA` over IPv6. Which of its two global addresses did `caja` go out with? What will someone who looks at the plotter’s log read tomorrow?
4. Test `r1`’s link-local address without the `%eth0`. If `r1` were the origin, why would it be needed even more?
5. In a copy, `cp redes/imprenta.txt redes/copia.txt`, delete the line `anuncia 2001:db8:10::/64`. Predict which addresses `caja` is left with and which of the four destinations stops working without IPv4. Check it.
6. Write down three things about this part that the program can’t show you.

### Second half, for both options

Now they’re requests to a program, by address or by name. They’re run with `pedir`, with the port at the end:

```sh
python3 red6.py --sin-ipv4 pedir redes/imprenta.txt caja plotter.imprenta.test 8080
```

1. Read `redes/imprenta.txt` and complete this table **before** running anything. The last column is for the first reason it fails.

   | Request from `caja` | With IPv4 | Without IPv4 | If it fails without IPv4, why |
   | --- | --- | --- | --- |
   | `192.168.20.30`, port 8080 | | | |
   | `2001:db8:20::30`, port 9100 | | | |
   | `plotter.imprenta.test`, port 8080 | | | |
   | `trabajos.imprenta.test`, port 9100 | | | |

2. Check all eight.
3. In a new copy, make `plotter.imprenta.test` work without IPv4 with **one** change. Write it down first: on which machine and which line.
4. With that same copy, request `trabajos.imprenta.test`. Repair it one change at a time and write down, after each one, **how the symptom changed**. How many were needed in total?

**To pick up later:** save the tables and the list of changes with their symptom.

## 5. The letting agency (40 min, no help)

Fictional case. A letting agency has two networks joined by `r1`. At the front (`frente`) are the computer `recepcion` and the machine `nombres`, which answers name queries. At the back (`fondo`) is `contratos`, which keeps the leases and shows them on port 8080. On Saturday, with the office closed, they removed IPv4 as a test. From `recepcion`, `contratos.inmo.test` on port 8080 keeps waiting and doesn’t open. With IPv4 it opened.

The network, before anyone touched it, is in `trabajo/inmobiliaria.txt`, which was created with your round. If you no longer have that folder, run `bash preparar.sh` again. Whoever looked into it wrote this report:

> 1. `contratos` shows an address that starts with `fe80:`, so it received `r1`’s advertisement.
> 2. From `r1`, the `ping` to that address with `%eth1` gets a reply. So the leases program works over IPv6.
> 3. On `recepcion`, the name server is listed only as `192.168.90.53`. Without IPv4 it can’t find out any name: that’s the fault.
> 4. Besides, in IPv6 there’s no NAT: once `contratos` works, the leases will be left open to the internet. It’s better to go back to IPv4.

Read the file, without running the program yet, and hand in:

- a verdict on each point: what the evidence supports and what it doesn’t;
- `recepcion`’s request step by step, without IPv4: the name, the way there, the program and the way back;
- the changes, in order, for it to work without IPv4, with the symptom you expect **after each one**. There are still computers that use IPv4, so it has to keep working that way too;
- for point 4, which rule you’d ask for, in words, and how you’d check it on a network of your own;
- what would change your mind and what you can’t know from that file.

Only then compare with `python3 red6.py --sin-ipv4 pedir trabajo/inmobiliaria.txt recepcion contratos.inmo.test 8080`. Make your changes one at a time in that file and request again after each one. When you think it’s done, run `bash check.sh red`; `Red: bien` means it’s right. It accepts any repair that works over both versions without changing machines, cables or MACs. If it says `todavía no anda` (it still doesn’t work), run `pedir` again before undoing anything: since the name has two addresses, it tries the IPv6 one first and then the IPv4 one. Look for where the first one breaks.

**To pick up later:** save your verdict before opening the solution.

> **Source:** the steps in part 1, from [RFC 4862](https://www.rfc-editor.org/rfc/rfc4862.html) and [RFC 8064](https://www.rfc-editor.org/rfc/rfc8064.html). The lab commands, from [ip-netns(8)](https://manpages.debian.org/trixie/iproute2/ip-netns.8.en.html), [ip-link(8)](https://man7.org/linux/man-pages/man8/ip-link.8.html), [ip-neighbour(8)](https://man7.org/linux/man-pages/man8/ip-neighbour.8.html) and [radvd.conf(5)](https://manpages.debian.org/trixie/radvd/radvd.conf.5.en.html). All of that is only linked. The cases, the networks and the program are our own.
