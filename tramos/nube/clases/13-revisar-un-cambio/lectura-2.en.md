---
original: d7c811521de2
---
# The rules that stop it (8 min)

Reading each plan by hand works, and it is tiring. By the tenth of the day, a `delete` slips through. That is why the decisions that don't change are written as **rules**: a program reads the plan and stops it if it breaks one.

## Four decisions

A rule doesn't decide anything new. It checks something someone already decided:

| Decision | Where it comes from, in a sentence | What the rule looks at |
| --- | --- | --- |
| **D1.** A bucket is private, unless it has its written exception | Class 5: what is public is made so on purpose, and the reason is written down | `publico` (public) and the name |
| **D2.** The administration ports, 22 and 3389, are not opened to the whole internet | That is the way in to manage a machine. A **port** is the number that tells each service apart | The ports and the source |
| **D3.** A policy names each action and each bucket, with no `*`, the **wildcard**. Inside a bucket, the `*` is fine | Class 3: each program receives only what its task needs | The actions and the paths |
| **D4.** No database or bucket is deleted in an ordinary change. If something has to be deleted, it goes separately, with a backup that has already been restored as a test | A deletion isn't undone with another plan | The type and `actions` |

“The whole internet” is written `0.0.0.0/0`, or `::/0` in the newer addresses, the IPv6 ones. `203.0.113.10/32` is a single address.

The first three look at `after`, what is going to remain. The fourth looks at `actions`, because what is deleted doesn't remain in any `after`.

## Three answers, not two

Some values don't exist yet. If the plan creates an internet address, the provider gives the number **when it is applied**. In the plan, that field is missing from `after`, and it appears as `true` in `after_unknown`.

Suppose a rule opens port 22 to that address. Does it break D2? With the plan alone, there is no way to know. So the rule gives a third answer: **“it can't be known yet”**. In the programs it is written `no se puede saber todavía`; “passes” is `pasa` and “stops” is `frena`.

- If it answered “passes”, it would approve something it didn't look at.
- If it answered “stops”, it would say a decision is broken, and it doesn't know that.

With that answer, **the plan isn't applied yet** and a person looks at it. Where? In the files, which say where the value is going to come from. If that isn't enough, the address is created first, and a new plan is requested with the number already in place.

## What is missing matters if it can change the answer

Almost every new resource brings `"id": true` in `after_unknown`. If that were enough not to know, nothing would ever pass. The question is whether **that value** decides:

| Change | What isn't known | Answer |
| --- | --- | --- |
| Bucket with `publico: false` | `id` | Passes: the `id` decides nothing |
| Port 22 | The source | It can't be known yet |
| Port 443, the web page | The source | Passes: with any source, D2 is met |
| Port 22 to `0.0.0.0/0` | `id` | Stops: it is already known |

The third row accepts another answer. A more cautious rule can also say “it can't be known yet” there: it makes someone look more than needed, and lets nothing bad through.

For the whole plan, the answers are put together. **A single one that stops, stops it.** If none stops and one doesn't know, it isn't known. If they all pass, it passes.

## A rule is tested too

A rule that stops everything stops the bad plans. It also stops the good ones, and within a week someone switches it off. That is why each rule is tested with **two similar plans**: one it has to stop and another it has to let through. The more alike they are, the more the test tells you. Port 22 to the whole internet, and 22 to a single address.

## One to complete

**Fictional case.** A snail farm has these same four decisions and no exceptions. A plan brings two changes. Complete on your sheet:

- `nube_regla_entrada.balanza`, `create`, ports 3000 to 4000, source in `after_unknown`: it answers…, because between 3000 and 4000…
- `nube_politica.planilla`, `update`, from `criadero-ejemplo-ventas/*` to `criadero-ejemplo-*/*`: it answers…, because…
- The whole plan:…

To compare: it can't be known yet, because 3389 is in there and the source is missing. It stops, because the `*` ended up in the bucket's name and reaches all those that start the same way. And the whole plan stops.

## What “passes” doesn't say

“Passes” means that **none of these rules stops it**. It doesn't say that the change is the one that was requested, or that it is good. A new permission to delete photos passes all four: if nobody asked for it, it is still wrong. That is why the request is read as well.

> **Sources:** what `after_unknown` is, and that a replacement is recognized by looking for `delete`, from [JSON Output Format](https://opentofu.org/docs/internals/json-format/), by The OpenTofu Authors, in English, linked and told in our own words. The four decisions, the three answers and the farm are this class's own.
