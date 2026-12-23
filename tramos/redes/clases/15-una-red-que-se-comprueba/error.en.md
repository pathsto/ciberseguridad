---
original: d39b6984da49
---
# The filter’s record

Fictional case. Whoever set up the workshop’s filter left this record for the next person. The network, the ten-row table and the rules are the ones in the readings: they are complete in `ejemplo/red.txt`, `ejemplo/tabla.txt` and `ejemplo/reglas.nft`, in the lab.

**Three of the nine statements are wrong.**

For each statement, decide whether it’s correct. For each one you mark as wrong, write **the evidence that refutes it** and **the minimal test** that shows it: a run of `red.py` with a copy of a file, or the exact paragraph of the guide. Say what you expect it to give and, if you ran it, what it gave. For the correct ones, write what supports them.

> **Record**
>
> 1. That a customer can’t open the saw’s panel isn’t decided by a written rule. It’s decided by the `forward` policy, over IPv4 and over IPv6.
> 2. Row 8 was tested **over IPv4**, with the panel running. Without rules, the customer opened it; with rules, there was no reply. Over that family, the filter stopped it.
> 3. Row 10 was tested with the rules in place and no SSH running on `banco`. It gave “refused.” That’s a no, so the row is met.
> 4. The `established,related` rule in `forward` has no section of §4.1 next to it, because §4.1 doesn’t explain how a reply is recognized.
> 5. The two TCP 53 rules can be removed: DNS uses UDP, and the table is still met.
> 6. If `iifname "trabajo"` is removed from the panel’s IPv4 rule, row 8 is no longer met over IPv4. Over IPv6 it still is.
> 7. `banco` opening the panel says nothing about whether `sierra` can start a connection to `banco`. They are two rows and different things decide them.
> 8. A rule that drops `10.0.0.0/8` in `forward` is missing: §4.1.1 asks for private addresses not to pass through the firewall.
> 9. Two of the workshop’s computers can see each other even if the table doesn’t say so. This filter can’t prevent it.

The next person is going to work with this record: whatever you don’t correct, they’ll believe.
