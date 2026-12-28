---
original: 85a088d7595c
---
# Which way gets past, and which gap to close (9 min)

The same thing can be done in several ways, and each one leaves a different trace. Summiting the Pyramid calls them *implementations*; here we say **ways** (`formas` in the lab’s tables). Its example is creating a scheduled task on Windows: you can do it with a command, with PowerShell, by editing the registry or with an XML file. A rule that watches the command won’t necessarily see the others.

This is how you count: if you wrote down eight ways and the tests show that the rule sees two, that’s **2 of 8**. It doesn’t prove that the other six are invisible. It says you have no evidence that they can be seen.

## The same hypothesis, way by way

**Fictional case.** Back to the honey cooperative. Rule G1 raises an alert when an account fails five times and then gets in. On `balanza`, the only `tested` machine, the three ways written down were tried:

| Way of using someone else’s account | What is left in the logins | Did G1 raise an alert? |
| --- | --- | --- |
| Trying passwords until one works | Several failures and a login | Yes |
| Logging in with a password already known | A successful login, like any other | No |
| Using a session someone left open | Nothing: there was no login | No |

The honest sentence has two counts: “we see **one of three ways**, on **one of three machines**”. With only one, whoever reads it fills in the other in your favour.

This hypothesis resembles technique T1078, *Valid Accounts*, in ATT&CK, MITRE’s public catalogue. On a map of techniques, G1 would be enough to paint it green. MITRE itself warns that covering full categories of ATT&CK doesn’t guarantee a complete defence. Nor does your list of ways: it holds the ones you thought of.

## Each gap calls for different work

| Why it isn’t seen | What fixes it | What doesn’t |
| --- | --- | --- |
| The log doesn’t arrive | Getting it to arrive | Another rule over an empty log |
| No rule looks for it | Writing one and testing it | Testing the existing one again |
| The rule wasn’t tested, or changed | Testing it on that machine | Writing another one |
| The rule failed its test | Finding out why and correcting it | Repeating the same test |
| No source keeps that trace | … | … |

Complete the last row before you go on. Think of the open session: would a better rule over the logins help?

## Choosing, and accepting the rest in writing

There are never enough hours for everything. Three questions help you choose:

- **What harm would it do?**
- **Would you find out some other way**, and in time? A missing backup is noticed when someone checks the backups. A leaked list of readers may never be noticed.
- **How much does it cost** to close?

“How many rows turn green” isn’t on the list. The cheapest one to paint isn’t always the one that matters most.

For the same reason, a rule that never raised an alert isn’t reason enough to retire it: if it watches something serious that nothing else watches, it stays.

What you don’t choose is **accepted**, and that gets written down: what won’t be seen, why it’s left and on what day you’ll look again. For example: “On `oficina` we don’t know whether G1 raises an alert. We leave it because no payments are handled there. To be reviewed on 15 February”. Without a date, an accepted gap becomes a forgotten gap.

The finished table tells anyone where to get through unseen. Keep it as carefully as a password.

> **Source:** the idea of an implementation, the scheduled task example, the 2 of 8 count and some of the causes of a gap, from [Implementation Coverage](https://center-for-threat-informed-defense.github.io/summiting-the-pyramid/detection-ttv/detectioncoverage/implementationcoverage/), in Summiting the Pyramid, by MITRE’s Center for Threat-Informed Defense, [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0). That the list of what you detect should be protected, from [Detection practices](https://www.ncsc.gov.uk/collection/building-a-security-operations-centre/detection/detection-practices), from the UK’s NCSC, [OGL v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). Changes: paraphrased, and the case and the table of fixes are our own. Link only: [ATT&CK, terms of use](https://attack.mitre.org/resources/legal-and-branding/terms-of-use/) and [T1078](https://attack.mitre.org/techniques/T1078/).
