---
original: 284d14e90900
---
# Saying it without help and closing the stage

## What the stage asks for without help

There are two occasions, and neither allows assistance:

- **A live practice.** On a virtual machine with no connection, you’re given a network with more than one fault. Before each change you say what you expect to happen.
- **An oral.** You explain a capture you haven’t seen, solve part of a challenge chosen at random, defend a decision from your project, predict the effect of a change and check it, and answer questions from two earlier stages.

A challenge is a problem with no steps and no hints. None has been published in this stage yet, so that part can’t be rehearsed.

What people listen for is the path, more than the answer. “I don’t know whether it was the server or the filter; I’ll separate them by looking there” is worth more than getting it right without being able to say how.

## Three sentences worth changing

| Sentence | What it’s missing | One that can be checked |
| --- | --- | --- |
| “The server refuses it” | knowing who answered | “A RST came back. In the server’s capture you can see it go out, so it was the server” |
| “It’s the firewall” | a test that would come out differently if it weren’t | “The request goes into the router and doesn’t come out. With that rule corrected, it does” |
| “It works now” | from where, and over which IP version | “It opens from the office, over IPv4 and over IPv6. From the visitors’ network it’s still closed” |

## Closing the project

The project is a small network on your virtual machine. Check that each piece is there:

| Piece | What has to be visible |
| --- | --- |
| Three networks joined by a router | Planned by you, with IPv4 and IPv6 |
| DHCP and IPv6 advertisements | A machine that has just connected gets configured on its own |
| DNS and a page over HTTPS | It opens by its name, with a certificate the client checks |
| Permission table | The yes rows and the no rows, each with its test |
| Scripts | The network can be built and deleted again |
| Report | What you decided, what you checked, what failed and what was left untested |
| Help, if any | What you asked for, what you discarded and how you checked what you accepted |

It’s reviewed by two peers who have already passed the stage and by the person who maintains the path. This class doesn’t replace any of that: it shows you where you get stuck while there’s still time to go back.

## Decide without help

Fictional case. In a kayak club, boats are booked on `reservas`, a server on another network. From the members’ network it wouldn’t open: there was no reply. Lena removed **all** the router’s rules and it opened. The note says: “It was the firewall. I left it with no rules and that solved it.”

Before the check, write down which part of that note is proven, which part isn’t and what you would do next. The reading doesn’t resolve it.

## To take with you

- An error message says how far the request got. What has already happened doesn’t need checking again.
- “Refused” means something answered. You still need to know who.
- A test helps you choose between two causes if you expect a different result with each.
- If the message doesn’t change, see whether the request gets further before you undo anything.
- “It works” holds for one machine, one path and one IP version. The rest has to be tested.

> **Source:** what the live practice, the oral and the project ask for comes from the [stage plan](https://github.com/pathsto/ciberseguridad/blob/main/tramos/redes/tramo.json) and [the challenge guide](https://github.com/pathsto/ciberseguridad/blob/main/DESAFIOS.md), both in Spanish. The tables and the case are our own.
