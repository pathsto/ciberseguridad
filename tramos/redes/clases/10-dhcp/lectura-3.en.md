---
original: cb39e7c75d3a
---
# A borrowed address

## Why there is a time limit

The server has a limited number of addresses. If a laptop leaves without saying so, its address would stay taken forever. That’s why the server doesn’t give it away: it lends it for a time, the **lease**. When it expires, the server can give the address to someone else.

A machine that is still connected doesn’t wait for the lease to expire. It asks to renew earlier, at two moments:

- **T1, halfway through the lease.** It sends a REQUEST to **its** server, directly and from its own address, which is still its own.
- **T2, at seven eighths (87.5%).** If its server didn’t answer, the REQUEST goes to **everyone**, also from its own address: any server that can extend the lease will do.

These are the default values. The server can send others, in options 58 and 59.

With an 8-hour lease and the ACK received at 09:00:

| Time | What happens |
| --- | --- |
| 13:00 | T1: it asks its server to renew |
| 16:00 | T2: if there was no answer, it asks everyone |
| 17:00 | It expires |

If it gets an ACK in reply, the lease starts over. That ACK carries all the settings again: that’s how a configuration change reaches a machine that was already connected.

## If the server doesn’t answer

It depends on the moment each machine is at.

- **One that has just arrived** receives no OFFER. It repeats the DISCOVER with longer and longer waits: about 4 seconds, 8, 16, up to a limit of 64. Meanwhile it has no address on that network.
- **One that already has an address** keeps using it. Between T1 and T2 it keeps trying, and the rest of the network doesn’t notice.
- **One that reaches the end of the lease without an answer** has to stop using it and start from scratch.

That’s why an outage of the DHCP server almost never leaves everyone without a network at once. The first to suffer are those who arrive. The fact that the other computers “work” doesn’t prove the server is fine.

And the other way around: if you correct a setting on the server, the machines that were already connected keep the old one until they ask again. You can make them ask again, for example by disconnecting and reconnecting. Otherwise, you have to wait for T1.

## Another silence: no addresses left

A server that is on can also stay silent. If all the addresses in the range are on loan, it has nothing to offer. From the client it looks the same as a server that is off: a DISCOVER that repeats. The server tells them apart: the request shows up in its log, and its list has no free addresses.

## A second server

The client doesn’t check who is making the offer. A DHCP server that doesn’t belong there can deliver wrong settings to it.

- **To detect it**, capture on the machine that asks and compare, in each offer, the server (option 54) and the source physical address with those of yours. If the server is on another network, the physical address is the *relay agent*’s. If something doesn’t match, find out who answered. If it matches, that doesn’t rule it out: whoever answers writes those values.
- **To prevent it**, there are switches that let DHCP replies through only from authorized ports.

## Decide without help

Fictional case. At a laundry, the DHCP server lends addresses for 12 hours. Someone turned it off at 10:00 and no one noticed. At 15:00, `planchado` (ironing) works perfectly and `cajas` (checkouts), which has just been plugged in, can’t reach anything. The person on support says: “if it were the server, `planchado` wouldn’t work either. It’s the cable on `cajas`.”

Before the check, write what’s wrong with that reasoning and what you’d look at to decide between the cable and the server. The reading doesn’t solve it.

## Take with you

- The first request goes from `0.0.0.0` to everyone, because the machine doesn’t know who it is or who to ask. The address is its own only with the ACK.
- An address isn’t the whole configuration. The mask, the router and DNS fail separately, and each one leaves a different symptom.
- “It received nothing” and “it received a wrong setting” are investigated in different places.
- What was delivered lasts. A server outage and a correction on the server both take time to show on machines that were already connected.

> **Source:** the lease, T1, T2 and what the client does when it expires, from §§2.2 and 4.4.5 of [RFC 2131](https://www.rfc-editor.org/rfc/rfc2131.html); the waits of a machine that is starting, from its §4.1; that a server with no free addresses may just notify whoever administers it, from §4.3.1; that an unauthorized server can give false settings, from §7. That a switch can accept DHCP replies only from authorized ports, from §4.2.2 of [RFC 7513](https://www.rfc-editor.org/rfc/rfc7513.html). All of that is only linked. The way to detect a second server, the cases and the table are our own.
