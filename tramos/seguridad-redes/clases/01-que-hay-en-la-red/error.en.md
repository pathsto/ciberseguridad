---
original: 345d4c2da00e
---
# The gliding club’s notes

Fictional case. A gliding club made the inventory of its hangar’s network. The office is on another subnet, on the other side of the router. Here is the data.

**The plan:**

| Host | Address | MAC | Owner |
| --- | --- | --- | --- |
| `hangar` | 192.168.72.10 | 02:00:00:72:00:10 | Tobías |
| `meteo` | 192.168.72.20 | 02:00:00:72:00:20 | Lía |
| `camara` | 192.168.72.31 | 02:00:00:72:00:31 | Lía |

**`sudo ss -ltunp` on `hangar` and on `meteo`**, without the queue columns:

```text
hangar
tcp   LISTEN       0.0.0.0:22        0.0.0.0:*    users:(("sshd",pid=612,fd=6))
tcp   LISTEN     127.0.0.1:3306      0.0.0.0:*    users:(("mariadbd",pid=733,fd=21))
tcp   LISTEN 192.168.72.10:445       0.0.0.0:*    users:(("smbd",pid=750,fd=29))
tcp   LISTEN             *:8000            *:*    users:(("python3",pid=801,fd=3))

meteo
udp   UNCONN       0.0.0.0:514       0.0.0.0:*    users:(("rsyslogd",pid=590,fd=5))
tcp   LISTEN       0.0.0.0:22        0.0.0.0:*    users:(("sshd",pid=604,fd=6))
```

**Tasks from the last twelve months:** the office opens the folders on `hangar` (smbd); the booking program, which runs on `hangar`, stores data in its database (mariadbd); `hangar` sends its logs to `meteo` (rsyslogd); Tobías administers both over SSH.

**Leases and neighbours**, from the router:

```text
1796339520 02:00:00:72:00:31 192.168.72.35 camara *
1796341100 02:00:00:72:00:c4 192.168.72.58 tablet *

192.168.72.10 lladdr 02:00:00:72:00:10 REACHABLE
192.168.72.20 lladdr 02:00:00:72:00:20 STALE
192.168.72.31 FAILED
192.168.72.35 lladdr 02:00:00:72:00:31 REACHABLE
192.168.72.58 lladdr 02:00:00:72:00:c4 REACHABLE
```

**TCP attempts from the office:** `hangar` 22 and 445, `succeeded!`; `hangar` 3306, `Connection refused`; `hangar` 8000, `timed out`; `meteo` 22, `succeeded!`.

Someone passes you these notes. They’re tidy and sound confident. **Three of the nine are wrong.**

For each note, decide whether it’s correct. For each one you mark as wrong, write **the evidence that refutes it** and **the smallest test** that would show it. For the correct ones, write what supports them.

> **Notes**
>
> 1. `mariadbd` waits only for programs on `hangar`. The refusal the office got agrees with that.
> 2. `camara` is on the plan. What’s out of date is its address: in the leases and among the neighbours, its MAC has .35.
> 3. The program on 8000 listens only on `hangar` itself: that’s why the attempt from the office got no answer.
> 4. 445 has a task, so it stays. Limiting who reaches it is the next step.
> 5. The 514 on `meteo` isn’t among the attempts. That doesn’t say it’s closed: TCP was tried and that service is UDP.
> 6. The host at .58 is a tablet: the router recognised the device and gave it that name in the leases.
> 7. Without `sudo`, the listing from `hangar` could have the same ports and not say which program each one belongs to.
> 8. If the router drops what goes to 8000, no other host gets there. Turning that program off adds nothing.
> 9. No task uses 8000. Before turning it off, you have to ask Tobías, because the list may have gaps.
