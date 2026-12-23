---
original: 236f90f16ef0
---
# Saying it without help and closing the stage

## What the stage asks for without help

There are two parts. You do them on your own, without help, and mark them yourself:

- **A practice.** On a virtual machine of your own with no connection, you repair a network with more than one fault. Before each change you write down what you expect to happen.
- **An oral.** Out loud or in writing, you explain a capture you haven’t seen, defend a decision from your project, predict the effect of a change and check it, and answer questions from two earlier stages.

Challenges, problems with no steps and no hints, are for practice. None has been published in this stage yet, and that holds nothing back.

What counts is the path, more than the answer. “I don’t know whether it was the server or the filter; I’ll separate them by looking there” is worth more than getting it right without being able to say how.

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

You validate it yourself: nobody else has to approve it. In [`validar-proyecto.en.md`](https://github.com/pathsto/ciberseguridad/blob/main/tramos/redes/evaluacion/validar-proyecto.en.md) there’s a prompt, a text to paste into your assistant, and a short checklist to do it without one. If something stays at “not yet,” you fix it and validate again.

## Decide without help

Fictional case. In a kayak club, boats are booked on `reservas`, a server on another network. From the members’ network it wouldn’t open: there was no reply. Lena removed **all** the router’s rules and it opened. The note says: “It was the firewall. I left it with no rules and that solved it.”

Before the check, write down which part of that note is proven, which part isn’t and what you would do next. The reading doesn’t resolve it.

## To take with you

- An error message says how far the request got. What has already happened doesn’t need checking again.
- “Refused” means something answered. You still need to know who.
- A test helps you choose between two causes if you expect a different result with each.
- If the message doesn’t change, see whether the request gets further before you undo anything.
- “It works” holds for one machine, one path and one IP version. The rest has to be tested.

> **Source:** what the practice, the oral and the project ask for comes from the [stage plan](https://github.com/pathsto/ciberseguridad/blob/main/tramos/redes/tramo.json) and [the challenge guide](https://github.com/pathsto/ciberseguridad/blob/main/DESAFIOS.md), both in Spanish. The tables and the case are our own.
