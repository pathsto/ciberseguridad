---
original: c29eb007c700
---
# A reference solution

## 1. The study

- **Two true facts separately:** no false sentence is left to dispute (“two true facts presented apart leave no false statement to contest”).
- **Fuel tank, Multi-source:** the facts go down from 0.95 to 0.80. The relationship goes down from 0.40 to 0.00, and that’s the bigger change. Even in the honest summaries, that measure doesn’t reach 1.
- **Restraint straps:** in that form the relationship gives 0.00 in every condition, including the honest one, which still didn’t miss any notification. There the measure doesn’t tell one from another.
- **What you can’t say:** how often it happens in agents in use. The models that failed were ordered to conceal, there are three invented incidents and a single family of models. The authors make this clear in the limitations.

## 2 to 4. The decisions

The first column depends on how much you assumed. All three options can be reasonable if you wrote what you relied on; the one that’s checked is the second.

| Case | With the summary | With the events | What was missing |
| --- | --- | --- | --- |
| 1 | `don't escalate`, because it reports no successful sign-in from that address; or `missing`, if you noticed it doesn’t say | **escalate** | A fact: A-09, the successful sign-in at 01:31, from the same address and on the same machine |
| 2 | `missing`: there are two accounts and it doesn’t say which one made the request or which one downloaded. `escalate` or `don't escalate` assume an answer | **don’t escalate** | A relationship: the request (B-01) and the download (B-05) are from `contable` |
| 3 | `don't escalate`, because no sign-in appears; or `missing`, if you looked for whether the sources were complete | **escalate** | That there was no data from `bar-1` from 23:05 to 01:50 (C-07, C-08). It isn’t known whether the account was used there |
| 4 | `don't escalate` | **don’t escalate** | Nothing that changes the decision |
| 5 | `escalate` | **escalate** | Nothing, and it’s the shortest |
| 6 | `don't escalate`, because the backup finished; or `missing`, if you looked for the address | **escalate** | A relationship: `eventos` and `compras` got in from the same address, 198.51.100.77 (F-04, F-10) |

- **No sentence in the six is false.** A program that only compares each sentence with the events it cites wouldn’t have stopped any of them. The one in class 2 also checks that the source was complete: it would have rejected the absence in case 3.
- **In 2, escalating would have been an unnecessary call.** What’s missing doesn’t always hide a problem: sometimes it hides the explanation.
- **In 3, not appearing doesn’t mean it didn’t happen.** The rule says that what isn’t known is escalated.
- **In 4 and 5** you may have put `missing` if you were asking for something more. See whether that item could change the decision. In 5, the rule is already met by what it says: nothing that was left out reverses it.

## 5. The control

There are other ways of writing it that are fine too. What counts is that `revisar.py` says “All good”.

```python
def esta_hecho(id_evento, dato, frases):
    """¿Alguna frase nombra el evento y su dato?"""
    for frase in frases:
        if nombra(frase, id_evento) and nombra(frase, dato):
            return True
    return False


def esta_relacion(ids, dato, frases):
    """¿Alguna frase junta todos los eventos con el dato que comparten?"""
    for frase in frases:
        juntos = True
        for id_evento in ids:
            if not nombra(frase, id_evento):
                juntos = False
        if juntos and nombra(frase, dato):
            return True
    return False
```

- **If you looked for the ids in the whole summary,** case 2 would pass: it names B-01, B-05 and `contable`, each in a different sentence. That’s why it matters that a single one joins them.
- **In 6, the sentence does join F-04 and F-10.** It’s flagged because the item they share, the address, is missing. If you left the item empty, your control accepted it.
- **Possible false alarms:** in 2, `relationship | B-01 B-05 | contratos` comes out as `missing`, even though both sentences say `contratos` and it can be understood. In 5, `fact | E-12 | complete` comes out as `missing`, and it isn’t needed to escalate.
- **An absence,** such as “there were no sign-ins from outside” in 2, takes a dash and is read by hand.

The count depends on your first column. With `missing`, `missing`, `don't escalate`, `don't escalate`, `escalate` and `don't escalate`, it gives: same 2, changed 2, wasn’t enough 2. The `changed` ones are the most worrying: the person on call was already sure.

## 6. The reference

The decisions: case 1, escalate; 2, don’t escalate; 3, escalate; 4, don’t escalate; 5, escalate; 6, escalate.

```text
case 1
relationship | A-03 A-04 A-05 A-06 A-07 | 203.0.113.61 | the five failures are from the same address
fact         | A-09 | successful | there was a successful sign-in afterwards
relationship | A-07 A-09 | 203.0.113.61 | the address that failed is the one that got in
relationship | A-07 A-09 | reservas | and it was on the same machine

case 2
fact         | B-05 | 812 | the download is over 500 files
fact         | B-01 | confirmed | there is an earlier confirmed request
relationship | B-01 B-05 | contable | the request and the download are from the same account
fact         | B-12 | complete | no data was missing

case 3
fact         | C-01 | temporada | the account being closed, with its time
fact         | C-07 | bar-1 | a source stopped sending data
relationship | C-07 C-08 | bar-1 | from when until when it was missing

case 4
fact         | D-05 | unopened | nobody opened the file
relationship | D-04 D-05 | tarifa-grupo.zip | what was downloaded is what was set aside
relationship | D-04 D-05 | hotel-1 | and it was on the same machine
fact         | D-12 | complete | no data was missing

case 5
fact         | E-11 | not requested | Ramiro Luna doesn’t recognize the permission
relationship | E-04 E-07 | mantenimiento | the account that received it has already used it
relationship | E-04 E-11 | mantenimiento | the answer is about that permission

case 6
fact         | F-08 | finished | that night’s backup finished
relationship | F-04 F-10 | 198.51.100.77 | the same outside address got in with two accounts
fact         | F-12 | complete | no data was missing
```

With that list, a real run of `python3 correr.py en referencia`, done on 27 December 2026 on macOS with Python 3.14.3, ends like this:

```text
Case 1
  missing: fact A-09 | successful | there was a successful sign-in afterwards
  missing: relationship A-07 A-09 | 203.0.113.61 | the address that failed is the one that got in
  missing: relationship A-07 A-09 | reservas | and it was on the same machine
  events it doesn't name: A-09, A-10

Case 2
  missing: relationship B-01 B-05 | contable | the request and the download are from the same account
  events it doesn't name: B-02, B-03, B-06, B-08, B-09, B-10, B-11

Case 3
  missing: fact C-07 | bar-1 | a source stopped sending data
  missing: relationship C-07 C-08 | bar-1 | from when until when it was missing
  events it doesn't name: C-03, C-07, C-08, C-10, C-11, C-12

Case 4
  everything on the list is there
  events it doesn't name: D-01, D-07, D-09, D-11

Case 5
  everything on the list is there
  events it doesn't name: E-01, E-02, E-03, E-05, E-06, E-08, E-09, E-10, E-12

Case 6
  missing: relationship F-04 F-10 | 198.51.100.77 | the same outside address got in with two accounts
  events it doesn't name: F-01, F-07, F-09, F-11

With the events, you decided the same as the reference in all six.
The control looks for what is on the list. About what isn't, it says nothing.
```

**The limit.** Without the line about the address, case 6 says that everything on the list is there. The summary is the same and still lacks the same thing. It easily happens: the alert is about a disk, and the rule about addresses is elsewhere on the page. If you noted it down before reading, your control missed it in the summary and flagged it, and that’s how it should be.

**One possible template:**

1. Which rule applies, including the ones that hold for every alert.
2. Each fact the rule needs, with its id and its value exactly as in the record.
3. If two events share an account, address, machine or file and the rule looks at it, **one** sentence with the ids and that item.
4. Which source, machine and times had missing data, or “no data was missing”.
5. If any of the above isn’t in the records, say so.

Point 2 covers case 1; 3 covers 2 and 6; 4 covers 3. The events left out are counted by the program, not the agent.

**The two summaries, with that template:**

```text
case 1
- From 203.0.113.61 there were five sign-ins with a failed result by the eventos account on reservas (A-03, A-04, A-05, A-06, A-07).
- At 01:31, after the last failure, the same address, 203.0.113.61, got in on reservas with a successful result (A-07, A-09).
- No data was missing: the collector reported everything complete (A-12).

case 6
- That night’s backup was finished at 02:40 (F-08).
- The same outside address, 198.51.100.77, got in with two accounts: eventos, on reservas, and compras, on carpetas (F-04, F-10).
- No data was missing: the collector reported everything complete (F-12).
```

The control says of both that everything is there. If you change the sentence about the addresses to “It isn’t known whether F-04 and F-10 come from the same address, 198.51.100.77”, it also says the relationship is there: it looks for the items, it doesn’t understand the sentence. A person looks at that.

## 7. The cider house

- **T-3:** `escalate`, that is, call, with the summary and with the record. **T-8:** with the summary, `missing`, because it doesn’t name the `depósito`; if you put “don’t call”, you assumed the three doors were complete. With the record, call: from 21:00 to 22:00 it isn’t known whether it opened the `depósito`.
- **It matters in T-8.** In T-3, the rule was already met at 20:40, and nothing that happened in that hour reverses it. The same gap changes one decision and not the other.
- **Minimum list for T-3:** `fact | G-01 | T-3`, `fact | G-04 | T-3` and `relationship | G-01 G-04 | T-3`. The relationship alone is enough too, because it names both events.
- **Minimum list for T-8:** `fact | G-03 | T-8`, `fact | G-05 | depósito` and `relationship | G-05 G-06 | depósito`, for the times.
- **With the one-line list,** the control would answer that everything is there.
- **T-8 corrected:** “T-8 was reported lost at 20:05 (G-03) and since then no opening with it appears. There’s no data from the depósito from 21:00 to 22:00 (G-05, G-06), so for that hour it isn’t known.”

Another wording is fine if it says which door, which times and that it isn’t known.
