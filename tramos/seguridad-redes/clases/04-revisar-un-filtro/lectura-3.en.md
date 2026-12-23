---
original: 2bcff453525b
---
# Where it comes from and how to go back

## The sender writes the address

In a packet, the source address is a value put there by whoever sent it. The interface it came in through, on the other hand, is something the router sees. If the two don’t agree, something is wrong.

At the trout farm, rule 6 says: what comes in through `oficina` towards `registro`, TCP 8080, gets through. It says nothing about the source. A packet that comes in through `oficina` with `sonda`’s address meets the rule and gets through, even though `sonda` is on another network and **can’t** come in that way. In `registro` it will be recorded as if it came from `sonda`.

It works the other way round too: a rule that names the source and not the interface accepts anyone who writes that address, wherever they come in.

The fix is one rule per interface and per family:

```text
iifname "oficina" ip saddr != 10.58.10.0/24 counter drop
iifname "oficina" ip6 saddr != 2001:db8:58:10::/64 counter drop
```

`!=` means “different from”. The first one reads: what comes in through `oficina` and doesn’t carry an address from the `oficina` network is dropped. The second is needed because `ip saddr` doesn’t see IPv6 packets.

- **They go first,** even before the one that accepts what continues a connection. That way no permission decides earlier.
- **The counter is a signal.** If it goes up, there’s a badly configured machine, one plugged into the wrong network or someone lying. The number doesn’t say which.
- **They don’t see everything.** A machine in `oficina` that uses the address of another one in `oficina` gets through: both belong to the same network. Nor do they work like this on the interface facing the internet, where any address can arrive. There you drop the opposite: whatever claims to come from your own networks.
- **In `forward` this is enough.** In the `input` chain, which sees what is addressed to the router itself, IPv6 also uses `fe80:` addresses, which are valid on any interface. A rule like this, copied there without making an exception for them, cuts IPv6 off.

## Prepare the way back before you go

A change to a filter can cut off something that wasn’t on your list. And if you manage the router across the network it filters, it can cut you off. The way back is prepared **beforehand**:

1. **Save what is there,** with `flush ruleset` on the first line:

   ```sh
   sudo sh -c '(echo flush ruleset; nft -s list ruleset) > /root/antes.nft'
   ```

   `list ruleset` shows all the loaded rules, `-s` leaves the counters out and `>` writes that to a file.

   Check the copy before going on: open it with `sudo less /root/antes.nft` and see that your rules are below the first line. Then run `sudo nft -c -f /root/antes.nft`. If something is missing, if it gives an error or if `nft` warns `managed by iptables-nft`, stop: you can’t count on that copy to go back.
2. **Understand that first line.** `flush ruleset` empties what is loaded before putting in what was saved. Without it, `nft -f` **adds** the old rules at the end of the chains already there, behind the new ones. It empties everything, including whatever another program loaded. That’s why you save the full set and check that it can be loaded: `nft` can show iptables-nft rules that it then refuses to load.
3. **Check the new file without loading it.** `sudo nft -c -f nuevo.nft`, where `nuevo.nft` also starts with `flush ruleset`. `-c` checks that the commands are valid and changes nothing. It doesn’t know whether you’re cutting off something that’s needed.
4. **Leave the way back scheduled.** `sudo systemd-run --on-active=5min /usr/sbin/nft -f /root/antes.nft` asks for the earlier set to be loaded in about five minutes. The command answers with the name of a timer, ending in `.timer`. If all goes well, you cancel it with `sudo systemctl stop` and that name. If you got locked out, you wait.
5. **Load and test with new connections.** The ones already open may keep working because of the `established` rule, even though the new filter wouldn’t let them start. Testing with one of those proves nothing.
6. **Write down what would make you go back.** For example: “if a single necessary one fails, I go back and then look for the reason”.

What can’t be tested that day, such as a monthly task, is written down with a date: what to look at and when. In the meantime, a test connection from that same machine already tells you whether the filter lets it through.

## To decide without help

Fictional case. At a plant nursery, the router has the network `10.66.5.0/24` on its `invernadero` (greenhouse) interface. Someone adds, at the end of `forward`, after all the permissions, `iifname "invernadero" ip saddr != 10.66.5.0/24 counter drop`. The policy is already to drop. Three weeks later the counter is still at zero and they write: “there was no impossible source”.

Before the check, write down two things that could have happened without that counter moving, and how you would change it. The reading doesn’t solve it.

## To take with you

- A counter at zero doesn’t say why: the rule may be shadowed, repeated or waiting for something that rarely happens.
- What is needed comes from the permission table. Observed traffic is for asking questions, not for copying.
- Each rule carries a reason, an owner and a review date. The date is useful if someone looks at it.
- When you change a rule, the ones below may start to decide. You test what’s necessary and what must not get through, over IPv4 and over IPv6, with the way back already prepared.

> **Source:** accepting from each side only the sources that can come from there, and logging what is dropped, from §3 of [RFC 2827](https://www.rfc-editor.org/rfc/rfc2827.html), which asks it of internet providers; here it’s applied to each interface. That an invalid source may be an attack or a badly configured machine, from §4.1.1 of [SP 800-41 Rev. 1](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-41r1.pdf), by NIST, public domain; that rules are backed up, from its §5.5. `-s`, `-c`, `flush ruleset`, that what is listed can be loaded again and that this doesn’t hold for iptables-nft’s `xt` expressions, from [nft(8)](https://manpages.debian.org/trixie/nftables/nft.8.en.html). `--on-active`, from [systemd-run(1)](https://manpages.debian.org/trixie/systemd/systemd-run.1.en.html). The RFC and the manuals are only linked. The commands in this reading **were not run** to write the class.
