---
original: 8ae3a2faf5ee
---
# From a question to a rule (8 min)

An **intrusion detection system** (IDS) compares the traffic it sees with a list of patterns and raises an alert when something matches. Each pattern is a **rule**, also called a *signature*. The program doesn’t know what is dangerous: it knows what it was asked to look for.

It reads a copy of the traffic at some point in the network. That point is called a **sensor**, and it only sees what passes there. In this class we use **Suricata**, a free and open IDS, and we give it saved files instead of a network.

## First, the question

**Fictional case.** An ice rink keeps its bookings on the server `turnos` (`10.13.2.8`). The front desk computers are in `10.13.1.0/24`. A booking gets cancelled, but not deleted: deleting it loses the history. The program accepts deletions anyway.

“Let me know if something odd happens with the bookings” can’t be turned into a rule. This can:

> Does any front desk computer ask `turnos`, over unencrypted HTTP, to delete something?

In HTTP, that’s a request with the `DELETE` method. The question already says who, to whom, with which protocol and what has to be found.

## The rule, part by part

```text
alert http 10.13.1.0/24 any -> 10.13.2.8 any (msg:"Alguien borra un turno"; flow:established,to_server; http.method; content:"DELETE"; sid:1000021; rev:1;)
```

| Part | What it says |
| --- | --- |
| `alert` | The **action**: what to do on a match. Here, raise an alert. |
| `http` | The protocol. Suricata recognizes it by what travels, not by the port number. |
| `10.13.1.0/24 any` | Where it comes from: that network, from any port. |
| `->` | The **direction**: from what is on the left to what is on the right. |
| `10.13.2.8 any` | Where it goes: that server, on any port. |
| `( … )` | The **options**, each one ending in a semicolon, the last one too. |

The options in this rule:

- `msg` is the text of the alert; this one means “Someone deletes a booking”. Someone in a hurry is going to read it: make it say what happened.
- `flow:established,to_server` sets two conditions. `established`: the TCP connection completed its opening, with its three steps (`SYN`, `SYN+ACK`, `ACK`). `to_server`: the packet goes from the client to the server.
- `http.method; content:"DELETE";` are read together. The first one chooses **where** to look, the method of the request. The second one says **what** text to look for there.
- `sid` is the number that identifies the rule. For your own rules, use the range from 1000000 to 1999999. `rev` is its version, and it goes up when you change the rule.

The order matters: `http.method` goes **before** the `content` it applies to.

> **Reference only:** [Rules Format](https://docs.suricata.io/en/suricata-7.0.10/rules/intro.html) and [Flow Keywords](https://docs.suricata.io/en/suricata-7.0.10/rules/flow-keywords.html), §8.10.2, Suricata 7.0.10 documentation. Paraphrase; the case and the rule are our own. The range for your own rules is on [sidallocation.org](https://sidallocation.org/).

## What it does with six requests

We ran the rule over six captures built for this case. This is what Suricata 7.0.10 gave:

| What the capture has | Alert? | Why |
| --- | --- | --- |
| `DELETE /turnos/31`, to port 80 | Yes | It’s the question |
| `DELETE /turnos/99`, to 8080; the reply is 404 | Yes | Any port counts, and the rule looks at the request |
| `GET /turnos/31` | No | The method is another one |
| `GET /DELETE` | No | The word is in the path, not in the method |
| `GET /ayuda`, and the response says “DELETE borra un turno” | No | The word travels towards the client, and in the body |
| `DELETE /turnos/31`, but to `10.13.2.9` | No | It’s another server |

An alert says that **a packet matched the rule**. It doesn’t say there’s an attack, nor who was sitting at that computer.
