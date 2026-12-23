---
original: 6b4438ba31d1
---
# Counting what can be reached

## Two subnets that separate nothing

Fictional case. A workshop that tunes and repairs pianos has four hosts and a router. A **subnet** is a group of hosts whose addresses share a prefix and that talk to each other without going through the router. The workshop has two:

| Subnet | Hosts |
| --- | --- |
| `mesa` (desk) | `mostrador` (counter), the computer that serves customers, and `agente`, where an AI agent that reads customers’ messages works |
| `servidores` (servers) | `agenda`, with the appointments, and `facturas` (invoices) |

The router drops everything that goes from one subnet to the other, except this (`permite` means allow):

```text
permite agente -> agenda 443
permite mostrador -> facturas 443
```

The arrow says **who opens the connection**, and the number is the destination port. Replies come back on their own: the router remembers the connection.

Someone says: “the agent can get into the calendar and nothing else. It’s the only thing we allow it.” Is that so?

## What gets counted

A host is **compromised** when someone else gets it to do what they want. That can be through malware. On an agent’s host a message may be enough: the agent reads other people’s text and sometimes obeys it.

We don’t know which host will fall or how. We can count what would be within its reach:

- **Directly:** the hosts it can open a connection to. They’re the ones in its own subnet and the ones some rule allows.
- **Through another host:** the ones that can be reached from those, and from the next ones, until no new one turns up.

Moving from one host to another is called **lateral movement**. The count assumes the worst: that each host reached can fall too. Being able to open a connection isn’t the same as taking control. Perhaps `agenda` is up to date and holds. The count says what’s at stake if it doesn’t.

## The worked case

From `agente`:

| Host | Reached? | Why |
| --- | --- | --- |
| `mostrador` | Directly | They’re in the same subnet. No rule allows it, and none is needed |
| `agenda` | Directly | The first rule allows it |
| `facturas` | Through another host | `agenda` is in its same subnet: `agente -> agenda -> facturas`. Also through `mostrador`, with the second rule |

It reaches all three. There are two subnets and a filter that drops by default, and the result is the same as with all the hosts together.

The first row is the one most often overlooked. Between two hosts in the same subnet, traffic goes through the switch, the device that joins the cables. The router doesn’t see it, so **its rules can’t stop it**. If tomorrow someone writes “forbid from `agente` to `mostrador`” on the router, nothing changes.

## Direction matters

Now the same count, from `facturas`. It gets to `agenda`, which is in its subnet. It doesn’t get to `mesa`: both rules go from `mesa` to `servidores`, and none lets a connection start the other way.

That’s why a network doesn’t have “a” reach. There’s one for each host you start from, and it helps to begin with the one that worries you most.

Separating a network into parts, with a control between them, is called **segmentation**. This is how it’s measured: **what a compromised host reaches, before and after**. The number of subnets doesn’t tell you.

Before the check, cover the table and repeat the count from `mostrador`.

> **Source:** what lateral movement is, and that splitting the network can leave whoever got in without a path to what they’re after, from “What is lateral movement?” and point 6 of [Preventing Lateral Movement](https://www.ncsc.gov.uk/guidance/preventing-lateral-movement), by the UK’s National Cyber Security Centre, [OGL v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). Changes: paraphrased. The case, the tables and the way of counting are our own.
