---
original: ab6c7d2a3874
---

It follows the same order as the challenge: you can read one part and fix yours before going on to the next. If you use an assistant, it also helps you review what it tells you.

## 1. The times

The same event, seen from two sides:

| Event | On `dentro`, UTC | On `fotos` | Difference |
| --- | --- | --- | --- |
| 10.92.1.12:49210 opens | F1, 00:40:00 | H1, 21:36:20 | 3 h 3 min 40 s |
| 10.92.1.12:49731 opens | F5, 02:15:30 | H7, 23:11:50 | 3 h 3 min 40 s |

The closings work too: F1 with H2 and F5 with H8. Three hours come from the time zone. The other **3 minutes and 40 seconds** come from the clock, which is slow. One pair is before the reads and the other after them, and they give the same: in between, the delay did not change noticeably.

| What happened | On `fotos` | In UTC |
| --- | --- | --- |
| Connection from `puente` (H3) | 22:02:10 | 01:05:50 |
| First read (H4) | 22:03:00 | 01:06:40 |
| Last read (H5) | 22:22:20 | 01:26:00 |

**`10.92.1.63`.** 01:33:01 UTC is 22:33:01 on June 8 at the station. At that time the lease belonged to `estacion-meteo`, since 22:20 (P3). The one for `impresora` had ended at 22:05 (P2).

## 2. The timeline

| UTC, June 9 | What happened | Line |
| --- | --- | --- |
| 00:55:20 | `gabinete` opens SSH to `puente`, with the `nora` key | F2, S1 |
| 01:02:05 | Tunnel handshake with the `dario` peer | T3 |
| 01:03:12 | SSH to `puente` is opened from `10.92.9.3`, with the `dario` key | F4, S2 |
| 01:05:50 | `puente` connects to `fotos` | H3 |
| 01:06:40 | First read | H4 |
| 01:26:00 | Last read: 412 files, 88 MB | H5 |
| 01:27:50 | The connection to `fotos` is closed | H6 |
| 01:28:40 | The `nora` session is closed | F2, S3 |
| 01:29:50 | The `dario` session is closed | F4, S4 |
| 01:30:00 | `dentro` stops | G2 |
| 01:33:01 | `10.92.1.63` asks for `deposito.nubeblanca.example` | N2 |
| 01:33:05 to 01:36:40 | 91.7 MB go up to `203.0.113.97` | A2 |
| 01:41:00 | `dentro` starts watching again | G3 |

A second of difference between F4 and S2, or between F2 and S1, does not matter.

**Objective 1 is “achieved”** if the correction is 3 h 3 min 40 s and comes from two pairs, if the three times of `fotos` and the host at `10.92.1.63` match and if the eight steps the challenge asks for are in order, with their line.

## 3. The eleven statements

| | Category | Line or missing fact |
| --- | --- | --- |
| 1 | proven | S2. It can also be seen in F4 |
| 2 | not enough | Who was at that computer. S2 says which key was used |
| 3 | refuted | H4, corrected: 01:06:40. The session is from 01:03:13, S2 |
| 4 | not enough | Which forwardings each session asked for. S does not write them down |
| 5 | refuted | H3 |
| 6 | refuted | P3 |
| 7 | proven | N1 |
| 8 | proven | A2 |
| 9 | not enough | Which host opened A2: the table of changed addresses on `r1`, or `dentro` running |
| 10 | not enough | What was uploaded: the log of the program that did it or the site’s own |
| 11 | not enough | The site that was asked for in the encrypted part |

The ones most often argued over:

- **3.** If you add only three hours, the connection comes out at 01:02:10 and looks earlier than the session. With the clock’s minutes, it is later.
- **4.** Everything points there: `puente` read the photos while the session was open, and 91 MB came down through it. But what is inside is encrypted, `nora` had a session open too and a program on `puente` may have done the reading. It is very likely, and no line shows it.
- **5.** `puente` and `fotos` are on the same subnet. That `dentro` did not see it does not contradict H3.
- **9.** N2 shows that `estacion-meteo` had the address four seconds earlier. `gabinete` had it too, from 00:50:30 and for two hours (N1), `puente` may have learned it some other way and `dentro` was stopped. `afuera` sees everyone as `198.51.100.20`.
- **10.** The size is similar to that of the photos. A similar size does not say what is inside.
- **11.** A1 shows that name and ECH. It may be a provider’s outer name, with another site inside. There is no name query to help.

Other lines that show the same are fine too: H3 with the corrected time for 3, H4 or H5 for 5 and P2 for 6.

**Objective 2 is “achieved”** if the eleven match, if each proven or refuted one has a line that decides it and if each “not enough” has a fact that would decide it.

## 4. What was not seen, and what to tell

- **`dentro`** is on `r1`, and what goes from `puente` to `fotos` does not go through there: they are two hosts on the same subnet. It was also stopped from 01:30:00 to 01:41:00. That it reports zero packets lost speaks only of the time it was watching.
- **`afuera`** cannot say which host at the station opened a connection: it sees the address of `r1`.

**A paragraph,** among many possible ones:

> On Wednesday the 9th, between 01:06 and 01:26 UTC, the server `puente` read 412 photos. During that time there were two sessions open on `puente`: one with Dario’s key and another with Nora’s. We do not know which one asked for the photos, although a similar amount came down through the first. Nor do we know who was using Dario’s key. At 01:33 someone at the station uploaded 91 MB to a site on the internet, and we do not know which host it was, because the inside sensor was restarting, or what it uploaded. The first thing is to suspend Dario’s key on `puente`, which is undone by putting the line back, and to save a copy of all the logs. After that, talk to Dario and to Nora and look at `estacion-meteo` without deleting anything from it.

**Objective 3 is “achieved”** if you named the three blind spots, if your paragraph says something that is proved and something that is not known, if it accuses nobody and does not take it for granted that the photos were uploaded to the internet, and if the first thing can be undone and does not delete logs. Suspending a key, cutting an access or taking a host off the network without turning it off are fine. Turning it off is not: it loses what it has in memory.

## 5. The access

A line that meets the conditions:

```text
restrict,port-forwarding,permitopen="10.92.2.10:8443",command="/usr/bin/false" ssh-ed25519 AAAAC3...dar1o dario
```

- **It has to work,** with the `dario` key: `ssh -i dario-key -N -L 127.0.0.1:18443:10.92.2.10:8443 visitas@10.92.2.5`, and opening `https://127.0.0.1:18443`.
- **It has to fail,** with the same key: the same towards `10.92.2.11:445`. `ssh` connects all the same; the rejection shows up when you use the port. Asking for a terminal or running a command is fine too.

| Another line | What happens |
| --- | --- |
| `permitopen="10.92.2.10:8443",command="/usr/bin/false"` | It meets the conditions. Without `restrict`, forwarding is already open, and `permitopen` limits where to |
| The same line with `permitopen="mediciones:8443"` | It meets the conditions if your test uses that name too: it compares the text as it is |
| `restrict,permitopen=…,command=…` | It does not work: `restrict` closes forwarding and nobody opens it again |
| `port-forwarding,restrict,permitopen=…,command=…` | Neither does this: they are read in order, and `restrict` comes after |
| `restrict,port-forwarding,command=…` | It forwards anywhere, as it does today |
| `restrict,port-forwarding,permitopen=…` | It forwards correctly, and lets programs run on `puente` |

Something is left open: with `-R` you can ask `puente` to listen on a port. It is closed with `AllowTcpForwarding local` in the server’s configuration. You do not need it to meet the conditions.

**Why a rule on `r1` is not enough:** the connection to `fotos` is opened by `puente`, and it does not go through `r1`. What `r1` sees is SSH to `puente`, which is allowed.

**A new log,** for example:

- for 4: that `puente` writes down each forwarding that is asked for, with the key, the time and the destination. 30 days, Nora reads it. It does not collect the content or what anyone does on their computer;
- for 9: that `r1` writes down which host used each port when going out to the internet. 30 days, Nora reads it. It does not collect the sites by name or the content.

Decrypting everything or keeping every packet collects everyone’s data and is not needed for either of them.

**Objective 4 is “achieved”** if your line leaves only that forwarding and no program, if both tests use the `dario` key, if you said why a rule on `r1` is not enough and if the log answers 4 or 9, with what it keeps, for how many days, who reads it and what it does not collect. The number of days and the person are up to you.

## 6. How to go on

- **All four objectives “achieved”:** the challenge is complete. Keep your work.
- **Any “not yet”:** fix it and repeat the part it belongs to. If you had to copy the solution, close it and write it again another day, without looking.
- **If an assistant told you something else,** look up the line in `registros.txt`. What is there is what counts.

**What this does not show:** that the SSH line works on your server. It was written with the manual and with the trial run from class 6, which tested a line with the same options. This one was not run.

> **Source:** the case and the logs are our own. What `restrict`, `port-forwarding`, `permitopen` and `command` do, from [sshd(8)](https://manpages.debian.org/trixie/openssh-server/sshd.8.en.html); `AllowTcpForwarding`, from [sshd_config(5)](https://manpages.debian.org/trixie/openssh-server/sshd_config.5.en.html). Link only for both.
