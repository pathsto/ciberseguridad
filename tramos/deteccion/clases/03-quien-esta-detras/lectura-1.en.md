---
original: 61d0a42ac535
---
# A name holds in one source and between two dates (8 min)

**Fictional case.** Elsa and Ramiro work in a bookbinding workshop. On 3 June, three systems wrote something down:

```text
fuente    hora                  nombre     qué pasó
ingresos  2026-06-03T14:20:00Z  prensa     entró a pc-corte
pedidos   2026-06-03T14:22:10Z  ramiro.s   cambió el pedido 88
red       2026-06-03T14:25:00Z  10.8.3.15  se conectó con el servidor
```

The columns are source (`fuente`), time (`hora`), name (`nombre`) and what happened. In the sign-ins (`ingresos`), `prensa` signed in to `pc-corte`; in the orders (`pedidos`), `ramiro.s` changed order 88; on the network (`red`), `10.8.3.15` connected to the server.

Is it the same person? The names aren’t enough to know: each system names people in its own way. You have to go to the papers that say who was given each name, and since when.

## The identity table

An **identity** is someone or something you can recognize in more than one log: a person, a service, an AI agent or a machine. The table `identidades` keeps which name each one had, in which source and between which times:

| identidad | fuente | nombre | desde | hasta |
| --- | --- | --- | --- | --- |
| elsa | ingresos | prensa | 2026-02-01T12:00:00Z | 2026-06-03T14:00:00Z |
| ramiro | ingresos | prensa | 2026-06-03T14:00:00Z | |
| ramiro | pedidos | ramiro.s | 2026-04-10T12:00:00Z | |
| pc-corte | red | 10.8.3.15 | 2026-06-03T11:00:00Z | 2026-06-03T20:00:00Z |

`desde` is the start and `hasta`, the end. You read it with four rules:

1. **A name holds within its source.** `prensa` in the sign-ins says nothing about an account called `prensa` in the orders.
2. **`desde` is included and `hasta` is not.** At exactly 14:00:00, `prensa` is already Ramiro’s. If both ends were included, that second would have two owners.
3. **An empty `hasta` means it is still in force.** It isn’t a lost piece of data.
4. **All times are in UTC and written the same way.** If a paper is in local time, you convert it first.

## The case, solved

1. **`prensa`, in the sign-ins, at 14:20.** There are two rows with that name. Elsa’s ends at 14:00, so the second one holds: Ramiro. At 13:59 it would have been Elsa.
2. **`ramiro.s`, in the orders.** There is only one row, in force: Ramiro.
3. **`10.8.3.15`, on the network.** The address belonged to `pc-corte`. It’s a machine, not a person.

Two events are joined by the same identity. The third gets as far as the machine and stops there. It’s tempting to go on: Ramiro had signed in to `pc-corte` five minutes earlier. But that connection may have been made by a program or by another person. Two things happening close together is another kind of join, by time, with its own mistakes.

## What a row states

It states **who had been given that name**, not who was at the keyboard. Elsa may have lent her password, or left a session open from before the change. That’s why you write “the account Ramiro had changed order 88.”

Something similar happens with an address. The server that lends them (DHCP) can log which address it gave, to which network card and at what time. That helps you know which machine was using it. It isn’t infallible: someone inside the network can falsify their address or their card’s.

Using an account name again for another person brings these problems. NIST, the United States standards institute, asks organizations to prevent it for a period each one sets. Once it has happened, the dates are the only thing that separates one person from the other.

Before the check, cover the table and say the four rules from memory.

> **Source:** what a DHCP server logs and its limit, from “DHCP Servers”, §6.4.2.1 of [SP 800-86](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-86.pdf); not reusing a name for a period, from control IA-4 of [SP 800-53 Rev. 5](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf). Both are by NIST, public domain in the United States. That each system identifies people in its own way, from [User fields usage and examples](https://www.elastic.co/docs/reference/ecs/ecs-user-usage), by Elastic, [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0). Changes: summary in Spanish, translated here. The workshop and its data are made up.
