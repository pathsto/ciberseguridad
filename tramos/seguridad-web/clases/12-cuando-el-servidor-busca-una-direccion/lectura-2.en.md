---
original: 2ce4f67762c9
---
# When the list cannot be written

## Any public page

The workshop has an agent with a tool, “open page”. If Ana leaves a comment with a link to a blog, Tomás asks the agent to open it. Nobody can write down every blog in advance.

So the rule changes: **any public address, and none on the inside**. It is weaker than a list, because you have to describe properly what “inside” is. Whatever you forget stays open. That is why it is used only when the list is not possible.

## Look at the address, not the text

Rejecting links that say `127.0.0.1` or `localhost` does not work. Any name can have an internal address behind it, because whoever owns a name chooses what the DNS answers for it. And the same address can be written in several ways.

The server connects to an **IP address**. That is the one to look at. The order is:

1. Split the link into parts.
2. Ask the DNS which addresses that name has.
3. Check those addresses.
4. Only then, connect.

## What a public address is

In Python, `ipaddress` can read an address. `is_global` says whether, according to the registries of IANA, the organisation that hands out blocks of addresses, it can be reached over the internet. It gives false for these:

| Address | What it is |
| --- | --- |
| `127.0.0.1`, `::1` | the machine itself |
| `10.0.0.5`, `192.168.1.20` | a private network |
| `fd12:3456:789a::5` | a local network, in IPv6 |
| `169.254.0.9`, `fe80::5` | only the stretch of network it is connected to |

Asking for `is_global` is better than asking for `is_private`. They are not exact opposites: there is a shared block, `100.64.0.0/10`, where both give false. If you reject what is private, that one gets through. If you require it to be global, it does not.

Two cases remain that `is_global` alone does not settle:

- **Multicast.** `224.0.0.1` is not a computer: it is a group of computers. With `is_global` it can give true, so it is checked separately, with `is_multicast`.
- **An IPv4 address written as IPv6.** `::ffff:127.0.0.1` is `127.0.0.1` in another form, and it leads to the same place. You have to take out the IPv4 address inside, which is in `ipv4_mapped`, and check that one. What `ipaddress` answers about the long form changed between versions of Python. About the IPv4 address, there is no such doubt.

If your network has a translator from IPv6 to IPv4, `64:ff9b::/96` has to be rejected too: `is_global` gives true, and there may be an internal IPv4 address inside. The practice’s network has none.

## Every address

A name can have several addresses, in IPv4 and in IPv6. An ordinary client tries the first; if it does not answer, it goes on to the next. If you checked only the first, it may end up connecting to one that nobody looked at.

This is how the check looks. One part is missing:

```python
def revisar(direcciones):
    for texto in direcciones:
        ip = ip_address(texto)
        if ip.version == 6 and ip.ipv4_mapped is not None:
            ip = ip.ipv4_mapped
        if not ip.is_global or ____:
            raise Rechazado("dirección no pública")
```

`revisar` means “check”; `direcciones`, “addresses”; and `Rechazado`, “rejected”. The message says “address not public”. Read the condition aloud: “if it is not global, **or**…, it is rejected”. Think about what goes in the gap, and what would happen if it said `and` instead of `or`.

A single bad address is enough to reject the name. A public site has no reason to give an address on your network.

> **Source:** the case where a list is not possible, checking every address of a name, rejecting multicast and looking at the IPv4 address inside, adapted from “Case 2” and “Deny-list (Last Resort)” in the [Server-Side Request Forgery Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: summary, translation, table and our own examples. What `is_global`, `is_private` and `ipv4_mapped` say, and what changed in Python 3.13, from [ipaddress](https://docs.python.org/3/library/ipaddress.html), by the Python Software Foundation, link only. The case and the program are our own.
