---
original: 53491bef288d
---
# A reference solution

The output is the one saved in the practice. In your realm the passwords, the dates and the sizes change.

## 1. The realm

The two lines with `7088`, one for UDP and one for TCP, have `127.0.0.1` in front. If they said `0.0.0.0`, it would listen on every address the machine has. `kdc_listen` and `kdc_tcp_listen` decide it, in `trabajo/kdc.conf`.

The list of principals has some you didn’t create: `krbtgt/MAREAS.EXAMPLE` is the KDC itself, which initial tickets are requested for, and `K/M` stores the master key that encrypts the database.

**What this doesn’t prove:** that the realm is safe for real use. The passwords are written in a file and the KDC shares the machine with the services.

## 2. The reading

1. On what the other machine’s operating system asserts, on network addresses, on every machine being in a physically secure place. Nor does it assume that nobody reads or changes what travels.
2. A ticket for the service and a session key.
3. The service’s.
4. The session key, to build an authenticator with the time.
5. The start. If the program doesn’t encrypt or protect what follows, nothing ensures that later messages come from the same person.

## 3 and 4. The sequence

| | Who | To whom | What | Does it go through the KDC? |
| --- | --- | --- | --- | --- |
| 1 | Celia | KDC | Asks for the initial ticket. The KDC asks her for proof, and she sends the time encrypted with her key (`AS_REQ`) | Yes |
| 2 | KDC | Celia | Initial ticket and a session key | Yes |
| 3 | Celia | KDC | Shows the initial ticket and asks for one for `planillas` (`TGS_REQ`) | Yes |
| 4 | KDC | Celia | `planillas` ticket and another session key | Yes |
| 5 | Celia | `planillas` | Ticket and authenticator | **No** |
| 6 | `planillas` | Celia | She gets in or she doesn’t | **No** |

- After `kvno`, `klist` shows two lines, without asking for the password, and both expire at the same time.
- `servicio.py` reads the request, the keytab, the list and the configuration. None of them has Celia’s password. The log has the same lines before and after.
- The second time, the same request is refused: `Request is a replay`. The authenticator carries a time, and the service keeps the ones it has already seen.
- With the KDC off, `planillas` lets her in; the request for `boyas` can’t be built, because the ticket is missing, and `kinit` can’t work either: `Cannot contact any KDC`.

**What this doesn’t prove:** that nobody else can use Celia’s tickets. Whoever copies the file `trabajo/tickets/celia` gets in just the same.

## 5 and 6. What is cut and what goes on

| Line of `respuestas.txt` | What happens | Who decides and what they look at |
| --- | --- | --- |
| `baja-kinit-nuevo` | **corta** | The KDC looks at the account: `Client's credentials have been revoked` |
| `baja-planillas-con-el-ticket-que-tenia` | **sigue** | `planillas` looks at the ticket. It knows nothing about the removal |
| `baja-boyas-con-el-ticket-inicial` | **sigue** | MIT’s KDC looks at the initial ticket, not at the mark on the person. It issues a new one |
| `vencido-kinit-nuevo` | **corta** | The KDC, because of the account |
| `vencido-planillas` | **corta** | The ticket expired |
| `vencido-boyas` | **corta** | The `boyas` one expired at the same time as the initial one |
| `lista-planillas-celia` | **corta** | `planillas` looks at its list. It checks that it’s her and doesn’t let her through |
| `lista-boyas-celia` | **sigue** | `boyas` has another list |
| `clave-con-la-vieja-celia` | **sigue** | The keytab still has the version her ticket was encrypted with |
| `clave-sin-la-vieja-celia` | **corta** | There’s no key left that opens that ticket |
| `clave-sin-la-vieja-omar` | **corta** | The same, although nobody removed his access |

**In one sentence:** `-allow_tix` cuts new initial tickets at once. What had already been issued, and what is requested with it, lasts until the initial ticket expires.

The most tempting case is the third. The documentation says the option forbids issuing tickets **for** that principal, and it seems to reach any request of theirs. In a service request, the ticket is for `boyas`: if `boyas` had the mark, it would be refused.

In the log, getting in with the `planillas` ticket leaves nothing, because it didn’t go through the KDC. The `boyas` one leaves a `TGS_REQ … ISSUE` **after** the removal. The new `kinit` leaves `CLIENT LOCKED OUT`.

Omar gets in again with `kinit omar`, which replaces his tickets, and by asking again. `kvno` alone isn’t enough: it reuses the stored ticket.

**What this doesn’t prove:** that another KDC answers the same, or that a program that checks only when opening cuts a session when the ticket expires. Nor did you see the service refuse an expired ticket: Celia’s program never sent it. The receiving side is more patient, because of the clock tolerance. In the saved run, a request built a few seconds before expiry got in even though the service read it four seconds after the time.

## 7. Active Directory

| In the lab | In Active Directory |
| --- | --- |
| The realm `MAREAS.EXAMPLE` | Domain |
| The KDC | Domain controller: the KDC runs on each one |
| The database in `trabajo/kdc/` | AD DS database |
| `planillas/faro.example` | SPN |
| `krbtgt/MAREAS.EXAMPLE` | TGT |
| `-allow_tix celia` | Disabled account |

The missing piece is the **directory**, which in Active Directory is the same database and also stores the groups. In the lab, each service has its `permitidos.txt`: that works for two, and with forty services it would be the problem of the copies again.

The line you wouldn’t carry over without testing is `baja-boyas-con-el-ticket-inicial`. An Active Directory KDC with the option turned on looks at the account again if the initial ticket is past a certain age. The other two don’t depend on that: the new `kinit` goes through the account, and `planillas` decides without asking.

## 8. The stained-glass workshop

1. **Wrong.** At 11:41 the KDC refused an initial ticket for `raul` with `CLIENT LOCKED OUT` (D): the change was in place. The 12:10 one (E) is a `TGS_REQ`, requested with the initial ticket from 8:02.
2. **Wrong.** E is a `TGS_REQ`: it’s requested with the initial ticket, without a password. And typing it wouldn’t have helped: with the removal in place, the KDC refuses a new initial ticket, as D shows.
3. **Correct.** G shows it in two steps: it knew it was `raul` and he wasn’t on the list.
4. **Wrong.** H shows the session open and in use. `bocetos` looks at the ticket only when opening; its expiring later doesn’t change that.
5. **Unsupported.** The records show a session and a saved change. They don’t say what for.

**The `bocetos` ticket** expires at 18:02, the same as the initial one (A). Not at 22:10.

**At 11:30 what was missing** was taking `raul` off the `hornos` list and the `bocetos` list, and closing any `bocetos` sessions he had open. The mark in the KDC was needed anyway: without it, he could get another initial ticket and go on with any service that has no list.

**How it’s checked:** with a valid ticket from a test account, take it off each list and see that both entries are refused; with a `bocetos` session open, close it and see that a change is no longer saved. Changing the key of both services and no longer accepting the old one also counts, if it’s acceptable that everyone has to ask for another ticket; the sessions have to be closed anyway.

**What can’t be known:** whether it was Raúl. The ticket shows that someone had his credentials, and a ticket file can be copied. Nor which designs were opened, nor whether the 11:41 request was made by a person or a program.

The most tempting mistake is 1: a ticket was issued after the removal, so the removal failed. The record that prevents it is D, together with the type of request in E.
