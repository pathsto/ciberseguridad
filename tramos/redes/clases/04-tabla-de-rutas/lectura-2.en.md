---
original: 655d1d21d79a
---
# Each machine decides a single stretch

## The path isn’t written anywhere

Back to the print shop, now with all its machines and no extra rows. It’s an example put together for the class.

```text
caja ---------- r1 ---------- r2 ---------- plotter
192.168.10.20   .10.1         10.0.0.2      192.168.20.30
                10.0.0.1      .20.1
```

The till (`caja`) sends a packet to `192.168.20.30`. No table says “till, r1, r2, plotter.” Each machine looks at **the destination**, chooses a row from **its own** table and passes the packet to the next one:

| Machine | Row it uses | Hands the packet to |
| --- | --- | --- |
| till | `0.0.0.0/0` via `192.168.10.1` | r1 |
| r1 | `192.168.20.0/24` via `10.0.0.2` | r2 |
| r2 | `192.168.20.0/24`, connected | plotter |

The till doesn’t know that `r2` exists. Knowing one neighbor is enough. That’s why the next hop has to be an address in a network the machine is **already connected** to: the till can’t use `10.0.0.2`, because it has no way to deliver a frame to it.

## A machine with two interfaces isn’t a router yet

Having two connected networks isn’t enough. An ordinary machine that receives a packet that isn’t for it discards it. A router **forwards** it. On Linux this is a kernel setting, and it’s off by default:

```sh
sysctl net.ipv4.ip_forward
```

With 0, it doesn’t forward; with 1, it does. Two faults that look alike from outside have to be told apart:

- `r1` **is missing a row** for that destination;
- `r1` has the row, but **forwarding is off**.

In both cases the packet enters `r1` and doesn’t come out. In the second, the table is perfect: looking at it a thousand times won’t show the problem. And in both, `r1` may still answer a `ping` addressed to **its own** address, because it doesn’t have to forward anything for that.

With IPv6 the longest-prefix rule is the same, but the table is a different one (`ip -6 route`) and so is the setting: `net.ipv6.conf.all.forwarding`. A router that forwards IPv4 may not forward IPv6.

## Asking the kernel

Two commands for looking without changing anything:

- `ip route` shows the whole table.
- `ip route get 192.168.20.200` shows which route **this** machine would use for that destination.

The second is useful for checking a prediction: first you choose the row by hand and then you compare. It doesn’t send any packet. Nor does it know what the next machine is going to do, or whether it’s on.

## To complete: the old link

Fictional case. Before it had the link between `r1` and `r2`, the print shop used an old router, `192.168.10.2`, connected to the counter network. A row was left behind in `r1`:

| Table of r1 | Next hop |
| --- | --- |
| `192.168.10.0/24` | connected |
| `10.0.0.0/30` | connected |
| `192.168.20.0/24` | `10.0.0.2` |
| `192.168.20.128/25` | `192.168.10.2` |

The old router was unplugged on Monday. The plotter is `192.168.20.30`. There is also a paper cutter at `192.168.20.150`. Complete the last column:

| From the till to | r1 uses | What happens, and why |
| --- | --- | --- |
| `192.168.20.30` | `192.168.20.0/24` | It reaches r2, because… |
| `192.168.20.150` | … | … |
| `192.168.20.127` | … | … |

Someone suggests adding a second `192.168.20.0/24` row to `r1` “as reinforcement.” Would it change anything for the paper cutter? Think it through with the two steps from the previous block: mark, then choose.

> **Source:** hop-by-hop forwarding and the default router, from §3.3.4 of [Computer Networks: A Systems Approach](https://book.systemsapproach.org/internetworking/basic-ip.html), by Larry Peterson and Bruce Davie. `ip_forward` and `conf/all/forwarding`, from the [Linux kernel documentation](https://docs.kernel.org/networking/ip-sysctl.html). `ip route get`, from [ip-route(8)](https://man7.org/linux/man-pages/man8/ip-route.8.html). All of that is only linked. The case and the tables are our own.
