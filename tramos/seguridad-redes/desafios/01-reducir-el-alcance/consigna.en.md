---
original: 7604d553a499
---

A small factory has a host where an AI agent works, and from there you can reach almost everything. You find out what is on the network, count how far you can get today and build a plan that reaches less and keeps every task working.

<!-- con-niveles
**If you did only the essential classes, there is a shorter version.** Part 2, the one about the advertisement, uses class 3, to go deeper: you can skip it. Do the other four. All four objectives count, and objective 1, without the advertisement.
-->

- **What you download.** A single text file, `salidas.txt`: what the servers, the router and a capture showed. Further down, “The output” says what each section has and translates its notes, which are in Spanish. It contains no results: you can open it from the start.
- **Help allowed: documentation.** The class readings and the [nft(8)](https://manpages.debian.org/trixie/nftables/nft.8.en.html) manual are fine. The assistant is optional and only comes in once you have finished.
- **Where to do it.** On paper or in a text file, by reading saved output. You do not need a virtual machine.
- **At your own pace.** You can stop at the end of any part and there is no limit on attempts.

## The case

Fictional case. A factory knits scarves. A router, `r1`, joins three subnets and the way out to the internet. Today is Thursday, May 13, 2027. The names are in Spanish. This is what the network plan says:

| Subnet | Host | IPv4 | What it is for |
| --- | --- | --- | --- |
| `oficina` (office) | `ventas` (sales) | 10.91.10.11 | Entering orders |
| `oficina` | `diseno` (design) | 10.91.10.12 | Making the drawings |
| `oficina` | `agente` (agent) | 10.91.10.13 | An AI agent reads messages from customers and proposes quotes |
| `oficina` | `admin` | 10.91.10.14 | Administering the servers |
| `taller` (workshop) | `telar` (loom) | 10.91.20.21 | Running the loom |
| `servidores` (servers) | `pedidos` (orders) | 10.91.30.31 | The orders |
| `servidores` | `dibujos` (drawings) | 10.91.30.32 | The drawings |
| `servidores` | `copias` (backups) | 10.91.30.33 | The backups |

They all have an IPv6 address with the same ending too: `ventas` is `2001:db8:91:10::11` and `copias`, `2001:db8:91:30::33`. Programs use either one.

**What has to keep working.** These are all the connections needed between the hosts:

| Task | From | To | Port | What for | Owner |
| --- | --- | --- | --- | --- | --- |
| T1 | `ventas` | `pedidos` | TCP 443 | Entering orders | Lidia |
| T2 | `agente` | `pedidos` | TCP 443 | Reading orders and proposing quotes | Lidia |
| T3 | `diseno` | `dibujos` | TCP 445 | Saving drawings | Omar |
| T4 | `telar` | `dibujos` | TCP 445 | Downloading the drawing for each batch | Rosa |
| T5 | `pedidos` | `dibujos` | TCP 8443 | Showing the thumbnail next to the order | Omar |
| T6 | `admin` | `pedidos`, `dibujos` and `copias` | TCP 22 | Administering | Iris |
| T7 | `copias` with `pedidos` and with `dibujos` | | TCP 22 | The nightly backup. **Either end can open it** | Iris |

**What `agente` needs from the internet:**

| Task | Destination | Port | When |
| --- | --- | --- | --- |
| I1 | `correo.bufandas.example` | 443 | All the time: reading and answering messages |
| I2 | `api.mirlo.example` | 443 | All the time: querying the model |
| I3 | `cotizar.lanas.example` | 8443 | Monday to Saturday: the price of wool |
| I4 | `actualiza.equipos.example` | 443 | Every day: updates |
| I5 | `tarifas.fletes.example` | 443 | On the 1st of each month: the cost of shipping |

`r1` has a proxy on TCP 3128, which accepts or rejects each request by name and port, and a name server (DNS) on port 53, which looks outside for what it does not know. Reaching those two services on `r1` is already allowed from every subnet. Today the proxy accepts everything, and `agente` has it configured, but nothing forces it to use it.

## The output

[`salidas.txt`](salidas.txt) (outputs) has five sections, with an identifier on each line so that you can cite it. The notes are in Spanish:

- **A:** what each server is listening on.
- **B:** the DHCP leases of the `oficina` subnet. The columns are address, MAC, the name it gave (`ninguno` means none) and when the lease was given.
- **C:** a short capture taken on `ventas`. `anuncio de router` is a router advertisement; `prefijo`, its prefix; `todos`, everyone. The MAC of the frame is in square brackets. The MAC of `r1` on this subnet ends in `53:01`.
- **D:** today’s filter on `r1`, for what crosses from one subnet to another or to the internet. The policy is `drop`. The counters started at zero on May 3, and the last number is the packets. The comment on D3 says “the agent does not touch the backups”.
- **E:** what went out from `agente` to the internet in a week, May 3 to 9: how (`proxy`, or `directo` if it did not go through it), destination, times, days, bytes uploaded (`subidos`) and downloaded (`bajados`).

## How reach is counted

It is the count from class 2, the worst case:

- Hosts in the same zone can reach each other: that traffic does not go through `r1`.
- Between zones, only what a rule allows gets through, in the direction it allows it.
- Whoever reaches a service on a host can take it over and go on from there.

`r1` does not count as a reached host.

## What to do

**1. What is there.** With sections A, B and C:

- the host that is not on the plan, with two lines from different sections that show it, and what you would do with it today;
- the two services that can be reached from another host and that no task uses, with their line, and what you would do with each one;
- a service that no task names either and that cannot be reached from another host, and how you can tell.

**2. The advertisement.** In section C there is a router advertisement that should not be there:

- what is proved, with the line numbers, and what is not;
- two explanations that are still standing and the fact that would separate them;
- one measure so that it does not happen again, and what it leaves uncovered;
- why it matters for part 5: what happens with the proxy if `agente` believes that advertisement.

**3. How far you can get today.** Starting from `agente`, with the filter in section D:

- for each of the other seven hosts on the plan: directly, through another one or not reachable, and why;
- rule D3 says “the agent does not touch the backups” and its counter is at zero. Write a new connection from `agente` to `copias` that gets through all the same, and which rule accepts it.

**4. The plan.** Divide the eight hosts into zones, each on its own subnet of `r1`, and write the rules between zones. What is not written does not get through. It has to meet this:

- every task, from T1 to T7, keeps working;
- from `agente` you can reach only `pedidos`, over TCP 443, and through it, only `dibujos`;
- each rule lets through only what some task needs. If it names a zone, it applies to all its hosts;
- each rule has a reason, an owner and a review date, one year away at most.

Write the rules whichever way suits you: a table (from, to, port), `allow ventas -> pedidos 443` or nftables. If you use names, the rule applies to IPv4 and to IPv6. If you use addresses, write both. What stays inside a zone needs no rule. The other hosts’ way out to the internet stays as it is today and you do not have to write it.

Then hand in the count from `agente` with your plan and four tests: two connections that have to get through and two that have to fail, one of these over IPv6.

**5. The way out for `agente`.** From today it goes out to the internet only through the proxy, with a list:

- the list: name and port of each allowed destination, with its task. And which name server it can use;
- for each line of section E that is left out, what it shows and what it does not;
- what happens with these four new requests and who stops them, the proxy or the filter on `r1`:
  - a) to the proxy: `cotizar.lanas.example:443`
  - b) to the proxy: `tarifas.fletes.example:443`
  - c) to the proxy: `correo.bufandas.example.subidas.example:443`
  - d) direct: UDP 203.0.113.53:53
- one way a piece of the factory’s data could still get out with your list in place, what the proxy would see, and a limit that changes what that host or its account **can** do. Asking the agent to be careful does not count.

## What you hand in

A single text with the five parts.<!-- con-niveles  In the essential version, without part 2.-->

## Check your work

Use “Compare your solution”, further down on this page. It is enough on its own, without an assistant: it has a solution, other plans that work, the ones that do not and how to decide.

1. **Open it once your work is finished:** it contains the solution. If you want an assistant to review your work, do that first.
2. **Compare one part at a time.** It follows the same order as this page, and it says what each objective needs to be **“achieved”**.
3. **Find the fact in your work that shows it** and check it:
   - **A finding:** its line is in `salidas.txt` and says that.
   - **A task:** follow it in your plan with your finger. Are both ends in the same zone, or is there a rule in that direction and with that port?
   - **A reached host:** write the path from `agente`, step by step, and what allows each step.
4. **If one is “not yet”,** fix that part and compare again. There is no averaging.

It is complete when **all four objectives are “achieved”** and you have checked one fact for each.<!-- con-niveles  In the essential version, objective 1 counts without part 2.--> You decide.

### If you want a review from your assistant

It is optional. It gives you hints, and it does not decide whether you did it or pass the stage for you. The text to copy is under “Ask your assistant for a review”. Use it once your work is finished and before you open the solution. A free one will do.

<!-- con-niveles
- **Fill in the line “Version I did”,** near the top of the text, with “essential” or “full”.
-->
- **When it asks for your work,** paste your five parts<!-- con-niveles , or the four of the essential version,--> in a single message, without personal data.
- **For each objective it answers** “achieved” or “not yet”<!-- con-niveles  (or “not applicable”, if you did the essential version)-->, with a specific fact. If something is missing, it gives you a hint and not the solution. Fix it and paste your whole work again.

**It can be wrong**, even when it sounds sure: it can skip a rule, miscount a path or call something achieved when it is not. Do not believe it without looking:

- **If it says your plan stops a task,** ask which one and follow it yourself, as in step 3 above.
- **If it says one host too many can be reached,** ask for the path, step by step, and look in your plan for what allows each step.
- **If it says “achieved” for the plan,** ask for the count from `agente` and compare it with yours.
- **If it disputes a line of the output,** look it up in `salidas.txt`.
- If it does not match what it said, what you checked is what counts. Show it and ask it to review its answer.
- If it makes up rules, gives you the solution or stays confused, start a new chat or go on without it.

### On your own network, if you like

It is optional. If you have the virtual machine from the Data networks stage, you can build your plan there and run your four tests. You do not need it to complete the challenge. Only on hosts of your own.

## If you get stuck

- **You do not know whether a service can be reached from outside.** Look at which address it listens on. Go back to [reading 1 of class 1](../../clases/01-que-hay-en-la-red/lectura-1.en.md).
- **All you can say about the advertisement is “it is an attack”.** Go back to [reading 2 of class 3](../../clases/03-contradicciones/lectura-2.en.md).
- **You do not see why D3 is not enough.** Read what conditions it sets, one by one, and think which packet does not meet them. Go back to [reading 3 of class 4](../../clases/04-revisar-un-filtro/lectura-3.en.md).
- **You can still reach `copias` from `agente`.** Look at who opens the backup connection. Go back to [reading 2 of class 2](../../clases/02-separar-la-red/lectura-2.en.md).
- **You do not know what to leave off the list.** Start from the tasks and not from the logs. Go back to [reading 2 of class 5](../../clases/05-limitar-lo-que-sale/lectura-2.en.md).
- **Twenty minutes have gone by and you are not moving forward.** Leave it and come back another day, or open “Compare your solution” and read only the part you are on.

> **Source:** the case, the output and the tables are our own. That a router advertisement can come from a misconfigured host or from someone with bad intentions, from §§2.2 and 2.3 of [RFC 6104](https://www.rfc-editor.org/rfc/rfc6104.html); link only. That a model can present something false with confidence is in [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), section 2.2.
