---
original: ba60ddf73903
---
# Solution: the notes on the fix

The wrong ones are **2**, **7** and **9**.

## The three wrong ones

**2. Removing the field from the page does not stop it from arriving.** The request is a list of names and texts, and whoever builds it can add `costo=1` even if no page has it. **Evidence:** in `explorar.py` you send whatever you like without opening the form. **Minimal test:** without the field in `nueva.html`, send `{**VALIDO, "costo": "1"}` to the application without rules: it saves `1`. To the fixed one: it saves `30000`. The difference is on the server. **What it took to notice:** asking who applies that limit. Removing the field is fine, because it is no longer any use; what is wrong is crediting it with the defence.

**7. Valid data can also be read as a command.** `D'Ávila` complies with the rules and cuts the query at the apostrophe. **Evidence:** point 1 of `validar_no_alcanza.py`, `near "Ávila": syntax error`. **Minimal test:** search for `D'Ávila` with the text pasted in and with a parameter. The first gives an error; the second finds the row. **What it took:** separating “it works as a surname” from “it cannot change the query”. Validation answers the first.

**9. If it passes without the rule, it does not look at the rule.** The application without rules saves an empty surname. A test that expects it not to be saved should fail there. If it passes, something is wrong with the test: the request may not arrive, it may change another field or it may not look at the database. **Evidence:** the note itself, together with what that application does. **Minimal test:** send the application without rules the same submission as the test and look at the database; then correct the test until you see it fail because of the extra row. **What it took:** taking “it passes in both” as an alarm signal and not as a confirmation.

## The correct ones that look like them

- **1** and **3** put the decision on the server. Note 3 describes what note 2 credits to the page.
- **4** is also about a test that passes in both versions. The difference is what it expects: the valid submission always has to get in, and the note says it does not look after any rule.
- **5** is correct: `date.fromisoformat` raises `ValueError` with a day that does not exist.
- **6** is correct, and does not promise too much. The upper edge is tested with 90 and 91 days.
- **8** is correct: both reasons give the same code. The message could tell them apart, and the note is about the code alone. It is better to send one change at a time.
