---
original: 1d6429db2936
---
# Reading what a machine received

**Allowed help: documentation** in parts 1 to 4: the class texts, the manual pages and the source in part 1. It’s for looking up how something is written, not for getting the answer already made. In part 5, **no help**. Everything is free and needs no account.

It’s 175 minutes in five parts. You can stop at the end of any of them and go on another day with what you saved in “To pick up later.” If you do it in two sittings, the best place to stop is after part 3.

**Before checking**, write what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence proves and something it doesn’t.

**What you need.** Paper, Python 3.9 or later and the lab folder. If you don’t have it, run `git clone https://github.com/pathsto/ciberseguridad.git`. Then, from where you cloned it:

```sh
cd ciberseguridad/tramos/redes/labs/10-dhcp
python3 dhcp.py
```

The last command shows the ones you’re going to use. `dhcp.py` builds and reads DHCP messages written in files, and calculates what a machine reaches with what it received. **It doesn’t open connections or look at your computer’s network.** Its output is in Spanish: `LLEGA` is “arrives,” `NO LLEGA` is “doesn’t arrive” and `opción` is “option.” The table in the lab’s `README.en.md` has the rest of the messages.

**Choose a path** for part 4 and write it down. The other parts are the same for both:

- **With a virtual machine:** your own, with Linux and `sudo`. A real DHCP server and client, on an isolated network.
- **Without a virtual machine:** the same network in a file. Next to each result write “calculated by a program,” not “observed.”

**If something fails, don’t go on to the next step.** Write down the command and the message.

- If `python3` isn’t found, install Python from your system’s packages or from python.org.
- If `dhcp.py` names a line (`línea`) in a file, that line is written wrong. Correct it or copy the original again.
- If `preparar.sh` says there is already a `trabajo/` folder, rename the one that’s there.
- If `laboratorio.sh` stops, run `sudo bash laboratorio.sh borrar`, read the message and, if you can’t solve it, continue on the path without a virtual machine.

## 1. The four messages in the source (20 min)

Open [RFC 2131](https://www.rfc-editor.org/rfc/rfc2131.html). There the messages are called `DHCPDISCOVER`, `DHCPOFFER`, `DHCPREQUEST` and `DHCPACK`.

1. In §3.1, look at figure 3 and steps 1 to 5. Make a table with the four messages: who sends each one and whether the text says it goes to everyone (*broadcasts*).
2. In step 4, what do the servers that weren’t chosen do with the REQUEST?
3. In step 5, what should the client check before using the address? Which message does it send if someone already has it?
4. In §4.3.1, find table 3, “Fields and options used by DHCP servers,” and its DHCPACK column. Which options are mandatory (`MUST`) in the reply to a DHCPREQUEST? In which row do the router and the mask fall? What does that tell you about an ACK that arrives with no router?

If the page doesn’t open, answer points 1 to 3 with reading 1 and note that they weren’t checked against the source, and neither was 4.

**To pick up later:** save the table and the answer to point 4.

## 2. An ACK, byte by byte (35 min)

`clase/mensajes.txt` has the four messages of `recepcion`. This is the end of the fourth one, the ACK. The number on the left is the position, in hexadecimal, of the first byte in each row:

```text
0x0110:  0000 0000 0000 6382 5363 3501 0536 040a
0x0120:  2800 0233 0400 0070 803a 0400 0038 403b
0x0130:  0400 0062 7001 04ff ffff 0003 040a 2800
0x0140:  0206 040a 2800 02ff 0000 0000 0000 0000
```

The bytes `63 82 53 63` are a fixed mark: the options start after it. The zeros at the end are padding.

1. **By hand**, separate the options: code, length and value. The first is `35 01 05`: code 53, length 1, value 5. The next one starts at `36`. Copy the pairs of two digits onto a single line before cutting: an option may continue on the row below.
2. Convert the values to decimal. Option 53 is the message type, and its value 5 is ACK. The other codes are 54, 51, 58, 59, 1, 3 and 6. The duration is four bytes: `0x7080` is 7 × 4096 + 0 × 256 + 8 × 16 + 0.
3. The address delivered isn’t an option. It’s in the `yiaddr` field, at positions `0x3a` to `0x3d`. Find it in `clase/mensajes.txt`.
4. Compare with `python3 dhcp.py leer clase/mensajes.txt 4`. If it doesn’t match, find the option where you lost your place. It’s almost always a length.
5. The network is `10.40.0.0/24` and its router is `10.40.0.1`. Which setting doesn’t belong? Who does it point to? With reading 2, explain how it could have written itself.
6. Look at the four messages with `python3 dhcp.py leer clase/mensajes.txt`. Which ones have a source of `0.0.0.0`? What is the same in all four? What does the REQUEST carry that the DISCOVER doesn’t?
7. **A new round.** `bash preparar.sh` builds a random ACK in `trabajo/ack.txt` and what it should say in `trabajo/plano.txt` (the plan). Read the bytes by hand, starting at `0x011a`, and fill in `trabajo/respuestas.txt` (the answers). The options come in another order and one may be missing. If a setting isn’t in the message, write `ninguno`. The last line, `falla`, asks what doesn’t match the plan: `ninguna` (nothing), `prefijo` (the prefix), `router` or `dns`. Write down how many you expect to get right and run `bash check.sh ronda`. Only then use `leer`. If you don’t have Bash, `python3 dhcp.py preparar` and `python3 dhcp.py comprobar ronda` work too.

If you have `tcpdump`, `tcpdump -nn -v -r clase/mensajes.pcap` shows the same messages in its own words, without `sudo`. It calls the router `Default-Gateway`.

**To pick up later:** save the eight options and your round, with the ones you corrected.

## 3. One setting at a time (35 min)

`redes/veterinaria.txt` describes the network with everything right. Read it. There are five variants. Each one changes **a single thing** in what the server delivers:

| Variant | What changes |
| --- | --- |
| a | router `10.40.0.2`, which is the server and doesn’t forward |
| b | it delivers no router |
| c | mask `255.255.0.0` |
| d | DNS `10.40.0.1`, which doesn’t answer name lookups |
| e | there’s no DHCP server |

1. **Before running anything**, make a table: one row per variant and one column per destination. The destinations are the printer (`10.40.0.30`), appointments by number (`10.40.7.20`), the outside site by number (`203.0.113.50`) and appointments by name (`turnos.veterinaria.test`). Write “arrives” or “doesn’t arrive.”
2. For each “doesn’t arrive” add the reason: which setting causes it and at which step it breaks.
3. Check them one at a time:

   ```sh
   python3 dhcp.py probar redes/variante-a.txt recepcion
   ```

4. Two variants have the same row of “arrives” and “doesn’t arrive.” Which ones? What would the person using the computer notice that’s different? Which setting in its configuration tells them apart without testing anything?
5. Write the shortest order of tests that separates all five. It has to start with one that tells “it received nothing” from “it received a wrong setting.”

**To pick up later:** save the table, with what you corrected and why.

## 4. Correct and wait (45 min)

### The renewal, for both paths

A machine receives its ACK with a 24-hour lease. The server is silent from 11 hours later until 13 hours later. If no one answers between T1 and T2, RFC 2131 recommends waiting half of what is left until T2 before trying again.

1. Work out T1, T2 and the expiry by hand, and when it manages to renew. Was it without a network at any point?
2. Compare with `python3 dhcp.py tiempos 24h 11h 13h`. A real client adds some randomness to those waits.

### With a virtual machine

**This lab has not been run yet.** The script was written from the manual pages. There’s no reference output: what counts is what you see on your machine. Read `laboratorio.sh` before giving it `sudo`. You need the packages `dnsmasq-base`, `dhcpcd-base` and `tcpdump`. The first two bring the program without leaving a service running, and you don’t have to enable any: the lab starts its own. Installing the packages and reading the script may add about 20 minutes the first time; that’s an estimate. If your virtual machine already uses `dhcpcd` for its own network, the script refuses to run: take the other path.

The lab works on a network that has no cable to yours. **Don’t run a DHCP server on a network you share with others.**

1. Outside the lab, save the state of your machine: `{ ip route; hostname; cat /etc/resolv.conf; } > antes.txt`.
2. Set up the network with `sudo bash laboratorio.sh armar`. In another terminal, leave the capture running:

   ```sh
   sudo ip netns exec rd10-recepcion tcpdump -nn -v -i rd10c port 67 or port 68
   ```

3. **Predict** how many messages you’ll see, and which router the ACK carries. In the first terminal, run `sudo bash laboratorio.sh pedir`. Compare the capture with part 2, and the routing table the script shows with the router in the ACK.
4. Predict and test: `sudo ip netns exec rd10-recepcion ping -c 3 -W 1 10.40.0.1` and the same with `10.40.7.20`, which is behind the router.
5. Correct the server with `sudo bash laboratorio.sh servidor bien`. **Without touching the client**, look at its route with `sudo bash laboratorio.sh ver`. The lease lasts 2 minutes. When should the route change by itself? Look every 20 seconds and find in the capture which messages changed it.
6. Turn off the server with `sudo bash laboratorio.sh servidor apagado`. Predict how long it keeps the address. Check it with `ver` for 3 minutes.
7. Stop the capture with Ctrl+C and run `sudo bash laboratorio.sh borrar`. Save the same three things again in `despues.txt` and compare with `diff antes.txt despues.txt`. What do you expect?

### Without a virtual machine

1. Copy the network: `cp redes/variante-a.txt redes/copia.txt`. Look at the exchange with `python3 dhcp.py intercambio redes/copia.txt recepcion` and mark which messages carry the wrong setting.
2. Correct the router in the copy. **Predict** what happens with `recepcion`, which had already received the wrong setting. To represent that, add at the end:

   ```text
   tiene recepcion 10.40.0.114/24 router 10.40.0.2 dns 10.40.0.2
   ```

   Run `probar` and explain the result. Then delete that line, which is the same as making it ask again, and run `probar` once more.
3. Add another machine, `cliente consultorio 00:00:5e:00:53:22`, and cut the range down to a single address: `rango 10.40.0.114 10.40.0.114`. Predict what each one receives. Check it with `intercambio` for both. How is what `consultorio` sees similar to variant e? Where would you look to tell them apart?
4. Work out by hand, with the 8-hour lease, what happens if the server is silent between hours 3 and 9. Compare with `python3 dhcp.py tiempos 8h 3h 9h`.
5. Read points 3 to 6 of “With a virtual machine,” without running them, and write three things that capture could show and this program can’t.

**To pick up later:** save each prediction with its result, and whether it was observed or calculated.

## 5. The senior center report (40 min)

**No help**, and without running `dhcp.py` until your verdict is written. Fictional case.

The network is `172.22.8.0/23`, from `172.22.8.0` to `172.22.9.255`. Until Tuesday at 10:00, the router and the DNS server were one and the same device, `172.22.8.254`. At 10:00 it was removed. Now the router is `172.22.8.1`, and DNS is answered by the server, `172.22.8.5`, which is also the DHCP server. The printer is `172.22.9.40`. The archive, `archivo.centro.test`, is in another network: it’s `172.22.30.7`. Between `172.22.8.100` and `172.22.8.240` there are no addresses set by hand.

At 10:30 the DHCP server was edited. It ended up like this:

```text
rango 172.22.8.120 172.22.8.121
mascara 255.255.254.0
router 172.22.8.1
dns 172.22.8.254
duracion 24h
```

At 11:10, the three computers in the room show this:

| | `mesa` | `aula1` | `aula2` |
| --- | --- | --- | --- |
| Connected at | 08:00 | 10:50 | 10:55 |
| Address | `172.22.8.120/23` | `172.22.8.121/23` | `169.254.33.7/16` |
| Router | `172.22.8.254` | `172.22.8.1` | none |
| DNS | `172.22.8.254` | `172.22.8.254` | none |
| Does it print? | yes | yes | no |
| Does it reach `198.51.100.20`, an outside site? | no | yes | no |
| Does it open the archive by name? | no | no | no |

The server’s log shows the request from `aula2` at 10:55, with no reply. The person on support wrote this report:

> 1. All three say “there’s no internet,” so it’s a single fault.
> 2. `aula2` has `169.254.33.7`: the DHCP server gave it an address from another network.
> 3. `mesa` prints, so it received all its settings correctly. Its problem is the internet provider’s.
> 4. At 10:30 I put the new router on the server and `mesa` is still the same. That change didn’t work: we have to go back.
> 5. `aula1` reaches the outside site by its number, so the router it received works.

Hand in:

- a verdict on each point: what the evidence supports and what it doesn’t;
- for each computer, which setting is wrong and where it came from;
- the changes, in order, with the observation you would make **after each one** and what you expect to see;
- at what time `mesa` would have been fixed by itself, if no one touched it after correcting the server;
- what would make you throw your explanation away and what you can’t know from this information.

Only then make the changes in `trabajo/centro.txt`, which you prepared in part 2. You change only the lines that say what is delivered and the two that start with `tiene`, which are what `mesa` and `aula1` had already received. Check with `bash check.sh red` or `python3 dhcp.py comprobar red`: there is more than one good repair. If it says a machine doesn’t arrive, look at it with `python3 dhcp.py probar trabajo/centro.txt` and its name.

**To pick up later:** save your verdict before opening the solution.

> **Source:** the messages, the options table and the wait between attempts, from §§3.1, 4.3.1 and 4.4.5 of [RFC 2131](https://www.rfc-editor.org/rfc/rfc2131.html). The codes, from [RFC 2132](https://www.rfc-editor.org/rfc/rfc2132.html). The lab commands, from [dnsmasq(8)](https://manpages.debian.org/trixie/dnsmasq-base/dnsmasq.8.en.html), [dhcpcd(8)](https://manpages.debian.org/trixie/dhcpcd-base/dhcpcd.8.en.html) and [ip-netns(8)](https://manpages.debian.org/trixie/iproute2/ip-netns.8.en.html). All of that is only linked. The cases, the messages and the program are our own.
