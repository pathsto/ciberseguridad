---
original: 938e4f7ba80f
---
# One capture, one broken network and six cases

**Help allowed: documentation.** Your notes, the class pages, the manuals and the RFC. It’s for looking up how something is written or what a standard says, not for being given the finished diagnosis. Everything is free and needs no account.

**Before each test write what you expect.** Then compare and explain the difference. It’s the same thing you’ll be asked for in the live practice.

It’s 165 minutes in five parts. You can stop at the end of any of them. The best places are between parts 2 and 3, and after part 5.

The whole class takes more than five hours. One way to split it: up to part 2, two hours; parts 3 to 5, an hour and forty minutes; the planted error, the rehearsal, the seven cases and the submission, another hour and forty minutes.

**What you need.** A terminal with Python 3.9 or later and the lab folder:

```sh
git clone https://github.com/pathsto/ciberseguridad.git   # if you don’t have it yet
cd ciberseguridad/tramos/redes/labs/16-repaso-integrador
bash preparar.sh
```

`diagnostico.py` **calculates, it doesn’t observe**: it reads a network written in a file and applies protocol rules. It doesn’t open connections or look at your network. What it simplifies is in that folder’s `README.en.md`. You don’t need `sudo`. **Its output is in Spanish:** `README.en.md` translates its messages. The ones you’ll see most are `conexión rechazada` (connection refused), `sin respuesta` (no reply) and `(no pasó nada por ahí)` (nothing went by there).

**Without Python or a terminal.** Parts 1, 4 and 5 are the same. In parts 2 and 3 write your prediction, look up the output of that same command in the solution and carry on. Write “read,” not “run.”

**If something fails:** “No pude leer trabajo/aeroclub.txt” (I couldn’t read it) means `bash preparar.sh` is missing or you’re in another folder. If the program names a line in your file, it’s badly written: compare it with the ones next to it. If you’re lost, save your file under another name and run `bash preparar.sh`: it makes a new one.

## 1. Four attempts in one capture (35 min)

Read §3.5.2, “Reset Generation,” in [RFC 9293](https://www.rfc-editor.org/rfc/rfc9293.html#name-reset-generation); it’s short. Look for the first of the three groups, the one about the connection that doesn’t exist. Answer in your own words, and next to each answer copy the short phrase you’re relying on:

1. What is sent in answer to a segment that belongs to no connection? What’s the exception?
2. Where does the RST’s sequence number come from if the segment carried an ACK? And if it didn’t?

Now the capture. In a shipyard, `pizarra` (whiteboard, `172.27.6.14`) talks to `grua` (crane, `172.27.19.8`), which is on another network. There is **one** router in between. Everyone sends their packets with TTL 64. The capture was taken on `pizarra`. It isn’t from a real network: `diagnostico.py` put it together, in a form similar to `tcpdump`’s.

```text
09:14:02.100200 IP (ttl 64) 172.27.6.14.43110 > 172.27.19.8.6100: Flags [S], seq 1804220117, length 0
09:14:02.100800 IP (ttl 63) 172.27.19.8.6100 > 172.27.6.14.43110: Flags [R.], seq 0, ack 1804220118, length 0
09:14:10.250200 IP (ttl 64) 172.27.6.14.43112 > 172.27.19.8.6200: Flags [S], seq 2290417733, length 0
09:14:10.250400 IP (ttl 64) 172.27.19.8.6200 > 172.27.6.14.43112: Flags [R.], seq 0, ack 2290417734, length 0
09:14:21.400200 IP (ttl 64) 172.27.6.14.43096 > 172.27.19.8.6100: Flags [P.], seq 990314555:990314603, ack 2718840021, length 48
09:14:21.400800 IP (ttl 63) 172.27.19.8.6100 > 172.27.6.14.43096: Flags [R], seq 2718840021, length 0
09:14:30.700200 IP (ttl 64) 172.27.6.14.43114 > 172.27.19.8.6300: Flags [S], seq 3377105020, length 0
09:14:31.700200 IP (ttl 64) 172.27.6.14.43114 > 172.27.19.8.6300: Flags [S], seq 3377105020, length 0
09:14:33.700200 IP (ttl 64) 172.27.6.14.43114 > 172.27.19.8.6300: Flags [S], seq 3377105020, length 0
```

3. Separate the four attempts by their source port. For each one: what the program on `pizarra` saw, and whether it’s a **refused connection**, a **reset connection** or **silence**.
4. Check the numbers in the three RSTs against the rule in point 2. Why doesn’t the third look like the other two?
5. The RSTs in the first and the second follow the same calculation. Look in the capture for what tells them apart. What does it suggest? Who could have sent each one?
6. Is **that** enough to be sure? Say at what point you’d take another capture and what you expect to see there for each attempt. Only then run the command that shows the capture taken on `grua`:

   ```sh
   python3 diagnostico.py intentos redes/astillero.txt grua
   ```

7. Someone reports: “On `grua` there’s no program on ports 6100, 6200 and 6300.” Correct that sentence: what is proven for each port and what isn’t.

**To pick up again:** save your seven answers.

## 2. The flying club, from the outside (30 min)

Fictional case. A flying club has four networks joined by `r1`: `oficina` (office), `hangar`, `visitas` (visitors) and `equipos` (servers). Yesterday they replaced the server where flight plans are filed. Since then nobody can open the page `https://planes.aero.test:9443/`. **There is more than one fault.** We’re not telling you how many.

The plan, with the addresses there should be:

| Network | IPv4 | IPv6 | Who’s on it |
| --- | --- | --- | --- |
| `oficina` | `10.112.4.0/23` | `2001:db8:a1:4::/64` | `despacho` (dispatch), `.4.30` |
| `hangar` | `10.112.72.0/24` | `2001:db8:a1:72::/64` | `tablero` (board), `.72.15` |
| `visitas` | `10.112.80.0/24` | `2001:db8:a1:80::/64` | `pasante` (intern), `.80.61` |
| `equipos` | `10.112.40.0/24` | `2001:db8:a1:40::/64` | `planes` (plans), `.26`; `archivo` (archive), `.20`; `nombres` (names, the DNS), `.53` |

In IPv6, the three on `equipos` end the same way: `::26`, `::20` and `::53`. On each network, `r1` has the one ending in 1.

And the table of what has to get through, always over IPv4 **and** over IPv6:

| # | From | To | Protocol and port |
| --- | --- | --- | --- |
| 1 | `oficina` and `hangar` | `planes` | TCP 9443, with HTTPS |
| 2 | `oficina` | `archivo` | TCP 8200, with HTTP |
| 3 | `oficina`, `hangar` and `visitas` | `nombres` | UDP and TCP 53 |
| — | everything else | | doesn’t get through |

“From” is the interface the request comes in on, whatever address the packet states. The clients check the certificate and trust only the “Autoridad del aeroclub” (the flying club’s authority).

1. **Baseline.** Write what you expect from each command and run them. Don’t read `trabajo/aeroclub.txt` yet.

   ```sh
   R=trabajo/aeroclub.txt
   python3 diagnostico.py pedir $R despacho https://planes.aero.test:9443/
   python3 diagnostico.py pedir $R tablero https://planes.aero.test:9443/
   python3 diagnostico.py pedir $R despacho http://archivo.aero.test:8200/
   ```

   Which stages of the request to `planes` have already happened? What does it rule out that `archivo` works, and what doesn’t it?
2. Write down at least **two causes** for the message `despacho` gets. In one of them, `planes` should never find out about the request.
3. For each test decide, **before you run it**, what you expect with each of your causes and whether it separates them:

   | Test | Command |
   | --- | --- |
   | repeating the request | the first one above |
   | `ping` to `planes` | `python3 diagnostico.py ping $R despacho 10.112.40.26` |
   | which address DNS gives | `python3 diagnostico.py nombre $R despacho planes.aero.test` |
   | capturing on `planes` while it’s repeated | `python3 diagnostico.py capturar $R despacho ADDRESS 9443 planes` |

   In the last one, `ADDRESS` is the IPv4 address `despacho` used.
4. Run the ones that separate them first, and then the others. Compare each result with what you wrote. Which cause is left?

**To pick up again:** save your table and the file `trabajo/aeroclub.txt`, unchanged.

## 3. Repairing one at a time (55 min)

Follow this cycle until the network meets the table. Each round is one row of your log:

| What I see, and from where | Two causes | Test that separates them | What I expect after the change | What I changed | What came out | What it rules out |
| --- | --- | --- | --- | --- | --- | --- |

- **Look at one machine at a time.** `python3 diagnostico.py mostrar $R planes` shows only its configuration. Show one when your evidence points to it, not all of them to hunt by eye.
- **One change at a time,** in `trabajo/aeroclub.txt`, and the same request from the same machine. Try from `tablero` too: if the two see something different, that’s a clue.
- **If the message doesn’t change,** find out whether the request gets further before you undo anything. That’s what `capturar` is for, with the points `r1:oficina`, `r1:hangar`, `r1:equipos` and `planes`.
- **What you can change:** the hosts’ addresses, prefixes and routes, DNS records, the router’s rules and the certificate on `planes`. In this network, issuing a certificate means writing the line. **What you can’t:** the hosts and the networks, the addresses of `r1`, each host’s ports and programs, the DNS server each one uses, or the authorities it trusts.
- **Every new rule has to fulfil a row,** and allow nothing else.

When `despacho` and `tablero` open the page, and not before:

```sh
bash check.sh
```

The checker says which row isn’t met (`No se cumple la fila…`), or on which interface something extra comes in (`Pasa algo que ninguna fila permite…`). It doesn’t say where the fault is. Nor does it compare each value with the plan: a prefix that isn’t the network’s own can pass. When it comes out right, compare your changes with the plan yourself.

If it names a row that works for you, ask yourself which variant of that request you didn’t try: `pedir` accepts `-4` or `-6` at the end. Check too whether `nombre` gives an address that doesn’t belong.

**If you’re stuck for more than ten minutes in a round,** open the solution to part 3 and read only the round you’re in. Write down which test you were missing.

**To finish, a prediction.** With everything repaired, save a copy of the file. Then put back the address the A record of `planes` gave before, without touching anything else. Predict what `despacho` sees with the ordinary request, with `-4` and with `-6`. Run all three, explain them and restore your copy.

**Extra, if you have time left.** In a copy, make the certificate come from the `Instalador` (installer) **and** be for `planes-nuevo.aero.test`. Predict what `pedir` says with `-4`, what it says after you correct only the authority, and why it doesn’t report both things at once.

**To pick up again:** save the log and the repaired file.

## 4. Six separate cases (35 min)

They’re all fictional and none needs the program. Allow about six minutes each. Write the calculation or the test, not just the answer.

**A. The photocopier.** The path between two offices allows packets of up to 1340 bytes. The TCP header carries options and is 32 bytes long. A 50,000-byte file has to be sent. How many bytes of data fit in each segment over IPv4, and how many over IPv6? How many segments are needed in each case?

**B. The scale that is sometimes something else.** In a hospital kitchen, everything is on a single network. `mesa-1` opens the scale’s page at `10.150.3.40`. `mesa-2`, with the same address, sees “connection refused.” Both get replies to `ping`. On `mesa-1`, `ip neigh` says that address is `00:00:5e:00:53:21`. On `mesa-2`, `00:00:5e:00:53:7c`. What’s going on? Why doesn’t `ping` show it? What do you look for in order to repair it?

**C. The new link.** A publisher sends books to its printer. The round trip is 70 ms, nothing is lost, and the receiver never allows more than 64 segments of 1460 bytes in flight. They change the link from 20 to 100 Mbit/s and it takes just as long. Calculate the maximum speed that window allows. How many segments in flight would it take to fill the new link? A byte is 8 bits, and an Mbit is 1,000,000 bits.

**D. DNS moves at 15:00.** The DHCP server leases for 8 hours and also hands out the DNS address. At 15:00 the DNS changes address, the DHCP data is corrected and the old one is switched off right away. The machines renew halfway through the lease and stay on. `pc-a` got its address at 09:00; `pc-b`, at 13:30; `pc-c` is switched on at 15:20. Between what times is each one left without names? Until what time should the old one have been left on so that it didn’t happen to anyone?

**E. One way yes, the other way no.** A workshop publishes its schedule on TCP 8443. From the internet it opens over IPv6. Over IPv4, to the public address `203.0.113.30`, it gives “connection refused.” A capture on the router’s outside interface shows the SYN come in and the RST go out. On the inside one there’s nothing. The filter accepts in `forward` what comes in from outside towards the server, `10.150.9.20` and its IPv6 address, on TCP 8443. There’s no filter in `input`. What’s missing, and why doesn’t IPv6 need it? Would widening the `forward` rule help?

**F. A capture without keys.** On a network of yours, with permission, you capture a TLS 1.3 connection without ECH. You don’t have the keys. You can read the destination, `198.51.100.60`, port 443; the name `resultados.laboratorio.test` (a laboratory’s results site) in the client’s first message, and about 2 MB going from the server to the client. Which of these sentences can you support? **1)** The client wanted to talk to `resultados.laboratorio.test`. **2)** It downloaded a lab result. **3)** The server answered `200`. **4)** It received around 2 MB. **5)** The server’s certificate is valid. For each one you can’t, say where you’d find out.

**To pick up again:** save the six answers.

## 5. What you still need to review (10 min)

Open the solution and correct parts 1 to 4. Then make a list of **three rows at most**, the ones you found hardest:

| What I didn’t get right, or got right without knowing why | Class I go back to | Which exercise I redo | I know I’ve got it if… |
| --- | --- | --- | --- |

Getting it right without being able to explain it goes on the list too. Save it for the submission.

**Sources:** §3.5.2 of [RFC 9293](https://www.rfc-editor.org/rfc/rfc9293.html), which is only linked. The repeats in the fourth attempt follow the initial wait and the doubling in [RFC 6298](https://www.rfc-editor.org/rfc/rfc6298.html); a current Linux may repeat at other times. The network, the capture and the six cases are our own.
