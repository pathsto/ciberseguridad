---
original: e82267a975c6
---
# What slowed this transfer down

**Help allowed: documentation** in parts 1 to 5: the class texts, the manual pages and the sources in part 1. It’s for looking up how something is written, not for being given the prediction ready-made. In part 6, **no help**. Everything is free and needs no account.

It’s 205 minutes in six parts. You can stop after any of them and go on another day with what you saved under “To pick up later.” If you’re doing it over two days, stop after part 3: part 4 starts a new topic.

**Before checking**, write down what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence proves and something it doesn’t.

**What you need.** Paper, Python 3.9 or later and the lab folder. If you don’t have the repository, run `git clone https://github.com/pathsto/ciberseguridad.git`. Then, from where you cloned it:

```sh
cd ciberseguridad/tramos/redes/labs/09-tcp-perdidas
python3 ritmo.py
```

The last command shows the help. `ritmo.py` simulates a transfer with the classic rules of the class, not with Linux’s, and an invented clock. **It calculates, it doesn’t observe:** it doesn’t open connections or look at your computer’s network. Its commands and output are in Spanish:

| In the program | Means |
| --- | --- |
| `seguir`, `medir` | follow, measure |
| `rtt=`, `ventana=`, `pierde=` | round trip, receive window, which sends are lost |
| `perdida=`, `semilla=`, `semillas=` | percentage lost, seed, how many seeds |
| `minimo=rfc`, `minimo=linux` | the RFC’s floor, Linux’s floor |
| `medición`, `RTO con el mínimo de Linux` | measurement, RTO with Linux’s floor |
| `congestión 11` | congestion window of 11 |
| `se pierde en el camino` | lost on the way |
| `repetida` | duplicate ACK |
| `tres confirmaciones repetidas` | three duplicate ACKs |
| `falta otro de la misma tanda` | another one from the same batch is missing |
| `venció el timeout de 1000 ms` | the 1000 ms timeout expired |
| `otra vez` | sent again |
| `ms hasta la última confirmación` | ms until the last acknowledgment |
| `Envíos con datos`, `perdidos` | sends with data, lost |
| `repetidos por timeout`, `por confirmaciones repetidas` | resent by timeout, by duplicate ACKs |
| `Sin ninguna pérdida`, `Con algún timeout vencido` | with no loss, with some timeout expired |
| `el menor`, `el del medio`, `el mayor` | the smallest, the median, the largest |

**Choose an option** for part 5 and write it down. The other parts are the same for both:

- **With a virtual machine:** your own, with Linux 6.6 or later, `sudo`, `iproute2`, `ethtool`, `tcpdump` and Python. You set up the network with network namespaces.
- **Without a virtual machine:** you go on with the simulator. Next to each result write “calculated by a program,” not “observed.”

**If something fails, don’t go on to the next step.** Write down the command and the message.

- If `python3` isn’t found, install Python from your system’s packages or from python.org. If you can’t use Python, do parts 1, 2, 3 (steps 1 and 2) and 6 by hand and compare with the solution after writing your predictions. Parts 4 and 5 and the round are left pending: write that down.
- If `ritmo.py` says it doesn’t understand an option (`no entiendo`), they go without spaces: `rtt=40`, not `rtt = 40`.
- If a page in part 1 doesn’t open, do what you can with reading 2 and write down what was left unchecked.
- If `laboratorio.sh` stops while setting up, it deletes what it had set up and ends. Read the message and, if you can’t solve it, go on with the option without a virtual machine.

## 1. The timeout in the sources (25 min)

1. In [RFC 6298](https://www.rfc-editor.org/rfc/rfc6298.html), read §§2 and 5. Make a table with rules 2.2, 2.3, 2.4, 5.3, 5.4 and 5.5: what each one says, in your own words, and whether it uses *MUST*, *SHOULD* or neither.
2. Why does 2.3 insist on the order of the two calculations? What would change if they were done the other way round?
3. In the [kernel documentation](https://docs.kernel.org/networking/ip-sysctl.html), find `tcp_rto_min_us` and `tcp_early_retrans`. Write down the default value of each and what it’s for. Which of the two contradicts rule 2.4, and which word in the RFC allows it?
4. If you have Linux, run `sysctl net.ipv4.tcp_rto_min_us net.ipv4.tcp_early_retrans net.ipv4.tcp_congestion_control`. The names depend on the version: if one doesn’t exist, write down the version `uname -r` gives.

**To pick up later:** save the table and the two values.

## 2. The timeouts, by hand (20 min)

1. A connection measures 200, 120 and 360 ms, in that order. Calculate **by hand** SRTT, RTTVAR and SRTT + 4 × RTTVAR after each one. Next to it, put the RTO with the RFC’s floor (one second in total) and with Linux’s (200 ms of margin).
2. Another measures 700 and 700. Predict whether the RTO goes up, goes down or stays the same with the second, and calculate it. Does the floor matter?
3. Check both, and also the one left to complete in reading 2:

   ```sh
   python3 ritmo.py rto 200 120 360
   python3 ritmo.py rto 700 700
   python3 ritmo.py rto 100 180 110
   ```

   If it doesn’t match, first check whether you used the previous SRTT for RTTVAR.

**To pick up later:** save the calculations, with what you corrected.

## 3. Eight segments, one loss (50 min)

1. The round trip is 40 ms, the receiver announces 44 and the classic rules apply, with the RFC’s floor. 8 segments are sent. **By hand**, draw the sends and the acknowledgments of each case and complete:

   | | Send that is lost | How the sender finds out | Milliseconds until the last acknowledgment |
   | --- | --- | --- | --- |
   | a | none | | |
   | b | 3 | | |
   | c | 5 | | |
   | d | 6 | | |
   | e | 8 | | |

   A hint to start: the first 40 ms are the opening, and all eight are sent together.
2. Between `c` and `d` a single number changes. Explain the difference without mentioning time.
3. Check them one at a time, for example:

   ```sh
   python3 ritmo.py seguir 8 rtt=40 pierde=3
   ```

4. Predict and check one change: case `e` with `minimo=linux`. Look `d` up too in the table in reading 2: would a real Linux wait for the RTO?
5. **A new round.** `bash preparar.sh` sets up two calculations and five random transfers in `trabajo/`, without notes. Read `trabajo/ronda.txt` and complete `trabajo/respuestas.txt`. For `R1` and `R2`, the two timeouts in ms, the RFC’s and the one with Linux’s floor, separated by a space: `R1 = 1000 340`. For each transfer, one of these four:

   | You write | When |
   | --- | --- |
   | `timeout SEGMENT MS` | that segment was lost and was resent when the timeout expired |
   | `duplicates SEGMENT MS` | that segment was lost and was resent because of duplicate ACKs |
   | `receiver` | nothing was resent, and what was in flight reached the announced window while there was still something to send |
   | `nothing` | nothing was resent and the announced window never held it back |

   MS is the milliseconds between the first time that segment was sent and the second. Write down how many you expect to have right and run `bash check.sh`: `bien` means right, `revisala`, check it. If you don’t have Bash, use `python3 ritmo.py preparar` and `python3 ritmo.py comprobar`.

**To pick up later:** save your drawings and the round, with what you corrected. For another round, rename `trabajo`.

## 4. Delay or loss? (40 min)

The film club from the readings sends the sheet (4 segments) and the recording (2000). The usual link has a round trip of 20 ms and loses nothing. It’s offered two replacements:

- **Delay:** a round trip of 220 ms, without losses.
- **Loss:** 20 ms, and 2 out of every 100 segments are lost.

1. **Predict before running anything.** For the sheet and for the recording: which of the two takes longer? Write the reason and how many round trips you calculate for the sheet.
2. Measure. With `semillas=100` the program repeats the transfer a hundred times, with different draws:

   ```sh
   python3 ritmo.py medir 4
   python3 ritmo.py medir 4 rtt=220
   python3 ritmo.py medir 4 perdida=2 semillas=100
   python3 ritmo.py medir 2000
   python3 ritmo.py medir 2000 rtt=220
   python3 ritmo.py medir 2000 perdida=2 semillas=100
   ```

   Put it in a table. Where there’s a draw, write down the smallest, the median and the largest.
3. For the sheet with loss, why does the median say nothing bad and the largest does? What would you tell someone who only looks at the average?
4. Run `python3 ritmo.py medir 2000 perdida=2 semilla=1` and the same with `semilla=15`. Repeat the first one. What is fixing the seed good for, and what does a single one **not** prove?
5. **Change a single thing.** The `videoteca` now announces a window of 1000 segments. Predict which of the two replacements weighs more on the recording and repeat the last two measurements of step 2 with `ventana=1000`. Which one did it help, and why hardly the other?
6. Both things at once: `rtt=220 perdida=2`, with the usual window. Do you expect the sum of the two delays? Check it with the recording and explain the number.
7. Write a rule that works for the film club, with its condition: “for … what weighs more is …, as long as ….”

**To pick up later:** save the table, your predictions and the rule.

## 5. The same question, closer to a network (40 min)

The minutes don’t include installing packages. They’re an estimate: nobody has timed them with the virtual machine yet.

### With a virtual machine

**This lab has not been run yet.** The script and the commands were written from the documentation. There’s no reference output: what you see on your machine is what counts. Read `laboratorio.sh` before giving it `sudo`. Each machine is a network namespace, and everything stays inside `rd9-cabina`, `rd9-r1` and `rd9-videoteca`. The delay and the loss are added by `r1` with `netem`, a kernel tool for imitating bad networks.

1. On the machine, outside the lab, save `ip route > antes.txt` and `ip -br link >> antes.txt`.
2. Set up the network with `sudo bash laboratorio.sh armar`. In another terminal, in the same folder, leave the receiver running:

   ```sh
   sudo ip netns exec rd9-videoteca python3 transferir.py recibir 192.168.91.20 20009
   ```

3. In the first one, send the sheet and the recording:

   ```sh
   sudo ip netns exec rd9-cabina python3 transferir.py enviar 192.168.91.20 20009 4
   sudo ip netns exec rd9-cabina python3 transferir.py enviar 192.168.91.20 20009 2000
   ```

   Compare the RTO it shows with the SRTT. Is it like what reading 2 says?
4. Predict the order and repeat both transfers after `sudo bash laboratorio.sh demora` (delay) and after `sudo bash laboratorio.sh perdida` (loss). With loss, send the sheet twenty times and write down the largest time:

   ```sh
   for i in $(seq 20); do
     sudo ip netns exec rd9-cabina python3 transferir.py enviar 192.168.91.20 20009 4
   done
   ```

   Does the **order** match the one in part 4? The numbers don’t have to match.
5. Now look for what slowed it down. With the loss on, open a capture at each end, in two more terminals:

   ```sh
   sudo ip netns exec rd9-cabina tcpdump -n -ttttt -i eth0 tcp > cabina.txt
   sudo ip netns exec rd9-videoteca tcpdump -n -ttttt -i eth0 tcp > videoteca.txt
   ```

   Send a transfer of 200 segments and stop the captures with Ctrl+C. In `cabina.txt`, choose a `seq` that is sent twice. Point out the first send, the second and what arrived just before the second: how many duplicates, or silence? Look for the same `seq` in `videoteca.txt`: how many times is it there? If none is repeated, send again with more segments. If after three tries you still don’t see one, write it down and switch to the option without a virtual machine.
6. Stop the receiver with Ctrl+C and run `sudo bash laboratorio.sh borrar`. Save `ip route` and `ip -br link` again in `despues.txt` and compare with `diff antes.txt despues.txt`. What do you expect?

### Without a virtual machine

1. Run `python3 ritmo.py seguir 40 perdida=5 semilla=9 > larga.txt`. Find each segment that was sent twice. For each one, write down when it was sent for the first time, when for the second and what had arrived just before. `falta otro de la misma tanda` means that, when one gap was filled, the acknowledgment showed another: it’s resent at once, without counting three again.
2. Mark the longest silence. What part of the total went there? Predict the total with `minimo=linux` and check it.
3. Follow the `congestión` column: how far does it drop after the first fast repair, and how far after the timeout?
4. **Change a rule.** Copy the program with `cp ritmo.py copia.py`. In the copy, change `INICIAL = 10` to `INICIAL = 3`. Predict how long the sheet and the recording take now with `rtt=220`, and check it. Which one feels it more, in proportion?
5. If you have Linux or macOS, make a real transfer inside your machine, in two terminals and without `sudo`: `python3 transferir.py recibir 127.0.0.1 20009` and `python3 transferir.py enviar 127.0.0.1 20009 2000`. Close with Ctrl+C. Why is this no good for knowing whether delay or loss weighs more? On Linux, compare the RTO with the SRTT.
6. Read steps 4 and 5 of “With a virtual machine,” without running them. Write what the capture at the `cabina` would show, and the one at the `videoteca` wouldn’t, when a segment is lost at `r1`.

**To pick up later:** save each prediction with its result, and whether it was observed or calculated. Delete `antes.txt`, `despues.txt`, `cabina.txt`, `videoteca.txt`, `larga.txt` and `copia.py` if you no longer need them. If you stopped `armar` with Ctrl+C, run `sudo bash laboratorio.sh borrar`.

## 6. The library’s report (30 min)

**No help.** Don’t run `ritmo.py` until you finish. Fictional case.

A library has a storage building in another city. The round trip is 90 ms. During the day it makes short queries, of 3 segments. At night it sends a backup of 3000. People complain about both. The data was calculated by `ritmo.py`, with the RFC’s floor. Read it as if it had been measured in a network: don’t use as evidence what the simulator leaves out, for example that no acknowledgment is ever lost there.

| What was measured | Result |
| --- | --- |
| 500 daytime queries | 486 took 180 ms; 14 took 1270 ms |
| The backup, at night | 9180 ms; no segment resent |

One of the slow queries, seen from the library (`ventana` is the receive window):

```text
      0.0  > SYN
     90.0  < SYN-ACK  ventana 44
     90.0  > seg 1
     90.0  > seg 2
     90.0  > seg 3
    180.0  < ack 2    ventana 44
    180.0  < ack 3    ventana 44
   1180.0  > seg 3
   1270.0  < ack 4    ventana 44
```

A piece of the backup, when it was about halfway:

```text
   4590.0  < ack 1442 ventana 30
   4590.0  > seg 1471
   4590.0  < ack 1443 ventana 30
   4590.0  > seg 1472
```

Whoever looked into it wrote this report:

> 1. The slow queries waited a whole second without anything happening. That time is the retransmission timeout, not the trip.
> 2. The backup is long, so it lost many more segments than the queries. That’s why it takes nine seconds.
> 3. Segment 3 was lost on its way to the storage building: the library had to send it twice.
> 4. It’s worth paying for a link with fewer losses: it fixes both complaints.

Hand in:

- a verdict on each point: what the evidence supports and what it doesn’t;
- for the backup: how many segments are in flight in that piece, what limits them and how many round trips it used, roughly;
- for the slow query: where the 1270 ms come from, with the sum;
- one change for each complaint, and what should happen to each number if you’re right. Say it **before** checking;
- what would make you throw your explanation away;
- what you can’t know from this data.

Only then check your change for the backup with `python3 ritmo.py medir 3000 rtt=90 ventana=30` and the window you proposed.

**To pick up later:** save your verdict before opening the solution.

> **Source:** the rules in part 1, from [RFC 6298](https://www.rfc-editor.org/rfc/rfc6298.html) and the [kernel documentation](https://docs.kernel.org/networking/ip-sysctl.html). The lab commands, from [tc-netem(8)](https://man7.org/linux/man-pages/man8/tc-netem.8.html), [tcpdump(1)](https://www.tcpdump.org/manpages/tcpdump.1.html), [ethtool(8)](https://man7.org/linux/man-pages/man8/ethtool.8.html), [ip-netns(8)](https://manpages.debian.org/trixie/iproute2/ip-netns.8.en.html) and [veth(4)](https://man7.org/linux/man-pages/man4/veth.4.html). All of that is link only. The cases, the tables and the programs are our own.
