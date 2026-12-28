---
original: 1e2163bcadfa
---

At a station that measures a glacier, someone read hundreds of photos one night and afterwards something big went out to the internet. With logs from six places, one of them with the wrong time, you build the timeline, decide what is proved and limit the access that was left open.

<!-- con-niveles
**The essential classes are enough.** Classes 7 and 10 help, but they are to go deeper: you do not need them.
-->

- **What you download.** A single text file, `registros.txt`: what the router, the two sensors and the servers wrote down that night. The end of “The case” says what each section has and translates its notes, which are in Spanish. It contains no results: you can open it from the start.
- **Help allowed: documentation.** The class readings and the [sshd(8)](https://manpages.debian.org/trixie/openssh-server/sshd.8.en.html) manual, in the part “AUTHORIZED_KEYS FILE FORMAT”, are fine. The assistant is optional and only comes in once you have finished.
- **Where to do it.** On paper or in a text file, by reading saved logs. You do not need a virtual machine.
- **At your own pace.** You can stop at the end of any part and there is no limit on attempts.

## The case

Fictional case. A mountain station measures how much a glacier moves. It is three hours behind UTC. Today is Monday, June 14, 2027, and someone is reviewing the night of Tuesday the 8th to Wednesday the 9th. The names are in Spanish.

```text
 base 10.92.1.0/24              router r1                     internet
   gabinete   10.92.1.12  ----- |  goes out with          |
   others, by DHCP              |  198.51.100.20          |---- internet
                                |                         |
 servidores 10.92.2.0/24        |  tunnel 10.92.9.0/24    |
   puente     10.92.2.5   ----- |    elsa   10.92.9.2     |
   mediciones 10.92.2.10        |    dario  10.92.9.3     |
   fotos      10.92.2.11        +-------------------------+
```

- `puente` (bridge) is an SSH server. `mediciones` (measurements) shows the data on TCP 8443. `fotos` (photos) stores the photos on TCP 445. All three are on the same subnet, `servidores` (servers). `gabinete` is the office computer. `impresora` is the printer and `estacion-meteo`, the weather station.
- `fotos` lets any host on the `servidores` subnet read with the `lectura` (reading) account, without a password.
- The filter on `r1` lets `elsa` reach only `mediciones`, TCP 8443, through the tunnel, and `dario`, only `puente`, TCP 22.
- **`dario`** maintains the glacier’s sensors. Dario gets into the `visitas` (visitors) account on `puente` over SSH and, with port forwarding, looks at `mediciones`, TCP 8443. Dario needs nothing else.
- **`nora`** administers `puente` from `gabinete`, with the same account and a separate key. Nora needs a terminal.

There are two sensors on `r1`, both with the time of `r1`:

- **`dentro`** (inside) sees what crosses `r1`, before it changes the addresses to go out to the internet.
- **`afuera`** (outside) sees what goes out and comes in on the internet cable, after that change.

[`registros.txt`](registros.txt) (logs) has nine sections, with an identifier on each line: the tunnel (T), the connections `dentro` saw (F) and its status (G), the ones `afuera` saw (A), the name queries (N), the DHCP leases (P), what SSH wrote down on `puente` (S), what `fotos` wrote down (H) and the keys `puente` accepts (K).

The notes are in Spanish. This is what you need from the headings:

| Section | Time | What else it says |
| --- | --- | --- |
| T | UTC | What `wg show` answers, saved each minute; only the minutes when something changed. `guardado` is when it was saved; `último saludo`, the last handshake |
| F | UTC | One line per connection. `subió` and `bajó` are bytes of IP packets, up and down, seen from the host that opened the connection. It has everything noted between 00:30:00 and 02:30:00 on June 9, except the queries to the name server. `inicio` and `fin` are start and end; `origen` and `destino`, source and destination |
| G | UTC | `empezó a mirar`: it started watching. `se detuvo: reinicio por actualización`: it stopped, restarting for an update. `sigue mirando`: still watching. `Paquetes perdidos por el kernel`: packets dropped by the kernel |
| A | UTC | It did not stop and lost no packets. It has every connection in those two hours except the tunnel. `nombre a la vista` is the name that can be read at the start of TLS; under ECH, `sí` is yes |
| N | UTC | Every query in those two hours. TTL is how many seconds whoever asked can keep the answer |
| P | Local time of the station, UTC-3 | `desde` and `hasta` are from and until; `fija`, a fixed address |
| S | UTC | `puente` takes it by NTP, just like `r1`. It writes down who comes in (`entró la cuenta … con la clave …`: the account came in with that key) and who goes out (`se cerró la sesión`). It does not write down port forwarding |
| H | Local time of `fotos`, which does not use NTP | June 8. It has all its connections between 21:30 and 23:20. `conexión desde`: connection from. `se cerró`: it was closed. H4 is the first file read and H5 the last one, with the total |
| K | | `authorized_keys` of `visitas` on `puente`. The keys are cut short |

## What to do

**1. The times.**

- The clock of `fotos` is not right. Work out how much has to be added to it to get UTC, with two pairs of lines that show the same event in `fotos` and in another log.
- Convert to UTC the connection `fotos` received from `puente`, the first read and the last one.
- Say which host had the lease of `10.92.1.63` at 01:33:01 UTC, and the sum you did.

**2. The timeline.** The steps in order, in UTC, each one with the identifier that supports it. At least these have to be there: the SSH session with the `dario` key, the connection from `puente` to `fotos`, the first and the last read, the moment `dentro` stopped and the moment it came back, the query from `10.92.1.63` and the big upload to the internet.

**3. Eleven statements.** Someone wrote them in a report. Put each one in a category:

- **proven:** a log shows everything it says;
- **refuted:** a log contradicts it;
- **not enough:** no log shows it whole and none contradicts it. It may be true.

For the first two, cite the line. For the third, write which fact is missing.

1. “At 01:03 UTC an SSH session was opened on `puente` with the `dario` key.”
2. “The one who opened that session was Dario in person.”
3. “`fotos` started handing over the 412 files before that session was opened.”
4. “The 412 photos left the station through that session.”
5. “That night `puente` did not connect to `fotos`: the `dentro` sensor did not see it.”
6. “When `10.92.1.63` asked for `deposito.nubeblanca.example`, the address was leased to `impresora`.”
7. “Before the 01:33:01 query, another host at the station had already received the address `203.0.113.97`.”
8. “Between 01:33 and 01:37 UTC more than 90 MB were uploaded from the station to `203.0.113.97`.”
9. “`estacion-meteo` made that upload.”
10. “The photos were in that upload.”
11. “At 00:58 UTC, the site `gabinete` opened was `puerta.nubes.example`.”

**4. What was not seen, and what to tell.**

- Why `dentro` does not show the connection between `puente` and `fotos`, what other stretch it did not see and which fact `afuera` can never give.
- A paragraph of five to eight sentences for whoever coordinates the station: what is proved, what is not known and what you would do first. The first thing has to be possible to undo and must not delete logs.

**5. The access.**

- Line K2, corrected: with that key, `dario` has to be able to forward only to `mediciones`, TCP 8443, and run nothing. The key can be cut short, as in the file.
- Two tests with that key: one that has to work and one that has to fail.
- Why one more rule on `r1` is not enough to stop what `puente` did.
- A log you would add to be able to decide statement 4 or 9: what it keeps, for how many days, who reads it and which extra data it does **not** collect.

## What you hand in

A single text with the five parts.

## Check your work

Use “Compare your solution”, further down on this page. It is enough on its own, without an assistant: it has the times, the timeline, the eleven statements with their reason and how to decide the rest.

1. **Open it once your work is finished:** it contains the solution. If you want an assistant to review your work, do that first.
2. **Compare one part at a time.** It follows the same order as this page, and it says what each objective needs to be **“achieved”**.
3. **Find the fact in your work that shows it** and check it:
   - **A time:** find the two lines and do the subtraction again.
   - **A category:** look in `registros.txt` for the line that proves or contradicts the whole sentence. If there is none, it goes in “not enough”.
   - **Your paragraph:** mark the sentence that says what is not known.
   - **Your SSH line:** look up in the manual what each option does.
4. **If one is “not yet”,** fix that part and compare again. There is no averaging.

It is complete when **all four objectives are “achieved”** and you have checked one fact for each. You decide.

### If you want a review from your assistant

It is optional. It gives you hints, and it does not decide whether you did it or pass the stage for you. The text to copy is under “Ask your assistant for a review”. Use it once your work is finished and before you open the solution. A free one will do.

- **When it asks for your work,** paste your five parts in a single message, without personal data.
- **For each objective it answers** “achieved” or “not yet”, with a specific fact. If something is missing, it gives you a hint and not the solution. Fix it and paste your whole work again.

**It can be wrong**, even when it sounds sure: it can get a subtraction wrong, treat something that is only likely as proved or call something achieved when it is not. Do not believe it without looking:

- **If it disputes a time,** ask for the two lines and do the sum yourself.
- **If it disputes a category,** ask for the line that decides it and look it up in `registros.txt`.
- **If it says your SSH line does not work,** ask which option makes it fail and look it up in the manual.
- **If it says “achieved” for part 4,** ask for the sentence of yours that says what is not known.
- If it does not match what it said, what you checked is what counts. Show it and ask it to review its answer.
- If it makes up rules, gives you the solution or stays confused, start a new chat or go on without it.

## If you get stuck

- **You cannot find two lines for the same event.** Look in `fotos` for an address and a port that are also in F. Go back to [reading 3 of class 7](../../clases/07-donde-poner-un-sensor/lectura-3.en.md).
- **You get the photos read before the `dario` session.** Check whether you corrected only the time zone. There are minutes too.
- **You do not know whose `10.92.1.63` was.** Convert the leases to UTC. Go back to [reading 2 of class 9](../../clases/09-consultas-de-nombres/lectura-2.en.md).
- **You hesitate between “proven” and “not enough”.** Look for the word in the sentence that no line shows. Go back to [reading 1 of class 10](../../clases/10-trafico-cifrado/lectura-1.en.md).
- **The SSH line has you going round in circles.** See what each option does and does not do in [reading 3 of class 6](../../clases/06-acceso-remoto/lectura-3.en.md).
- **Twenty minutes have gone by and you are not moving forward.** Leave it and come back another day, or open “Compare your solution” and read only the part you are on.

> **Source:** the case and the logs are our own. That ECH encrypts the name of the site and only reveals which provider someone connects to, from §1 of [RFC 9849](https://www.rfc-editor.org/rfc/rfc9849.html#section-1); link only. That a model can present something false with confidence is in [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), section 2.2.
