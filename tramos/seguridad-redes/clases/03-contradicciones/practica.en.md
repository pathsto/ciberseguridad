---
original: c1d8bf486b2e
---
# Three captures from the kite workshop

The practice adds up to 160 minutes in six parts. You can stop at the end of any of them: the note “To pick up again” says what to save. If you do it in two sessions, the best place to stop is at the end of part 3.

**Help allowed: documentation** in parts 1 to 5: the class’s texts, the lab’s `README.en.md` and RFC 6104. It’s for understanding a message, not for being given the answer. In part 6, **no help**. Everything is free and needs no account.

**Before checking**, write what you expect to see. **Afterwards**, compare and explain the difference.

**What you need.** Paper, Python 3.9 or later and the lab folder. If you don’t have it, download [the repository as a .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) and unzip it. In the terminal, go into the folder with `cd`. If it ended up in Downloads, for example:

```sh
cd ~/Downloads/ciberseguridad-main/tramos/seguridad-redes/labs/03-contradicciones
bash preparar.sh
```

The second command creates `trabajo/`, where you’ll write. On Windows, or if you don’t have Bash, run `python capturas.py preparar`, and type `python` instead of `python3` in every command.

**Where the captures come from.** The workshop, its network and its people are invented. The three captures were built by a program from the class: they weren’t taken from a network. `capturas.py` (captures) reads those files. It doesn’t open connections or look at your network. Its files and output are in Spanish; `README.en.md` translates them.

**If something fails, don’t go on to the next step.** Write down the command and the message.

- If `python3` isn’t found, install Python from your system’s packages or from [python.org](https://www.python.org/downloads/). If you can’t, work on paper: the solution has the packets that decide, and part 6 doesn’t need any program.
- If it says it couldn’t read a file, check with `pwd` that you’re in the lab folder.
- If it names a line, something there is badly written. `README.en.md` shows the form.

## 1. The causes and the measures (25 min)

1. Open [RFC 6104](https://www.rfc-editor.org/rfc/rfc6104.html) and read §§2 and 3. A *rogue RA* is a router advertisement that doesn’t belong, and the *link* is the local network. It’s about six pages.
2. Answer with the text in front of you:
   - §2.2: what else can a laptop that shares its Internet connection start doing, besides sending advertisements?
   - §2.3: what do the authors say about how many cases were on purpose? What year is the text from?
   - §3.2: on which networks can’t advertisements be filtered at the switch?
   - §3.6: why doesn’t asking each device to identify itself before joining the network prevent the problem?
   - §3.7: if each host accepts advertisements from one address only, what happens the day the router is replaced?
   - §3.8: what does a program that monitors advertisements have to know beforehand?

If the page doesn’t open, go on to part 2 and note that this was left undone.

**To pick up again:** save your answers.

## 2. An address that changes MAC (25 min)

The captures were taken on `mesa`, the design computer, on March 3, 2026. Open `equipos.txt` with a text editor. It’s the list of expected hosts, and at the end it gives the planned changes and what each service has to hand out.

1. Look at the first capture:

   ```sh
   python3 capturas.py ver capturas/arp.pcap
   ```

   Each packet takes up two lines. The first has the number, the time in UTC, the sender’s MAC and the receiver’s; `ff:ff:ff:ff:ff:ff` is “to everyone.” The second says what it carries.
2. On paper, make a table with each ARP packet that **claims to have** an address:

   | No. | IP | MAC it claims | MAC on the list | Do they match? |
   | --- | --- | --- | --- | --- |
   | 1 | `.20` | `:20` | `:20` | yes |
   | 2 | | | | |

   A question counts too: whoever asks states their IP and their MAC.
3. There are two addresses that appear with two MACs. Which one is a contradiction and which one isn’t? Which line of the list decides it?
4. Why doesn’t packet 6 say that anyone has `.30`?
5. For the contradiction, write three things:
   - **What is proven**, with the packet numbers. Notice who `mesa` sent the pings to.
   - **Two explanations** that still stand. Look at what happens **after** the first announcement: is it enough that `planos` had its card replaced?
   - **Which fact separates them**, and where you’d look for it.
6. Write in `trabajo/casos.txt` the two `arp` lines: the numbers of the packets that contradict the list and the MAC of whoever sent them.

**With `tcpdump`, if you have it,** the same file is read like this. `-r` reads from a file, `-e` shows the MACs, `-n` leaves numbers without translating them into names and `-#` numbers the packets. `TZ=UTC` shows the time in UTC. It doesn’t listen to the network, so `sudo` isn’t needed:

```sh
TZ=UTC tcpdump -# -enr capturas/arp.pcap
```

**To pick up again:** save the table and the three things from step 5.

## 3. One offer and one advertisement too many (35 min)

1. Before looking, write which server, which router and which DNS an offer has to carry on this network. It’s in `equipos.txt`.
2. Run `ver` with `capturas/dhcp.pcap`. There are four OFFERs. Decide which ones contradict the list and why there being more than one isn’t enough to know.
3. Three hosts ask for an address. For each one, write which server it chose and whether you can see the confirmation, the ACK. For one of them, no offer can be seen. Does that mean it didn’t receive any? Think about who receives a reply and where the capture was taken.
4. Write the three things from part 2 for this contradiction: what is proven, two explanations and the fact that separates them.
5. Run `ver` with `capturas/anuncios.pcap`. Each advertisement carries a prefix, the start of the network’s IPv6 addresses. Three hosts advertise. Which one doesn’t belong? Why do the other two?
6. What did `mesa` do with the prefix that doesn’t belong? Cite the packets. Then write the three things for this contradiction.
7. Compare the last two contradictions. What do they have in common, and which sentence in §2.2 of the RFC makes it plausible? Does it prove they’re the same device?
8. Complete `trabajo/casos.txt`. Write down which one you’re least sure of and run:

   ```sh
   bash check.sh casos
   ```

   Without Bash, `python capturas.py comprobar casos`. It says which packet doesn’t contradict the list, without giving the answer. It can’t check the explanations: compare those with the solution.

**To pick up again:** save `trabajo/casos.txt` and what you wrote about the three.

## 4. A network you don’t know (15 min)

`preparar.sh` also built a random network in `trabajo/ronda/`, with its own list. At least one of the three captures **doesn’t contradict** the list.

1. Read `trabajo/ronda/equipos.txt`. Then, `ver` with `trabajo/ronda/arp.pcap`, `trabajo/ronda/dhcp.pcap` and `trabajo/ronda/anuncios.pcap`.
2. Complete `trabajo/ronda.txt`. Where there’s no contradiction, write `ninguna` (none) on both lines.
3. Write down how many you expect to get right and run `bash check.sh ronda`.
4. If you got one wrong, write which fact you didn’t look at: the MAC, the server, the prefix or the planned changes.

For another round, rename `trabajo/` and prepare again.

**To pick up again:** save your answer to step 4.

## 5. Following the cable and choosing (30 min)

1. **Prediction.** The switch has a table that says which port each MAC came in on. If you could read it and follow two cables, what would you expect to find with each of your explanations?
2. Open `hallazgos.txt` (findings; it’s translated in `README.en.md`). For `:77` and for `:88`, answer: which explanation is left and which one falls? Is anything still unknown? In one of the two cases the fact is enough to understand why it happened, and in the other it isn’t.
3. **Choose the measure.** The workshop’s switch lets you isolate ports and choose on which ones it accepts DHCP offers and advertisements. It has the ports 1 to 10 that appear in `hallazgos.txt`. What has to keep working:
   - `mesa`, `costura` and `catalogo` use `router`, `reparto` and `planos`.
   - `mesa` and `costura` also use the `plotter`.
   - All three receive DHCP from `reparto` and the advertisements from `router` and `respaldo`.
4. On paper, for each contradiction and each measure, write **stops**, **warns** or **nothing**. Assume that the two extra devices are still plugged in.
5. Copy your choice into `trabajo/medida.txt`. You can use one or combine them. `README.en.md` says what each line is. Write on paper what you expect for each contradiction, and run:

   ```sh
   bash check.sh medida
   ```

   The program **calculates** with the rules in reading 3; it doesn’t test a switch. It marks `REVISAR` (check this) if a contradiction arrives without anyone finding out or if some of the work is cut off. Correct one thing at a time.
6. There are several choices that work. For yours, write what it costs, what still happens and what would change if tomorrow someone plugs the device from port 8 into another port.

**To pick up again:** save `trabajo/medida.txt` and your reasons.

## 6. The tram museum (30 min)

On paper and with **no help**. There are no files and no program. Fictional case.

A tram museum has this list, written a year ago:

| Host | IPv4 | MAC | Switch port | What it hands out |
| --- | --- | --- | --- | --- |
| `router` | `192.168.31.1` | `:01` | 1 | Advertises the prefix `2001:db8:31::/64` |
| `reparto` | `192.168.31.2` | `:02` | 2 | DHCP: router `192.168.31.1` |
| `entradas` | `192.168.31.9` | `:09` | 3 | Sells tickets |
| `boleteria` | given by DHCP | `:40` | 5 | The capture was taken here |

`2001:db8:32::/64` is the prefix of another network, the depot’s, which is on the other side of the same router. This is the capture from `boleteria` (box office). The port column was filled in by the switch, not by the sender:

| No. | When | Port | MAC | Message |
| --- | --- | --- | --- | --- |
| 1 | Monday 10:00 | 3 | `:09` | ARP, announcement: `.9` is at `:09` |
| 2 | Monday 10:05 | 1 | `:01` | Router advertisement: `2001:db8:31::/64` |
| 3 | Thursday 09:30 | 3 | `:19` | ARP, announcement: `.9` is at `:19` |
| 4 | Thursday 09:41 | 1 | `:01` | Router advertisement: `2001:db8:32::/64` |
| 5 | Thursday 09:50 | 5 | `:40` | DISCOVER |
| 6 | Thursday 09:50 | 2 | `:02` | OFFER from `192.168.31.2`: `.50`, router `192.168.31.1` |
| 7 | Thursday 09:50 | 8 | `:5b` | OFFER from `192.168.31.2`: `.200`, router `192.168.31.254` |
| 8 | Thursday 09:51 | 5 | `:40` | REQUEST to `192.168.31.2`: I ask for `.50` |

After Monday there are no more packets from `:09`. Someone wrote this report:

1. “Packet 4 carries a MAC that isn’t on the list.”
2. “Accepting advertisements only from port 1 would have stopped packet 4.”
3. “`entradas` had its network card replaced.”
4. “Packet 7 contradicts the list, even though it says the server is `192.168.31.2`.”
5. “`boleteria` chose the offer in packet 7.”
6. “Packet 7 was sent by an attacker, who copied the server’s address.”

Hand in, as one-line notes:

- a verdict on each point: **correct** if this data shows it, **wrong** if it contradicts it, **unsupported** if it neither shows nor contradicts it;
- for packets 3, 4 and 7: what is proven, two explanations and the fact that separates them;
- one measure for 4 and another for 7, and what each one doesn’t cover;
- which of the three you’d deal with first, and why.

**To pick up again:** save your verdict before opening the solution.

> **Source:** part 1 reads §§2 and 3 of [RFC 6104](https://www.rfc-editor.org/rfc/rfc6104.html), by T. Chown and S. Venaas, which is only linked. The `tcpdump` options, from [tcpdump(1)](https://www.tcpdump.org/manpages/tcpdump.1.html), also only linked. The cases, the captures and the programs are our own.
