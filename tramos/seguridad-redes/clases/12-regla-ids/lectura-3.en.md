---
original: 36a34ff556a8
---
# Alert or block, and what no rule sees (8 min)

So far the rule raises an alert. If you change the first word, it does something else:

| Action | What it asks for |
| --- | --- |
| `alert` | Raise an alert. The traffic goes on. |
| `drop` | Discard the packet and raise an alert. |
| `reject` | Send a rejection to whoever sent the packet. |

A system that also stops traffic is called an **intrusion prevention system** (IPS). And writing `drop` isn’t enough to stop it: the program has to be **inline**, in the middle of the path, so that every packet goes through it. If it receives a copy or reads a file, the original has already arrived. `reject` can try to cut a TCP connection from outside the path, but it often arrives too late.

> **Reference only:** [Rules Format](https://docs.suricata.io/en/suricata-7.0.10/rules/intro.html), §8.1.1, and [Eve JSON Format](https://docs.suricata.io/en/suricata-7.0.10/output/eve/eve-json-format.html), §17.1.2.2.1, “Action field”. Paraphrase.

## A field that gets misread

Suricata saves each alert in `eve.json`, a file with one JSON object per line. Inside `alert` there’s a field called `action`, which is either `allowed` or `blocked`.

`allowed` means that **Suricata didn’t stop** that packet. It doesn’t say that someone authorized the request. An `alert` rule gives `allowed`, and so does a `drop` rule, if the program isn’t inline.

## A mistake costs something different

| | The rule raises an alert | The rule blocks |
| --- | --- | --- |
| False positive | Someone loses some time | Someone can’t work |
| False negative | You don’t find out | You don’t find out, and you may believe it’s being stopped |

Blocking doesn’t fix an imprecise rule: it makes it more expensive. That’s why it’s worth looking first at what it would have blocked, for a while and with normal traffic, and only then deciding. Some systems have a simulation mode for that.

**When** the decision is made changes too. Reading a copy, Suricata may raise the alert when the server has already replied. Inline, it has to decide before letting the request through.

> **Source:** the simulation mode, the risk of blocking harmless activity and the limits of cutting a connection from outside the path come from SP 800-94, §4.3.4, by Karen Scarfone and Peter Mell, NIST, public domain in the United States. Changes: a summary in our own words and our own table.

## What happened before it was watching

`established` requires Suricata to have seen the opening of the connection. What if the sensor started when the connection was already open? By default, Suricata doesn’t pick it up. The packets go by, the text is there, and an HTTP rule with `established` raises no alert.

You can change that with a configuration option, `midstream`, and it has its cost: the program works with connections whose beginning is missing. What matters is knowing it: **after restarting a sensor there’s a while when it sees less than it seems to**.

> **Reference only:** [Suricata.yaml](https://docs.suricata.io/en/suricata-7.0.10/configuration/suricata-yaml.html), §12.1.13.3, “Stream-engine”. Paraphrase.

## Takeaways

- A rule answers a question. If the question doesn’t say who, to whom and what, neither does the rule.
- Test it with what has to raise an alert and with similar things that must not. Change one thing at a time.
- No alert may mean that it didn’t happen, that it was encrypted or that the sensor didn’t see all of it.
- An alert is a match. `allowed` says what Suricata did, not whether it was permitted.
- To block you have to be in the path, and every false positive starts interrupting work.
