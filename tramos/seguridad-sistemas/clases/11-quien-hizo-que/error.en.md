---
original: 3e20f6951186
---
# The sheet for reading the logs

Fictional case. The foundry wants a short sheet for whoever has to look at the logs when something changes. Someone asked an assistant to write it from this lab. The sheet was written for this class. It’s tidy and sounds sure of itself. **Three of the nine statements are wrong.**

For each one you mark, write **the evidence that refutes it** and **the smallest test** that shows it: a command or a record from the lab, and what you expect to see. For the correct ones, write what supports them. You don’t need to run anything: writing the test is enough.

> **How to read the foundry’s logs**
>
> 1. When `tee` opens the sheet with `sudo`, the event says `uid=root` and keeps the auid of the session that asked for it.
> 2. A failed sign-in over SSH has no auid, because no session was ever opened.
> 3. If an event with the key `aleaciones` says `success=yes`, the content of the sheet changed.
> 4. `journalctl _COMM=sudo` leaves out a message sent by `logger`, even if it claims to be called `sudo`.
> 5. If someone moves from maia’s session to Bruno’s account with `su`, the events still say `auid=maia`.
> 6. A change with `auid=unset` is a sign that someone tampered with the log.
> 7. With `auid=maia` and the session tied to its sign-in, we know that Maia was sitting there.
> 8. The audit event says which program opened the sheet, but not which line it added.
> 9. If the logs go to another machine at the time, the ones that arrived before someone got root here still hold, as long as that permission is no use over there.

The sheet will be used the day there’s a problem: whatever you don’t correct, someone will use to accuse.
