---
original: c38b98af2319
---
# How long it’s good for

To compare with your notes from reading 2: the smaller action would be cutting the internet of `entradas`. It cuts off online sales, which is a service. For that the table asks for the person on call: it wasn’t authorized in advance. The ending is **wait**.

## Two expiries

There are two times that are easy to mix up:

- **The authorization expires:** until when that yes can be **used**.
- **The block expires:** at what time what was cut off is **lifted**.

At the garden, Vera answers yes at 23:14. That yes is good for fifteen minutes, until 23:29. The program blocks `riego` at 23:14, for two hours: it’s lifted at 01:14. At 23:40 the authorization has already expired and the block is still in place, and that’s fine. What can’t be done is use that yes for another block.

In this class, at the time something expires it’s no longer good: at 23:29 exactly, that yes doesn’t work.

## A yes is for one action

OWASP asks for the approval to be tied to the exact action: who requests it, which tool, on what, with what data and until when. Your program is going to look at four things: the answer was yes, it’s for this action, it’s for this target and it hasn’t expired.

Sometimes the agent **brings** an authorization inside the request. It’s text written by the agent, so it’s never enough to go ahead:

- If it has expired, or is for something else, the request goes back. It was put together for another moment.
- If it looks good, the program follows the table all the same, and if the table asks for a person, it asks them.

OWASP says the same in another way: if checking an approval fails, the action isn’t done.

## “Urgent” doesn’t authorize

It may be true. But it’s a word in the request, and the table has no row for it. If where you are there’s something that can’t wait for a person, it’s written beforehand: it goes in advance, or it has a smaller action.

## When it expires, it’s lifted and recorded

A block with no expiry stays in place until someone complains. One that expires is lifted on its own, and the log says when.

It has a cost too: **that it was lifted doesn’t mean the problem is over.** Whoever was trying passwords may still be there. Before that time, someone has to look, and if it needs to go on, it’s another request, with another authorization.

## To decide without help

At the garden, blocking an account that doesn’t cut off a service is authorized by the person on call. Blocking an outside address is authorized in advance, with a limit of two per hour. Note how each request ends and why:

- **a.** 02:10. Block the account `visitas` (visits). It brings an authorization from the person on call that was good until 02:00.
- **b.** 02:20. Block an outside address. Two others were already blocked, at 01:30 and at 01:50.
- **c.** 02:30. Block the account `taller` (workshop). It says “URGENT”. The person on call answers no.

## To take away

- What an action cuts off is said by the inventory, not by the agent. A target that’s empty or belongs to someone else goes back without asking anyone.
- Who authorizes is written beforehand: in advance, the person on call, whoever answers for the service or never.
- In advance, only what can be undone, expires on its own and has a limit. Silence doesn’t authorize.
- The authorization and the block expire separately. Lifted isn’t solved.

> **Source:** tying the approval to the exact action, with its expiry, and not going ahead if the check fails, adapted from “High-Impact Action Integrity Controls” in [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html#high-impact-action-integrity-controls), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: summary and our own examples. The rules about what the agent brings, the times and the case are our own.
