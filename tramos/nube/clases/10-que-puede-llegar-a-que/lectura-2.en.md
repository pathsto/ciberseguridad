---
original: 353311351197
---
# Which rule decides (8 min)

A real network has many rules, and several can be about the same connection. You have to know which one decides.

## The parts of a rule

| Part | What it says |
| --- | --- |
| **Direction** | **In** or **out**, seen from the machine. A rule has a single direction |
| **Who it applies to** | All the machines, a group or an identity |
| **The other end** | A range of addresses, a group or an identity |
| **Ports** | One, several or all |
| **Action** | Allow or reject |
| **Priority** | A number. **The smallest goes first** |

Between two of your machines you look at both ends: out from the one that starts and in to the one that receives. Replies don't need another rule.

## How it is chosen

1. Gather the rules in that direction about that machine, that other end and that port.
2. The one with the **smallest number** decides. It doesn't matter which is more specific.
3. If they tie, the one that rejects wins.
4. If there are none, what happens **by default** applies.

These steps are those of Google Cloud's rules. There, by default, a machine has inbound traffic rejected and outbound traffic allowed.

**Each provider has its own.** In AWS *security groups*, rules can only allow: there is none to reject. Before you read a network, find out both things: how the rule is chosen and what happens if none speaks.

## Addresses or identities

A rule can name a range: “`10.50.1.0/24` comes in”. It can also name the **identity** a machine runs with, the same one it uses to ask the provider for things. Google calls it a *service account*.

If the rule says “the identity `amarras` reaches `cuentas`”, a new machine with that identity also has permission to come in, even with a different address. Nobody touched the rule. It is convenient, and it is also a way in: whoever can give that identity to a machine gets that access. That permission isn't in the network rules. It is in the access policies.

A **group** is a tag you put on the machine. In Google, anyone who can edit the machine can change it; to use a service account you also need a permission on that account.

## The rule that does nothing

**Fictional case.** In a flour mill, the machine `balanza` has these inbound rules for port 22, the administration one. The office goes out to the internet through `203.0.113.70`:

| Rule | Priority | Action | From |
| --- | --- | --- | --- |
| m-1 | 700 | reject | `0.0.0.0/0` |
| m-2 | 1000 | allow | `203.0.113.70/32` |

Someone at the office tries and doesn't get in. m-2 is well written, names them and never decides: m-1 has already decided everything it covers. Complete it yourself: what would you change so that the office gets in and nobody else does? Write it down before going on.

There is a tempting way out: adding m-3, with priority 100, allowing from `0.0.0.0/0`, “just for today”. The office gets in. So does the whole internet.

When you delete a rule like that, take care: in Google, the change applies to new connections. **Those already open carry on.**

> **Sources:** the parts of a rule, priority, ties, identities, tags and the connections that carry on, from [VPC firewall rules](https://docs.cloud.google.com/firewall/docs/firewalls); what happens by default, from [Firewall policy rule evaluation order](https://docs.cloud.google.com/firewall/docs/firewall-policies-rule-eval-order). They are by Google Cloud, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: summary and our own examples. That AWS rules can only allow, from [Security group rules](https://docs.aws.amazon.com/vpc/latest/userguide/security-group-rules.html), by Amazon Web Services, only linked. The mill is invented.
