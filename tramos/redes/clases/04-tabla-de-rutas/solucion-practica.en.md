---
original: 4da6ac67d0e5
---
# A reference solution

The traces and the rows chosen were calculated with `rutas.py`. **The lab in part 4 was not run on a virtual machine:** what it says about Linux comes from the documentation. If your output says something else, yours counts: write it down and look for the cause.

## 1. The rule in the source

The rule: among the rows that cover the destination, the one with the longest prefix is used. In the book’s example, `171.69.10.5` falls within both rows and uses the 24-bit one; `171.69.20.5` falls only within the 16-bit one.

The loop delivers on the first match. With the 16-bit row before the 24-bit one, `171.69.10.5` would go out through the 16-bit one: it doesn’t match the rule at the end. In table 12 it doesn’t show, because there no destination falls within two rows. There are two valid fixes: go through all the rows and keep the longest of those that match, or sort them beforehand from longest to shortest and stop at the first.

In `rutas.py`, `cubren` marks and `max(..., key=lambda fila: fila[0].prefixlen)` chooses. If none was marked, it returns `None`: there is no route.

## 2. Choosing the row

| Destination | Rows that cover it | Used | Next hop |
| --- | --- | --- | --- |
| `172.16.0.77` | `/0`, `/16`, `172.16.0.0/24` | `172.16.0.0/24` | direct |
| `172.16.41.5` | `/0`, `/16`, `/22` | `172.16.40.0/22` | `10.20.0.6` |
| `172.16.42.10` | `/0`, `/16`, `/22`, `172.16.42.0/24` | `172.16.42.0/24` | `10.20.0.2` |
| `172.16.42.100` | `/0`, `/16`, `/22`, `172.16.42.0/24`, `/26` | `172.16.42.64/26` | `172.16.0.9` |
| `172.16.42.130` | `/0`, `/16`, `/22`, `172.16.42.0/24` | `172.16.42.0/24` | `10.20.0.2` |
| `172.16.44.1` | `/0`, `/16` | `172.16.0.0/16` | `10.20.0.2` |
| `172.17.0.1` | `/0` | `0.0.0.0/0` | `172.16.0.254` |
| `10.20.0.6` | `/0`, `10.20.0.4/30` | `10.20.0.4/30` | direct |

The two most confusing ones: `172.16.42.130` isn’t in the `/26`, which goes from `.64` to `.127`, and `172.16.44.1` isn’t in the `/22`, which ends at 43.

**Without `172.16.42.0/24`:** `172.16.42.10` and `172.16.42.130` change; they move to the `/22` and go out via `10.20.0.6`. `172.16.42.100` stays the same, because its row is longer. **Without the default route:** only `172.17.0.1` changes, and it’s left without a route. The others already had a longer row.

The round is different every time. If `check.sh` says “revisala” (check it again), it shows how many rows cover that address: if you marked fewer, the mistake is in the first step. If it says “no se entiende” (can’t be understood), the full prefix is missing.

## 3. Three identical silences

| | Way there | Way back | It breaks at |
| --- | --- | --- | --- |
| A | Arrives | plotter uses `/0` towards r2; r2 has no row for `192.168.10.20` | r2, on the way back |
| B | till uses `/0` towards r1; r1 has no row for `192.168.20.30` | There is no reply to send. If the way there were fixed, it would arrive | r1, on the way there |
| C | Arrives | plotter uses `/0` towards `192.168.20.254`, which doesn’t exist | plotter, on the way back |

**The capture on the plotter.** In B nothing comes in. In A and in C the request comes in, and that fact alone doesn’t tell them apart. You have to look at what the plotter does next. In A it hands the reply to `r2`, so you see it go out. In C it has no one to hand it to: it asks on its network for the physical address of `192.168.20.254` and no one answers. The reply doesn’t go out.

**The smallest repairs:**

- **A:** on r2, `ruta 192.168.10.0/24 via 10.0.0.1`.
- **B:** on r1, `ruta 192.168.20.0/24 via 10.0.0.2`.
- **C:** on the plotter, change the next hop of the default route to `192.168.20.1`.

A default route on the router that is missing the row also works. It’s broader than needed: `r2` would also send `r1` the packets for networks that don’t exist. In C, adding `192.168.10.0/24` via `192.168.20.1` on the plotter and leaving the default route as it is also works: it fixes the reply to the till, and the plotter still has no way out to other networks. What doesn’t work in A is touching the till or `r1`: both did their part correctly.

**What this doesn’t prove:** that on a real network the `ping` works afterwards. The program looks at tables, not at filters, or cables, or whether the plotter is on.

## 4. A reply that doesn’t come back

**What’s missing:** the plotter only has the row of its connected network. The way there arrives: the till uses its default route and `r1` has both networks connected. The way back doesn’t go out: no row on the plotter covers `192.168.10.20`.

| Change | From the till to the plotter | Capture on the plotter |
| --- | --- | --- |
| As it’s set up | Silence | Requests come in, no replies go out |
| With `default via 192.168.20.1` on the plotter | It replies | Requests and replies |
| Without the till’s route | An error at once: network unreachable | Nothing new |
| With forwarding on `r1` at 0 | It doesn’t reply | Nothing new |

The command that repairs it is `sudo ip -n rd4-plotter route add default via 192.168.20.1`. A `192.168.10.0/24` row via the same router is also enough.

- **The first symptom and the third aren’t the same.** Without a route on the till itself, the program gets the error and the packet doesn’t go out. It’s the easy case: the message says where to look.
- **With forwarding off**, the till still gets a reply from `192.168.10.1`. The tables are complete and `ip route` shows nothing odd.
- **A Linux detail.** Depending on the `rp_filter` setting, the plotter may discard the request as soon as it comes in, because it has no route to whoever sent it. The capture looks the same in both cases and the fix is the same.
- **The longest prefix:** `192.168.20.30` still goes by the default route, `192.168.10.1`. `192.168.20.200` moves to `192.168.10.2`, which doesn’t exist. `ip route get` shows it anyway, because it doesn’t check whether anyone is there.
- **On deleting,** `diff` shouldn’t show anything: the interfaces and the routes were inside the three namespaces. If a difference shows up, check whether it’s from something that changed on its own on the machine.

**Without a virtual machine:** the traces give the same as the table, without the timings or the messages. Three things the program can’t show: whether the error appears at once or you have to wait, the notices a router sends, and a machine that receives the request and chooses not to reply.

## 5. The plant nursery’s report

**Point by point.**

1. **Supported for that pair.** That the irrigation controller replies proves the way there and the way back between `172.20.1.15` and `172.20.2.40`. It used `r1`, `r2` and the link, so they work.
2. **It doesn’t follow.** Being in the same network doesn’t force `r1` to treat them the same. The camera, `.200`, also falls within `172.20.2.128/25`, and that row is longer.
3. **There is no evidence.** A `ping` with no reply is compatible with a camera that is on. It may be off, but no one checked.
4. **It proves nothing.** The counter computer was already sending everything to `r1` by the default route. The new row sends it to the same place, and doesn’t change what `r1` decides. That a fix doesn’t work doesn’t confirm another explanation. It’s best to remove it.

**Way there:** counter, by `/0`, to `r1`. `r1` uses `172.20.2.128/25` and looks for `172.20.1.9`, one of the routers that were removed. It breaks there.

**Way back:** the camera uses `/0` towards `172.20.2.9`, the other router that was removed. It breaks too. **There are two faults, one per trip**, and from the counter they look like one.

**The changes, in order.**

| Change | At the counter | At the camera’s interface |
| --- | --- | --- |
| None | Silence | The request doesn’t come in |
| 1. On `r1`, delete `172.20.2.128/25` | **Still silence** | Now the request comes in, if the camera is on; no reply goes out |
| 2. On the camera, the default route towards `172.20.2.1` | It replies | The request comes in and the reply goes out |

The order can be the reverse. Then, after fixing the camera, the silence goes on and the request still doesn’t come in: that change is checked on the camera, with `ip route get 172.20.1.15`. A `172.20.1.0/24` row via `172.20.2.1` on the camera is also valid, and so is a longer row on `r1`, such as `172.20.2.200/32` via `10.30.0.2`, which fixes only that camera.

Another option on `r1` is changing the next hop of the `/25` to `10.30.0.2` instead of deleting it. It works, though it leaves a row that adds nothing. Adding another `/24` row anywhere isn’t enough: it’s still shorter than the `/25`.

Step 1 is the hard one. Whoever looks only at the counter sees that “nothing changed” and undoes it. Without looking at the camera there is no way to know there was progress.

**What would change my mind.** That `ip route get 172.20.2.200`, run on `r1`, showed `10.30.0.2`: then the table I was given isn’t the one in use. Or that, before any change, the capture on the camera showed the request coming in.

**What can’t be known from the tables.** Whether the camera is on, whether it answers `ping`, whether there are filters and whether `172.20.1.9` and `172.20.2.9` are still unused. Nor whether there are other machines between `.128` and `.255` in the second shop. If there are, they can’t be reached from the first one either.

> **Source:** the rule and the book’s example, from §§3.3.4 and 3.3.5 of [Computer Networks: A Systems Approach](https://book.systemsapproach.org/internetworking/basic-ip.html), by Larry Peterson and Bruce Davie. The error when there is no route and `ip route get`, from [ip-route(8)](https://man7.org/linux/man-pages/man8/ip-route.8.html). `ip_forward` and `rp_filter`, from the [Linux kernel documentation](https://docs.kernel.org/networking/ip-sysctl.html). All of that is only linked. The rest is our own.
