---
original: 21c78410b460
---
# Solution: the router’s notes

The wrong ones are **2**, **3** and **7**. The tests were run with `filtro.py`, in `labs/14-nat-y-filtrado`, with `reglas/lectura.nft`. They calculate with rules: they show what the rules say, not a network.

## The three wrong ones

**2. The filter sees the inside address.** The packet arrives addressed to `203.0.113.5:443`, the fixed translation rule changes it to `192.168.30.80:443` and only then does it go through `forward`. **Evidence:** the third packet in reading 2’s worked case. **Smallest test:** the packet `fuera tcp 198.51.100.44:39000 > 203.0.113.5:443 S`. With the rule as it is, rule 4 decides and it goes through. In a copy with `ip daddr 203.0.113.5`, the policy decides and it doesn’t: the “fix” closes the catalog. **What was needed:** asking at what point translation happens, and not only what the packet said on arrival.

**3. They’re from the same protocol and take different paths.** A distant router sends the notice and it goes to the till: it **crosses** the router and `forward` sees it. It talks about a download that is written down, so it’s `related` and rule 1 already lets it through. **Smallest test:** two packets, `dentro tcp [2001:db8:30::20]:51000 > [2001:db8:99::7]:443 S` and `fuera icmpv6 2001:db8:77::1 > 2001:db8:30::20 packet-too-big sobre tcp [2001:db8:30::20]:51000 > [2001:db8:99::7]:443 .`. The second gives state `related`, `forward`, rule 1, and goes through. A rule in `input` wouldn’t touch it. **What was needed:** asking whom each message is addressed to, not which protocol it belongs to.

**7. The policy already drops it.** A `SYN-ACK` nobody asked for, addressed to the till, doesn’t meet rules 1, 3 or 4. With rule 2, rule 2 decides; without rule 2 the policy decides, which is also `drop`. **Smallest test:** `fuera tcp [2001:db8:99::7]:443 > [2001:db8:30::20]:51000 S.`, with the file as it is and with a copy without rule 2. It doesn’t go through in either; what changes is what decides. **What was needed:** following the list to the end without the rule, instead of assuming what happens. Rule 2 isn’t useless: it drops early, and would help if there were a broad rule further down. What’s wrong is the reason the note gives.

## The correct ones that look like them

- **1** is correct: the five pieces of data outside would be the same, and with a different one, for example the server’s port, nothing would need changing. The machine is only in the router’s table. Without the table, a port outside doesn’t identify it, even when it didn’t change.
- **4** is correct: rule 3 doesn’t name addresses, so it works for both. Rule 4 names an IPv4 one. The same table opens one thing and closes the other. Taking the address out of rule 4 would also open the catalog, but along with every other machine.
- **5** is correct and looks like 2: both talk about which address the packet carries. In 5 it already comes with the inside one, there is nothing to translate and the policy decides.
- **6** is correct: they’re on the same network and deliver the frames to each other directly.
- **8** is correct: the packets in those connections are `established` and rule 1 accepts them first. To cut them off too, the new one would have to go first.
- **9** is correct, and it’s the one not to overlook: without an `input` chain, what is addressed to the router has neither rules nor a policy.

**3** and **9** both ask for something in `input`. The difference is where the packet is going: to the router or through it.
