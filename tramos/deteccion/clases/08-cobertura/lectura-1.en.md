---
original: ea8528530806
---
# Three things you need to find out (9 min)

A **rule** is a query that runs on its own and raises an alert when it finds something. That it exists doesn’t mean you’ll get the alert. On a given machine, three things have to hold:

1. **The log arrives** where that would leave a trace.
2. **There is a rule** that looks for it.
3. **The rule has already raised an alert there**, in a test done on purpose.

If one is missing, you don’t know whether you’d find out. And all three depend on the machine: the log may arrive from one and not from another.

That’s why this class measures **detection coverage** with one row per hypothesis and machine. A **hypothesis** is something that could happen, written so that it can be searched for: “someone uses an account that isn’t theirs”. The list of machines where it could happen is called the **scope** (`alcance` in the lab’s tables).

## The four states

You ask in this order, and keep the first one that applies. The lab uses the names in Spanish; its checker also takes the ones in English:

| State | In the lab | When it applies |
| --- | --- | --- |
| `no data` | `sin dato` | The log you need didn’t arrive, or some hour of the period you’re looking at is missing |
| `data but no rule` | `con dato y sin regla` | The log arrived complete and no rule looks for that hypothesis |
| `untested rule` | `con regla sin probar` | There is a rule, but no test where it should have raised an alert and did, with the version running today |
| `tested` | `probada` | There is such a test |

The order matters. A rule tested in November raises no alerts at all if no data reaches it today: it goes under `no data`.

The third name falls short. It also covers the rule that was tested and failed, and the one that changed after the test.

**How you know whether the log arrived.** Each source on each machine sends a **signal** every hour, even when nothing happens. If the signal is there and there are no events, that source recorded none. If the signal is missing, there is no data. In a complete day there is a signal in 24 different hours. Counting 24 rows isn’t enough: one may be a repeated line that hides the missing hour.

With a single lost hour the row goes under `no data`. It’s a demanding choice, and it’s made because of what the table answers: “would I find out?”. With a gap, the answer is “not always”.

## A worked case

**Fictional case.** A cooperative that jars honey has three machines: `balanza`, `envasado` and `oficina`. The hypothesis is “someone uses an account that isn’t theirs”, and its trace is left in the login log. Rule G1 looks for it and is on version 3.

| Machine | Hours with a signal yesterday | Tests of G1 |
| --- | --- | --- |
| `balanza` | 24 | Version 3: it should have raised an alert and did |
| `envasado` | 0 | Version 3: it should have raised an alert and did |
| `oficina` | 24 | Version 2: it should have raised an alert and did. Version 3: a permitted case, it shouldn’t have raised an alert and didn’t |

- **`balanza`: tested.** There is data, there is a rule and today’s version raised an alert.
- **`envasado`: no data.** The test went well, but nothing arrived yesterday.
- **`oficina`: untested rule.** The test with an alert belongs to another version. The one for version 3 shows that the rule stays quiet when it should, and a rule that doesn’t work does that too.

A report that counts rules would say “one hypothesis, one rule: 100%”. The table says **one of three machines**.

`tested` isn’t a guarantee either. It means that it raised an alert there in a test. It doesn’t say how many false alerts it raises, or that it will see every way of doing the same thing. That comes in the next reading.

Before the check, cover the explanations and decide the three machines again.

> **Source:** that a rule associated with a technique isn’t enough to speak of coverage, from [Measuring Detection Coverage](https://center-for-threat-informed-defense.github.io/summiting-the-pyramid/detection-ttv/detectioncoverage/), in Summiting the Pyramid, by MITRE’s Center for Threat-Informed Defense, [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0). That rules have to be tested because a real attack may not show up in the logs as you’d expect, from [Detection practices](https://www.ncsc.gov.uk/collection/building-a-security-operations-centre/detection/detection-practices), and alerting when a log stops arriving, from step D of [Introduction to logging for security purposes](https://www.ncsc.gov.uk/guidance/introduction-logging-security-purposes), both from the UK’s NCSC, [OGL v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). Changes: paraphrased. The four states, their order and the case are this stage’s own.
