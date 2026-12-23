---
original: 96b3bf563a0b
---
# What is seen, what is assumed and what is not known (8 min)

When a connection is encrypted, whoever watches the network can’t read what travels. Records are still left, and something has to be written from them. The risk is writing too much.

In this class, every claim goes into one of three categories:

| Category | When | What you note down |
| --- | --- | --- |
| **Proven** | A line in a record shows it, with nothing added | The line |
| **Compatible** | A line points to it, but also allows another explanation | The line and the missing data |
| **Without evidence** | No line speaks to it | The missing data |

The names belong to this class. Elsewhere you’ll find others; what matters is not mixing up the three cases.

## Two questions to decide

1. **Is there a line that says it exactly as written?** If there is, it’s proven. If you have to fill in with “surely”, it isn’t.
2. **Would any line make you think of it, even if nobody had told you?** If there is one, it’s compatible. If the idea comes from outside the records, it’s without evidence.

The second question avoids the most common mistake: putting under “compatible” everything that nothing contradicts. That an idea **could** be true doesn’t make it a clue.

And there is a fourth case. If a line says the opposite, the claim is **refuted**, and you drop it.

## A worked case

**Fictional case.** A neon sign factory has a sensor on the router. `diseno`, one of its computers, has the address `10.11.1.6`. Four lines were left, with times in UTC:

```text
dns     D1  15:20:01  10.11.1.6 asked for tipografias.example and received 192.0.2.24
flow    F1  15:20:02 to 15:20:09  10.11.1.6:50110 -> 192.0.2.24:443  tcp    70 packets      9,100 bytes
flow    F2  15:20:02 to 15:20:09  192.0.2.24:443 -> 10.11.1.6:50110  tcp   640 packets    905,000 bytes
tls     T1  15:20:02  10.11.1.6:50110 -> 192.0.2.24:443  TLS 1.3  requested name: tipografias.example
```

A **flow** summarizes the packets of one direction: who, to whom, when and how many bytes. A **DNS** query asks which address a name has: it proves that someone asked, not that there was a connection. And T1 comes from the start of **TLS**, the protocol that encrypts the connection: before encrypting, the computer asks for the site by name.

| Claim | Category | Why |
| --- | --- | --- |
| `diseno` received about 905,000 bytes in IP packets from `192.0.2.24` | Proven | F2 says so |
| `diseno` downloaded a typeface | Compatible | T1 and F2 point to it: that name, and many more bytes coming back than going out. It could also have been a page with photos |
| The typeface had no licence | Without evidence | No line speaks about licences |
| `diseno` sent an 80 MB video to `192.0.2.24` over that connection | Refuted | F1 adds up to 9,100 bytes in all that time |

Look at the second and the third. Neither can be claimed, but they aren’t in the same position. With the second, you know what to look for: the download log of `diseno`. The third didn’t come from the records, and it shouldn’t be written down as a suspicion.

## What “proven” does not promise

Proven means that **that record shows it**. It depends on the record being complete, with the right time and unaltered. A sensor that loses packets or a program that logs things wrong also leaves tidy lines. That’s why you cite the line: whoever reads it can go and check.
