---
original: 68d24a20c143
---

You get a capture, the logs of two programs and six statements from a report. You fill in the missing numbers, split the delay among its causes and decide which statements hold up.

<!-- con-niveles
**If you did only the essential classes, there is a shorter version.** Parts 1, 2 and 3 use class 9, and the IPv6 attempt, class 6. They are to go deeper: you can skip them. From part 4, which is the one for objective 4, do two fixes: the connections that pile up and the notice that `molinete` does not receive.
-->

- **Allowed help: documentation.** Classes 1 to 9, the command manuals and a calculator are fine. The assistant is optional and only comes in once you have finished.
- **Where to do it.** On paper or in a text file. Everything you need is on this page: there is nothing to install, no terminal to open and no account to have.
- **At your own pace.** You can stop between one part and the next, and there is no limit on attempts.

## The case

Fictional case. **The capture and the logs are prepared: we wrote them for the case and they do not come from a network we set up.** A ski resort loads the day's passes from `boleteria` into `pases`, a server on another network. Each load does four things:

1. It connects to `pases` on TCP 7070. It tries IPv6 first and, if it cannot, IPv4.
2. It sends the **batch** of passes and waits for the reply.
3. It sends the **close** of the batch and waits for the reply.
4. It tells the `molinete`, over UDP 7171, that there are new passes, and closes the connection.

The load finishes, but it takes more than three seconds, and the `molinete` (the turnstile) never finds out.

| Machine | IPv4 | IPv6 |
| --- | --- | --- |
| `boleteria` | `10.96.1.31` | `2001:db8:e6:1::31` |
| `pases` | `10.96.2.25` | `2001:db8:e6:2::25` |
| `molinete` | `10.96.2.40` | not used |

Between the two networks there is a router, with no filters and no NAT. The round trip takes 90 ms over IPv4 and over IPv6.

These machines follow the classic rules from class 9: the receiver acknowledges each segment right away, and the sender repeats after three duplicate acknowledgments or when the timeout expires, and the timeout doubles each time. The margin of the timeout never goes below 200 ms.

### The capture

It was taken **on `boleteria`**. It is summarized, with one packet per line and the time in seconds from the start. It is everything that was seen on those ports up to second 20. The sequence numbers are relative, as `tcpdump` shows them: `seq 1:1461` is bytes 1 to 1460. The `ack` was left out of lines 17 and 23. There are four gaps, from **a** to **d**.

```text
n   time     from → to                 what
 1   0.000   boleteria:48210 → pases:7070   IPv6  [S]   seq 0
 2   0.090   pases:7070 → boleteria:48210   IPv6  [R.]  seq 0, ack 1

 3   0.091   boleteria:41902 → pases:7070   IPv4  [S]   seq 0
 4   0.181   pases:7070 → boleteria:41902   IPv4  [S.]  seq 0, ack 1
 5   0.181   boleteria:41902 → pases:7070   IPv4  [.]   ack 1

 6   0.182   boleteria:41902 → pases:7070   IPv4  [.]   seq 1:1461, 1460 bytes
 7   0.182   boleteria:41902 → pases:7070   IPv4  [.]   seq 1461:2921, 1460 bytes
 8   0.182   boleteria:41902 → pases:7070   IPv4  [.]   seq 2921:4381, 1460 bytes
 9   0.182   boleteria:41902 → pases:7070   IPv4  [.]   seq 4381:5841, 1460 bytes
10   0.182   boleteria:41902 → pases:7070   IPv4  [P.]  seq 5841:6461, 620 bytes
11   0.272   pases:7070 → boleteria:41902   IPv4  [.]   ack 1461
12   0.272   pases:7070 → boleteria:41902   IPv4  [.]   ack (a)
13   0.272   pases:7070 → boleteria:41902   IPv4  [.]   ack (a)
14   0.272   pases:7070 → boleteria:41902   IPv4  [.]   ack (a)
15   0.273   boleteria:41902 → pases:7070   IPv4  [.]   seq 1461:2921, 1460 bytes
16   0.363   pases:7070 → boleteria:41902   IPv4  [.]   ack (b)

17   2.463   pases:7070 → boleteria:41902   IPv4  [P.]  48 bytes, “batch saved”
18   2.463   boleteria:41902 → pases:7070   IPv4  [.]   ack 49

19   2.470   boleteria:41902 → pases:7070   IPv4  [P.]  seq (c), 90 bytes, the close of the batch
20   2.760   boleteria:41902 → pases:7070   IPv4  [P.]  seq (c), 90 bytes
21   3.340   boleteria:41902 → pases:7070   IPv4  [P.]  seq (c), 90 bytes
22   3.430   pases:7070 → boleteria:41902   IPv4  [.]   ack 6551
23   3.432   pases:7070 → boleteria:41902   IPv4  [P.]  12 bytes, “closed”
24   3.432   boleteria:41902 → pases:7070   IPv4  [.]   ack 61

25   3.440   boleteria:39277 → molinete:7171  IPv4  UDP, 16 bytes
26   3.441   boleteria:41902 → pases:7070   IPv4  [F.]  seq 6551, ack 61
27   3.530   molinete → boleteria           IPv4  ICMP 10.96.2.40 udp port 7171 unreachable
28   3.531   pases:7070 → boleteria:41902   IPv4  [.]   ack (d)
```

### The logs

The one from `boleteria`, with the time of the capture:

```text
3.432  load finished
3.440  notice to molinete sent
```

The one from `pases`, with **its own clock**, which does not match the one in the capture:

```text
07:12:40.318  batch complete, 6460 bytes
07:12:42.418  batch saved, reply handed to the system
```

And `ss` at 20 seconds, with the columns that matter:

```text
On pases
State        Local               Peer                 Process
LISTEN       0.0.0.0:7070        0.0.0.0:*            pases
CLOSE-WAIT   10.96.2.25:7070     10.96.1.31:41902     pases
CLOSE-WAIT   10.96.2.25:7070     10.96.1.31:41655     pases
CLOSE-WAIT   10.96.2.25:7070     10.96.1.31:41388     pases

On boleteria
State        Local               Peer                 Process
FIN-WAIT-2   10.96.1.31:41902    10.96.2.25:7070      -
```

`41655` and `41388` are from yesterday's load and the one from the day before.

### The report

> 1. IPv6 does not work between the two networks: the first attempt failed.
> 2. The load is slow because the network loses packets. Without losses, it would finish almost instantly.
> 3. Repeating cost more than nine times as much in the close as in the batch. In the batch, other segments arrived behind the missing one; in the close, there were none behind it.
> 4. The close of the batch was lost twice on the way to `pases`.
> 5. `pases` piles up unfinished connections because `boleteria` does not close them.
> 6. The notice reached `molinete`, and no program received it.

## What you have to do

1. **The gaps.** Fill in **a**, **b**, **c** and **d**, each with its calculation. Then say which segment of the batch was missing, and which lines tell you.
2. **The delay.** Up to “load finished”, 3.432 seconds go by. Write, with the lines each number comes from:
   - how much the repetition of the batch added and how much the repetitions of the close added;
   - how long `boleteria` waited for `pases` to save the batch, and how you know that wait is not the network's;
   - how long it would have taken with no repetitions at all, and how long if `pases` saved instantly but the repetitions were still there.
3. **The report.** For each statement, say whether it **holds up**, **is false** or **cannot be known** with this data. For the first two answers, give the fact that shows it. For the third, give another explanation that would look the same and what you would have to look at to decide.
4. **The fixes.** For each of these three problems, what you would change and on which machine, and what would look different in a capture or in `ss` after the change:
   - the IPv6 attempt that fails;
   - the connections that pile up;
   - the notice that `molinete` does not receive.

## What you hand in

A single text with the four parts. You do not need to write code or commands: saying what each program does differently is enough.

## Check your work

Use “Compare your solution”, further down on this page. It is enough on its own, without an assistant: it has the calculations, the six statements explained and several fixes that count and others that do not.

1. **Open it once your work is finished:** it contains the solution. If you want an assistant to review your work, do that first.
2. **Compare one part at a time.** It follows the same order as the assignment, and each part says what its objective needs to be **“achieved”**.
3. **Find the fact in your work that shows it** and check it:
   - **A time:** subtract two lines of the capture.
   - **A sequence number:** add up bytes. The SYN and the FIN take up one each.
   - **A fix:** find which line of the capture or of `ss` would change.
4. **If one is “not yet”,** fix that part and compare again. There is no averaging.

It is complete when **all four objectives are “achieved”** and you have checked one fact for each.<!-- con-niveles  In the essential version, only objective 4 counts, with its two fixes.--> You decide.

### If you want a review from your assistant

It is optional. It gives you hints, and it does not decide whether you did it or pass the stage for you. The text to copy is under “Ask your assistant for a review”. Use it once your work is finished and before you open the solution. A free one will do.

<!-- con-niveles
- **Fill in the line “Version I did”,** near the top of the text, with “essential” or “full”.
-->
- **When it asks for your work,** paste all four parts in a single message.<!-- con-niveles  In the essential version, only the two fixes from part 4.-->
- **For each objective it answers** “achieved” or “not yet”<!-- con-niveles  (or “not applicable”, if you did the essential version)-->, with a specific fact. If something is missing, it gives you a hint and not the solution. Fix it and paste your whole work again.

**It can be wrong**, even when it sounds sure: it can subtract two times incorrectly, read a cause that the capture does not show or call something achieved when it is not. Do not believe it without looking:

- Ask it for the number of the line it used to decide. Do that when it says “achieved” too.
- Check that fact yourself, as in step 3 above.
- If it does not match what it said, what you checked is what counts. Show it and ask it to review its answer.
- If it makes up rules, gives you the solution or stays confused, start a new chat or go on without it.

## If you get stuck

- **You do not know what goes in an `ack`.** It is the next byte that is missing, not the last one that arrived. Go back to [reading 1 of class 9](../../clases/09-tcp-perdidas-esperas-ritmo/lectura-1.en.md) and [reading 1 of class 8](../../clases/08-tcp-abrir-y-cerrar/lectura-1.en.md).
- **The pieces of the delay do not add up.** Write the 3.432 seconds as a list of subtractions between lines, without skipping any. Then mark which part would have been there even with no repetitions.
- **You do not know what a refusal proves.** Go back to [reading 2 of class 8](../../clases/08-tcp-abrir-y-cerrar/lectura-2.en.md) and, for UDP, to [reading 2 of class 7](../../clases/07-puertos-sockets-udp/lectura-2.en.md).
- **All the statements look false to you, or all true.** Ask yourself what would be seen on `boleteria` if the statement were false. If it would look the same, the data is not enough.
- **You do not know who has to close.** Go back to [reading 3 of class 8](../../clases/08-tcp-abrir-y-cerrar/lectura-3.en.md).
- **You do not know what `0.0.0.0` says.** Go back to [reading 4 of class 6](../../clases/06-ipv6-en-la-misma-red/lectura-4.en.md).
- **Twenty minutes have gone by and you are not moving forward.** Leave it and come back another day, or open “Compare your solution” and read only the part you are on.

> **Source:** the case, the capture, the logs and the report are our own. That the SYN and the FIN take up one number, from §3.4 of [RFC 9293](https://www.rfc-editor.org/rfc/rfc9293.html); the three duplicate acknowledgments, from §3.2 of [RFC 5681](https://www.rfc-editor.org/rfc/rfc5681.html); the timeout that doubles, from §5 of [RFC 6298](https://www.rfc-editor.org/rfc/rfc6298.html). The 200 ms are the Linux value, from `tcp_rto_min_us` in the [kernel documentation](https://docs.kernel.org/networking/ip-sysctl.html). That a model can present something false with confidence is in [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), section 2.2. All of it is linked only.
