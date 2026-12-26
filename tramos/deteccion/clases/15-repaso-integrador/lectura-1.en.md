---
original: 640e20dc953d
---
# What each step leaves for the next (8 min)

A case doesn’t arrive with a sign saying “now join by identity”. You have to know what the next step needs, and notice when it’s missing.

| Step | What it leaves ready | If you skip it |
| --- | --- | --- |
| **Sources** | The list of gaps: which source, which machine, which hours | At the end you write “nothing happened” where there was no data |
| **Join** | Each event with its identity, or marked as having none | One person with two accounts looks like two people |
| **Rules** | The alerts | You look at what catches the eye, not at what matters |
| **Queue** | The alerts grouped into cases, in an order with a written criterion | You handle whatever came in first |
| **Investigation** | Which explanation is left standing, and which event rules out the others | You collect evidence in favour of the first idea |
| **Timeline** | The order of events, and which pairs can’t be ordered | You tell a cause where there is only closeness |
| **Note** | A decision, and what is still unknown | Whoever takes over starts from zero |

Three ideas to recall before using them:

- **A case** groups the alerts that tell the same story: they share an identity or an address, and they happen close together. Three alerts from one rule don’t weigh more than one.
- **The criterion for ordering** is written before seeing the queue: what is at stake, how firm the evidence is and whether waiting makes things worse. A missing piece of data is noted as missing: it doesn’t move the case down.
- **An explanation falls** because of an event that contradicts it, or because of a search with no results in a complete source.

## A worked case

**Fictional case.** A diving school has two computers, `recepcion` and `taller`, and one rule: raise an alert if someone changes the inspection date of an air tank. On Tuesday it raises one for the account `boya`, at 10:12, on `recepcion`.

1. **Sources.** The login log for `recepcion` is complete. The one for `taller` is missing three signals: the ones for 11, 12 and 13. The one for 14 arrived, so the gap goes from 11 to 14.
2. **Join.** `boya` has been Lautaro’s account since March. Before that it belonged to someone else.
3. **Investigation.** Two explanations: Lautaro fixed a data entry mistake, or someone used that account. The change is on Tuesday’s job list, with Lautaro’s name, that tank and that time. Nothing contradicts the first one.
4. **Note.** “Authorized change, job 31. **It’s not known** whether `boya` logged in to `taller` between 11 and 14: the logs are missing.”

The last sentence comes from the **first** step. Anyone who hadn’t checked the sources would have written “it didn’t log in to `taller`”, after a search with no results that looked fine. The mistake is made at the start and read at the end.

## A name for each step

NIST’s guide to incident response calls this route **DE.AE** (*Adverse Event Analysis*). Among other things, it asks you to join information from several sources, estimate the scope, add context and declare an incident when criteria defined beforehand are met. In the practice you’ll reread it and mark in which step you do each part.

> **Source:** DE.AE, from table 3 of the [SP 800-61r3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf) guide, by Alex Nelson, Sanjay Rekhi, Murugiah Souppaya and Karen Scarfone, NIST, public domain in the United States. Changes: paraphrase. The seven steps, the table and the case are our own.
