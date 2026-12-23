---
original: 905ebc2fb740
---
# When there isn’t enough to join (9 min)

Looking for who an event belongs to can end in three ways:

| Group | When | What you write |
| --- | --- | --- |
| One identity | Only one row holds at that time | That identity |
| No identity | No row does | Nothing: it stays empty |
| Doubtful | Several people used the name | The account, without choosing anyone |

All three are answers. What you can’t do is move an event from the second or third group to the first so that the result looks tidier.

## No identity

It happens if the name isn’t in the table, if the event falls outside all its periods or if the source didn’t write down who it was.

We’re still in the workshop, which is a fictional case. The account `barniz` was closed on 1 June and appears in an event on the 5th. Its last owner was Elsa. It’s tempting to write “Elsa”, and that would be making it up: the table says that on that day it was nobody’s. It stays empty, and there’s something to find out. Either the closing was written down wrong, or the account kept working after it was closed. The second is a security problem, and filling in the row would have hidden it.

## Doubtful

Elsa and Ramiro sign in to the front desk computer with the same account, `caja`. It goes in the table as **a single identity, marked as shared** (`compartida`):

| identidad | fuente | nombre | desde | hasta |
| --- | --- | --- | --- | --- |
| caja (compartida) | ingresos | caja | 2026-02-01T12:00:00Z | |

Why not two rows, one per person? Because each `caja` event would come out twice, and one fact would turn into two.

The shift rota doesn’t settle it either: it says who was supposed to be there, not who used the account. What helps is having each person identify themselves separately before using the shared account. That leaves another record, with a name of its own. If there wasn’t one, the event stays doubtful, and it’s fine to say so.

What decides isn’t how many people a name went through, but whether you can separate when each one had it. Two people had `prensa`, one after the other and with the time of the change written down: it isn’t doubtful.

It can also happen that the papers give the same name to two people at once, without it being shared. First you look for which of the papers is wrong and correct it. If there’s no way to know, the event goes to the doubtful ones, only once and with both candidates written down.

## An agent brings two names

`ayudante` is an AI agent that sorts the orders. When it acts, its log writes down two things:

```text
hora                  actor     en_nombre_de  qué pasó
2026-06-03T15:10:00Z  ayudante  P-4           cambió el pedido 91
```

It says that `ayudante` changed order 91. `actor` is who did it. `en_nombre_de` (on behalf of) leads to who asked for it: here, the number of a permission that Elsa gave the agent from 15:00 to 16:00. Each column is looked up in the table separately, with the same rules:

- **Who acted:** `ayudante`.
- **At whose request:** `elsa`, because at 15:10 `P-4` was in force.

You write: “the agent changed order 91 with a permission Elsa requested.” You don’t write “Elsa changed it”, nor “Elsa asked for that change”: the permission says what the agent could do, not each thing she wanted.

Three points to watch:

- **Whoever acted decides the group.** If the permission had already ended, the event is still the agent’s, and what stays empty is at whose request. If it was requested from `caja`, that column gets `caja (compartida)`.
- **If a source doesn’t bring the second name, you don’t copy it from another.** The order system only sees the account the agent signed in with. Its silence doesn’t mean that nobody asked.
- **An agent shouldn’t use a person’s account.** If it does, the log shows a single name for the two of them, and that account becomes shared.

## To complete

Use the rows from the previous reading, the one for `caja` and these two: `ayudante` holds in the source `agente` from 1 May, still in force; `P-4` holds in the source `agente`, from 15:00 to 16:00 on 3 June. The first row is solved. Complete the others on paper:

| Source, time on 3 June and names | Who acted | At whose request | Group and why |
| --- | --- | --- | --- |
| ingresos, 13:59:59, `prensa` | elsa | (empty) | One identity: it was still hers |
| red, 20:00:00, `10.8.3.15` | … | … | … |
| ingresos, 16:30:00, `caja` | … | … | … |
| agente, 16:00:00, `ayudante` and `P-4` | … | … | … |

You’ll be able to compare at the start of the next reading.

> **Source:** the risk of shared accounts, and having each person identify themselves before using them, from controls AC-2(9) and IA-2(5) of [SP 800-53 Rev. 5](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf); that sometimes no conclusion can be reached yet, from §3.3 of [SP 800-86](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-86.pdf). Both are by NIST, public domain in the United States. Keeping whoever requests a change apart from the account it is made with, from “Privilege changes”, in [User fields usage and examples](https://www.elastic.co/docs/reference/ecs/ecs-user-usage), by Elastic, [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0). Changes: summary in Spanish, translated here. Telling who acts (`act`) from the person on whose behalf they act (`sub`), from §4.1 of [RFC 8693](https://www.rfc-editor.org/rfc/rfc8693.html#section-4.1), link only. The workshop is made up.
