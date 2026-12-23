---
original: 27ded453a35d
---
# Zero notices can mean two things (8 min)

**Fictional case.** An insectarium has a sensor on its router. It raises an alert when someone on the visitors’ network requests the page that controls the temperature of the terrariums. On Tuesday the power went out and everything came back on, except the sensor. On Friday, someone looks at the list of notices: empty. “Quiet week”, they write down.

The list would be just as empty if nobody had requested the page and if it had been requested a hundred times. **A sensor that works and sees nothing looks the same as one that is off.**

## An event that must always show up

The way out is to generate, every so often and on purpose, something harmless that **has to** raise an alert. We call it a **test event**. At the insectarium, a visitors’ computer requests `/prueba-del-sensor` (“sensor test”) every hour, and there is a rule that recognizes it.

Now the silence can be read:

| Notice of the test | Other notices | What can be said |
| --- | --- | --- |
| Arrived | None | That test’s path worked at that time, and the other rules raised no alert |
| Didn’t arrive | None | Something was cut. It isn’t known what happened on the network |

The second row is the important one: a **missing** test is, in itself, a warning. Someone or something has to be expecting it.

NIST’s guide SP 800-94 asks for this in any detection system: checking from time to time that it processes events and raises alerts when it should. It also warns that testing on the working network can disrupt something by accident. That’s why the test event is a request for a page that does nothing.

## The five steps to the notice

Between the request and the person who reads the notice there are five steps. In this class, each one uses a tool you’ve already seen in the stage:

| Step | What it does | If it fails there |
| --- | --- | --- |
| **Filter** | The router lets the request through or cuts it | Something needed doesn’t arrive, or something forbidden does |
| **Sensor** | `tcpdump` keeps a copy of what goes through an interface | The request reached the server and isn’t in the capture |
| **Rule** | Suricata reads the capture and compares it with its rules | It’s in the capture and no rule matches |
| **Log** | Suricata writes the alert in `eve.json` | The rule matches, but the file being read doesn’t have it |
| **Notice** | A script passes the alert to the list someone reads | It’s in `eve.json` and not on the list |

From the list of notices, the five faults look the same: there’s nothing. You tell them apart by looking **in the middle**.

## A solved case

On Saturday, at the insectarium, they turn the sensor on. At 10:00 the test goes out and the notice doesn’t arrive. They follow that request, step by step:

1. **Filter.** The visitors’ computer got a 200, and the server’s log has the request at 10:00:01. It got through.
2. **Sensor.** The capture has traffic from 10:00, but that request isn’t there. **It was cut here.**

There’s no need to look at the rule: it had nothing to compare. Checking how it was turned on, `tcpdump` is watching the office interface and not the visitors’ one.

Notice the order. The cut is at the **first** step that received the request and didn’t hand it on. If someone had started with the rule, they would have changed it when nothing was wrong with it.

> **Source:** checking from time to time that the system processes events and raises alerts, and that a test in production can disrupt something, come from [SP 800-94](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-94.pdf), §3.3.2.2 and its note 13, by Karen Scarfone and Peter Mell, NIST, public domain in the United States. It’s from 2007. Changes: paraphrased; the five steps, the tables and the case are our own.
