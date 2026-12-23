---
original: 593c64226471
---
# One address, a single way to write it

## Zero results

Fictional case. A print shop added IPv6 to its network. Someone wants to know whether the plotter, the printer for posters, connected last night. They search for `2001:DB8:20:0:0:0:0:30` in the log and get zero lines. “It didn’t connect,” they write down.

The log has forty lines from the plotter. They say `2001:db8:20::30`. It’s the same address, written another way.

## Eight groups

An IPv4 address has 32 bits. An IPv6 one has **128**, and it’s written in hexadecimal: eight groups of four digits, separated by colons. Each group is 16 bits. This is the plotter’s, in full:

```text
2001:0db8:0020:0000:0000:0000:0000:0030
```

The **prefix** works as in IPv4: the number after the slash says how many bits at the start are the same across the whole network. In a local network it’s almost always `/64`, exactly half. The first four groups give the network and the last four, the **interface identifier**. Here we’ll call it “the final part.”

All the example addresses in this class start with `2001:db8`. That block, `2001:db8::/32`, is reserved for documentation: it belongs to nobody.

## The fixed rule

Shortening is allowed, and that’s why one address can be written in many valid forms. A program has to accept them all. For **writing**, there is a recommendation that always gives a single result. Follow the steps in this order:

1. Turn everything into **lowercase**.
2. In each group, remove the **leading zeros**. A group of four zeros becomes `0`.
3. Find the **longest** run of consecutive `0` groups and replace all of it with `::`.
4. If there’s a tie, replace the **first** one.
5. A `0` group on its own is **not** replaced: it stays `0`.

The `::` appears only once. With two, nobody could tell how many zeros go on each side.

Three worked cases:

| Full | After step 2 | Fixed form | What decided |
| --- | --- | --- | --- |
| `2001:0DB8:0020:0000:0000:0000:0000:0030` | `2001:db8:20:0:0:0:0:30` | `2001:db8:20::30` | a single run, of four |
| `2001:0db8:0000:0000:00a0:0000:0000:0001` | `2001:db8:0:0:a0:0:0:1` | `2001:db8::a0:0:0:1` | a tie, two and two: the first |
| `2001:0db8:0000:0007:0400:0011:0022:0033` | `2001:db8:0:7:400:11:22:33` | `2001:db8:0:7:400:11:22:33` | a lone zero: no `::` |

In the last one, look at `0400`: it becomes `400`. Leading zeros are removed, never trailing ones.

## Going back to the full form

Count the groups you can see and subtract from eight: that’s how many zero groups the `::` hides. In `2001:db8:20::30` you can see four, so four are missing. Then pad each group with leading zeros until it has four digits.

## What it’s for

Two different texts can be the same address. Before searching a log, comparing with a list or saying that something isn’t there, you have to bring **both sides** to the same form. The search for the plotter proved nothing about the plotter: it proved that that text wasn’t there.

> **Source:** the eight groups, the `::` and the prefix, from §§2.2 and 2.3 of [RFC 4291](https://www.rfc-editor.org/rfc/rfc4291.html). The fixed rule, from §4 of [RFC 5952](https://www.rfc-editor.org/rfc/rfc5952.html), which also asks for the other forms to be accepted. The documentation block, from [RFC 3849](https://www.rfc-editor.org/rfc/rfc3849.html). All three are only linked. The case, the examples and the order of the steps are our own.
