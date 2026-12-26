---
original: 41f2e8dbecc0
---

# Challenge 1 · Find out why two networks cannot communicate and repair the path

It covers classes 1 to 5 and can be solved with what you have seen up to class 5.

**If you did only the essential classes, there is a shorter version.** Parts 2, 3 and 4 use classes 3 and 5, to go deeper: you can skip them. Do part 1, the one about the two frames. Validate with “essential”.

You get the plan of two networks, their tables and what each test showed. You look for all the faults, write how they are repaired and predict what will be seen after each fix. You validate it with an agent or with the page for comparison. You do not have to wait for anyone.

- **Allowed help: documentation.** Classes 1 to 5, the command manuals and a calculator are fine. The assistant only comes in to validate.
- **Where to do it.** On paper or in a text file. Everything you need is on this page: there is nothing to install, no terminal to open and no account to have.
- **How long it takes.** Between an hour and an hour and a half. This is an estimate: we have not measured it yet. You can stop between one part and the next, and there is no limit on attempts.
- **It does not block anything.** You can go on to class 6 or to another stage even if you have not finished it.

## The case

Fictional case. **The tables and the outputs are prepared: we wrote them for the case and they do not come from a network we set up.** A map library scans maps on `mesa` and stores them on two machines in the storeroom: `indice` and `planos`. `planos` is new. Ever since it was installed, `mesa` cannot reach it.

```text
   sala                 link A                link B                deposito
10.94.4.0/23         172.29.6.0/30         172.29.6.4/30          10.94.64.0/20

mesa ----------- r1 --------------- r2 --------------- r3 ----------- indice
10.94.5.37     .4.1  .6.1       .6.2  .6.5         .6.6  .64.1  |     10.94.66.12
                                                                +---- planos
                                                                      10.94.74.18
```

- The plan is right: the prefixes and addresses above are the ones that have to be there in the end.
- Link B accepts packets of up to 1452 bytes, and that cannot be changed. All the others have an MTU of 1500.
- All three routers forward. `r1` is also the way out to the internet for both networks, and that works today.
- The routers have ICMP *Redirect* notices turned off. They were not covered in the classes and do not affect the case.

### The tables

```text
r1:      10.94.4.0/23    connected, sala
         172.29.6.0/30   connected, link A
         10.94.64.0/20   via 172.29.6.2
         default         via the way out to the internet

r2:      172.29.6.0/30   connected, link A
         172.29.6.4/30   connected, link B
         10.94.4.0/23    via 172.29.6.1
         10.94.64.0/21   via 172.29.6.6
         default         via 172.29.6.1

r3:      10.94.64.0/20   connected, deposito
         172.29.6.4/30   connected, link B
         default         via 172.29.6.5

mesa:    10.94.4.0/23    connected        default  via 10.94.4.1
indice:  10.94.64.0/20   connected        default  via 10.94.64.1
planos:  10.94.0.0/16    connected        default  via 10.94.64.1
```

`r2` also has a filter with a single rule. It looks only at what `r2` itself **creates**, not at what it forwards:

```text
drop ICMP type 3 (all codes)
```

### The tests

Only the `ping` lines that matter are shown.

```text
1  mesa$   ping -c 1 10.94.66.12
           64 bytes from 10.94.66.12: icmp_seq=1 ttl=61

2  mesa$   ping -c 1 10.94.74.18
           From 172.29.6.2 icmp_seq=1 Time to live exceeded

3  planos$ ping -c 1 10.94.66.12
           64 bytes from 10.94.66.12: icmp_seq=1 ttl=64

4  planos$ ping -c 1 10.94.5.37
           From 10.94.74.18 icmp_seq=1 Destination Host Unreachable

5  mesa$   ping -c 1 -M do -s 1424 10.94.66.12
           1432 bytes from 10.94.66.12: icmp_seq=1 ttl=61

6  mesa$   ping -c 1 -M do -s 1425 10.94.66.12
           (no reply and no notice)
```

**7.** During test 4, a capture on `planos` showed the same line three times and nothing else:

```text
ARP, Request who-has 10.94.5.37 tell 10.94.74.18
```

**8.** Copying a 6 MB map from `mesa` to `indice`: the connection opens and the copy makes no progress. It always hangs.

**9.** During test 2, a capture on the interface of `r1` that faces link A saved many frames. These are two in a row, from their first byte up to where the IPv4 header ends:

```text
frame 1   0000 5e00 5372 0000 5e00 5371 0800 4500 0054
          6b1e 4000 3f01 6c98 0a5e 0525 0a5e 4a12

frame 2   0000 5e00 5371 0000 5e00 5372 0800 4500 0054
          6b1e 4000 3e01 6d98 0a5e 0525 0a5e 4a12
```

On link A, `r1` is `00:00:5e:00:53:71` and `r2` is `00:00:5e:00:53:72`. Two IPv4 fields that class 1 did not ask for: the **identification** is in bytes 4 and 5 of the IP header and does not change while the packet travels; the **TTL** is in byte 8.

### What they say at the map library

> “`mesa` can't reach `planos`, and `planos` says `mesa` isn't there. Both of them are badly plugged in. With `indice` everything is perfect.”

## What you have to do

There is **more than one fault**. A fix may change nothing of what is seen on `mesa` and still be right.

1. **The two frames.** For each one: from which machine to which machine the frame goes, which source and destination IP it carries, how long the IP packet is and what its TTL is. Then, what the two show together.
2. **The faults.** For each one: which machine it is on, which line or fact causes it, what happens to the packet because of it and which test tells you. Then answer the map library's statement with two tests from the list.
3. **The repair.** One change per fault: on which machine, what was there and what is there now.
4. **The prediction.** Choose the order in which you make the changes. After **each one**, and before the next, write what `mesa` will show with these two tests, and why:
   - `ping -c 1 10.94.74.18`
   - `ping -c 1 -M do -s 1425 10.94.74.18`

## What you have to achieve

1. **I read the frames:** the facts of both are right and the conclusion comes from them.
2. **I locate all the faults,** each with the fact that causes it and the test that shows it.
3. **My repair is enough and breaks nothing.** With all the changes made:
   - any address in `sala` can communicate with any address in `deposito`, in both directions, and not only `mesa` with `planos`;
   - when a packet does not fit in link B, whoever sent it finds out;
   - what works today goes on working.
4. **My prediction follows the path:** it is right about what is seen after each change, and the reason says how far the packet or its reply gets.

## What you hand in

A single text with the four parts. You do not need to write exact commands: “on this machine, this route changes from this to this” is enough.

## Validate your work

### With an agent

1. Open [`validador.en.md`](validador.en.md) and copy the whole text. On GitHub, use the *Copy raw file* button. If the copy starts with a line that says `original`, you can leave it. **Do this once your work is finished.**
2. Paste it into the assistant you use. Fill in the line “Version I did” near the top. A free one will do. When it asks for your work, paste yours, without personal data.
3. For each objective it answers **“achieved”** or **“not yet”** (or **“not applicable”**, if you did the essential version), with a specific fact. If something is missing, it gives you a hint and not the solution. Fix it and paste the four parts again.

**The agent can be wrong**, even when it sounds sure: it can get a prefix calculation wrong, skip a machine on the path or approve too much. Do not believe it without looking:

- Ask it for the path, machine by machine, with the row each one uses. Do that when it says “achieved” too.
- You check **a row** with the tables on this page: work out the first and last address of the prefix and see whether the destination is inside.
- You check **a size** by adding up the headers.
- If it does not match what the agent said, what you checked is what counts. Show it and ask it to review its answer.
- If it makes up rules, gives you the solution or stays confused, start a new chat or validate without an agent.

### Without an agent

Use [`comparar.en.md`](comparar.en.md). It has the two frames read, the faults, several repairs that work and others that do not, and what is seen after each change in any order. It is enough to complete the challenge. It contains the solution, so open it once your work is finished.

### On your virtual machine, if you like

This is optional. The class 4 lab sets up separate networks inside a virtual machine, and with those same commands you can build this plan and see each test. You do not need it to complete the challenge.

## When it is complete

You decide. It is complete when **all four objectives are “achieved”** and you have checked one fact for each. There is no averaging: if one is “not yet”, fix it and validate again. In the essential version, whatever is “not applicable” does not count.

## If you get stuck

- **You do not know where to cut the frames.** The destination Ethernet address comes first. Go back to [reading 1](../../clases/01-de-un-pedido-a-los-bytes/lectura-1.en.md) and [reading 2 of class 1](../../clases/01-de-un-pedido-a-los-bytes/lectura-2.en.md).
- **All the tables look right to you.** Take a single destination and, machine by machine, mark which rows include it, with the first and last address of each one. Go back to [reading 2 of class 4](../../clases/04-tabla-de-rutas/lectura-2.en.md).
- **You do not understand why `planos` asks for `mesa` with ARP.** Look at which addresses it believes are on its own network. Go back to [reading 2 of class 2](../../clases/02-direcciones-ip-y-prefijos/lectura-2.en.md).
- **Small packets get through and large ones do not.** Ask yourself which machine should have sent a notice. Go back to [reading 3 of class 5](../../clases/05-icmp-ttl-y-mtu/lectura-3.en.md).
- **Your prediction says “now it works” after the first change.** Follow the reply too, from the other end.
- **Twenty minutes have gone by and you are not moving forward.** Leave it and come back another day, or open `comparar.en.md` and read only the part you are on.

> **Source:** the case, the tables and the outputs are our own. The ICMP notices and who they go to, from [RFC 792](https://www.rfc-editor.org/rfc/rfc792.html); the identification and the TTL, from §3.1 of [RFC 791](https://www.rfc-editor.org/rfc/rfc791.html); the *Redirect* notices and how to turn them off on Linux, from `send_redirects` in the [kernel documentation](https://docs.kernel.org/networking/ip-sysctl.html). That a model can present something false with confidence is in [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), section 2.2. All of it is linked only.
