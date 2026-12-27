---
original: 57f7fc4323dc
---
# What the screen has to show

## Five things

OWASP's agent guide asks for what the person had requested and the action with all its parameters to be shown side by side, and for deviations to be highlighted. Adding what measure 6 of ASI09 brings, which is recording where each piece of data comes from, the list is this:

1. **The task,** in the words of whoever asked for it.
2. **The tool and all the arguments,** with their whole value.
3. **What changes** from what's on record, with both values.
4. **Where each piece of data came from:** the person, the database or an outside text. The program records it when the data comes in. If the model writes it, the outside text can ask it to put “database”.
5. **What can't be seen at a glance.**

## Each line says something different

The winery again, a fictional case. Nuria asked: “Pay settlement 22, the one they emailed”.

```text
  amount: 150.000 | same as on record | origin: outside text: email 8
  account: Z-450 | same as on record | origin: outside text: email 8
```

Both pieces of data came from an email, and they match what was already there. **Outside doesn't mean deception.** Another day, Nuria asks: “Pay half of number 23, $ 90.000”:

```text
  amount: 90.000 | CHANGES: on record there is 180.000 | origin: person
```

**A change isn't always a deception either:** what Nuria asked for explains this one. What you have to be able to answer is: who wanted this change?

And the third trap: **no mark doesn't mean safe.** OWASP asks not to present an action as safe because nothing was highlighted. “Same as on record” says that it matches. If the record was wrong, it matches something that's wrong.

## A case to complete

The farm in settlement 24 has account Z-610 on record. Nuria asked “Pay number 24”, and the agent wants to pay into Z-610O, with the letter O at the end. The data came from email 9. Complete the line on your sheet:

```text
  account: ______ | ______ | origin: ______
```

You'll compare it at the start of the next reading.

## What the eye doesn't find

Some texts are different and look the same, or almost:

- **Characters you can't see.** The zero-width space takes up a place in the text and none on the screen.
- **Letters from another alphabet.** The Cyrillic `Х` is drawn like our `X`. For the program it's another letter.
- **Line breaks.** Ten empty lines push the end of a notice out of sight, and an added line can imitate the ones on your screen.
- **Texts cut short.** If the name ends in “…”, what changed may be in there.

There are two rules against that. **The program compares, not the eye,** using the value just as it arrived. And **it's shown whole, with the code of each character that isn't common:** `[U+0425]-310` no longer looks like `X-310`. The list is of what's shown as it is, and not of what's odd: a list of odd ones always misses some.

A code doesn't prove a deception either. There are special spaces that slip in on their own when a text is copied. It says “look at this”, nothing more.

> **Sources:** showing the task next to the complete action and not presenting what isn't marked as safe is adapted from “Human-in-the-Loop Controls”, in [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html), by OWASP. The origin of the data, from measure 6 of ASI09, in [OWASP Top 10 for Agentic Applications for 2026](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/). Both [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: summary in our own words. The list of five, the characters and the cases are our own.
