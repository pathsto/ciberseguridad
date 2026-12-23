---
original: b039bd617092
---
# Who looks at what changed

To compare with your table from reading 2: at 9:05 she doesn’t type the password and does talk to the KDC, to ask for the `planillas` ticket. At 11:00, neither of the two: she uses the one she already has. At 15:00, back to the KDC, with the initial ticket.

## The question that helps

Removing someone’s access is changing a piece of data in one place. To know whether an access is cut, ask two questions:

1. **Who decides at that moment?** The KDC, the service or a program with an open session.
2. **Do they look at the data you changed?** If they don’t, they go on deciding as before.

For example, with a case that isn’t about Kerberos. A club cancels a member’s card on its list. The doorkeeper at the pool looks at the list: today they don’t let her through. The bar looks only at the date printed on the card: it serves her until the end of the month. The removal was done properly and both of them follow their rule.

## The two dates on a ticket

A ticket has written on it when it starts being valid and when it expires. With the initial ticket you can ask for a service ticket, and that second ticket **can’t expire later** than the first. Asking for it at the last moment doesn’t stretch anything.

Two details that move that time:

- **The clock tolerance.** Since clocks are never the same, a difference is accepted, usually five minutes. MIT Kerberos also uses it when looking at the expiry: whoever receives a ticket may accept it for a little longer.
- **Renewal.** A realm can hand out tickets that are renewed without a password, up to a second date. In that case, that date is the one that counts. The practice’s realm doesn’t hand them out.

## Preventing new tickets

In MIT Kerberos, `kadmin.local` administers the realm’s database, from the KDC’s own machine. This command marks a person:

```text
kadmin.local modify_principal -allow_tix celia
```

`-allow_tix` means “don’t allow tickets”. The documentation says it forbids issuing any ticket **for** that principal. In the practice you’ll measure what that reaches and what it doesn’t, in three separate cases. Don’t guess it from the option’s name.

## If you can’t wait

Sometimes the removal is urgent. There’s more than one place to cut, and each has its price:

| Where | What changes | Who it reaches |
| --- | --- | --- |
| The service’s list | Take the person off it | Them, on that service, at the next request |
| The service’s key | Change it and **stop accepting the old one** | Everyone with a ticket for that service: they have to ask for another |
| The open session | Close it in the program | That session |

The last one exists because many programs check the ticket only once, when opening. After that nobody looks at it again, not even when it expires.

The underlying measure is taken earlier: tickets that last only as long as they need to. The shorter they are, the sooner a removal is complete. In exchange, people type their password more often and a KDC outage is noticed sooner.

## Another KDC may look at something else

What you measure holds for MIT’s KDC, with that version and that configuration. Active Directory’s can do something more: if the option is turned on and the initial ticket is past a certain age, it looks at the account again before issuing a service ticket, and if the account is disabled it refuses. RFC 4120 also describes a list of cancelled tickets that the KDC can look at on every request. Even with it, the RFC makes clear, a service ticket issued earlier is still valid until its time, because using it doesn’t go through the KDC.

## To decide without help

Fictional case. A night rowing club uses a realm like the station’s. Tickets last ten hours and aren’t renewed. Dante stopped being given new tickets at 20:00. He had signed in at 14:00. The `muelle` program checks the ticket on every request and has no list of its own. The `chat` program checks it only on connecting, and Dante is connected.

Before the check, write down until what time he can use each one if nobody does anything else, and what you’d do at 20:05 if you couldn’t wait. The reading doesn’t solve it.

## To take with you

- A single place for identity makes one removal count everywhere, and one problem there too.
- The service checks the ticket with its own key. It doesn’t receive the password and doesn’t ask the KDC.
- To know what a removal cuts, look at who decides and whether they read the data you changed.
- What was already handed out lasts until it expires, unless the service has another way to cut it.

> **Source:** what `-allow_tix` does, from the [kadmin](https://web.mit.edu/kerberos/krb5-latest/doc/admin/admin_commands/kadmin_local.html) page; the clock tolerance and its effect on expiry, from [krb5.conf](https://web.mit.edu/kerberos/krb5-latest/doc/admin/conf_files/krb5_conf.html); renewal, from [Ticket management](https://web.mit.edu/kerberos/krb5-latest/doc/user/tkt_mgmt.html). All three from MIT Kerberos, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/). Changes: summary in our own words. That the check holds only for the start of the connection, if the program doesn’t protect what follows, from §1.1 of [RFC 4120](https://www.rfc-editor.org/rfc/rfc4120.html). That a service ticket doesn’t expire later than the initial one, from its §3.3.3; the list of cancelled tickets, from §3.3.3.1. The part on Active Directory, from [MS-KILE, §3.3.5.7.1](https://learn.microsoft.com/en-us/openspecs/windows_protocols/ms-kile/e19be8b8-9130-40a4-9cd1-92d0cbd46a51). These two are only linked. The cases are our own.
