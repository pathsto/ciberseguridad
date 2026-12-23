---
original: 9ee7915f54a3
---
# Reference: seven observations

**Fictional case: El Banco Largo.** Your words can be different. Each observation has to say where, what, why and what it asks for.

## What cannot wait

**1. Point 5, report.** *What I saw:* there is a loan copied from the list, with a person's data. *Why it matters:* the project gets published, and the column names are enough to understand the list. *Must fix:* remove it before going on and write “name, phone number, tool, date”.

Notice that the observation does not repeat the name or the phone number. It counts among the three from Review 2.

## Review 1

**2. Diagram.** *What I saw:* the messaging company is missing, and so is the flow that takes it the phone number and the tool. *Why it matters:* B5. The phone numbers leave El Banco Largo and nobody asked who sees them there. *Must fix:* add entity E3, the flow from P2 to E3 and the boundary it crosses. Then ask what can go wrong there.

**3. Row 2.** *What I saw:* it says “Not on record”. *Why it matters:* B6. It was tested with a volunteer account and it was not allowed. *Must fix:* change it to “In part” (B6). Anyone using the coordinator's account is left out.

**4. Row 3.** *What I saw:* it talks about the name and phone number on the page. *Why it matters:* B4 and F2 itself say that the page does not show them. *Must fix:* remove it and note B4. If it stays, someone will spend time hiding something that is not there.

**5. Row 4.** *What I saw:* it says “Yes” and that there is nothing left to ask. *Why it matters:* B7. Nobody has recovered a loan from the backup, so it is not known whether it works. *Must fix:* change it to “In part” and ask how long it takes to recover a test one.

## Review 2

**6. Leaf 2.2.** *What I saw:* it is “Cut” because there has never been a problem. *Why it matters:* the fact that it has not happened does not show what prevents it. Without a test, it is “Not on record”, and so is branch 2. *Must fix:* change both states and ask whether the disk requires a password.

**7. Control C2.** *What I saw:* it is checked with “it was already said at the meeting”. *Why it matters:* it is a request. Having said it does not show that people do it. *Must fix:* take it out of the controls or note it as a request. C1 and C3 can be checked.

## One thing that is right

For example: C3 says what to try and what has to happen, and it answers row 7. Or: the scope warns that where the accounts are stored was not looked into.

## What changes in “C1 would go first”

The reason falls: branch 1 is no longer the only one that is not cut, because branch 2 is not cut either. The root is still “Not on record”. C1 can still go first, but for another reason: 1.2 is on record as possible, and with the key in place and tested the password would no longer be enough. C3 is needed all the same: someone who left may still have their account and their key. Finding out whether the disk requires a password is a short question, and it is worth asking before deciding.

## Other answers

| If you noted | Look at this |
|---|---|
| You changed row 4 to “Not on record”, or “does not count yet” | It is also valid, with B7 next to it: it is on record that the copy is made, not that it works (class 14). What is not valid is the “Yes” |
| “The boundary with the disk on the premises is missing” | It is a valid **Suggestion**: it depends on who gets into the premises, and that is not on record |
| “Row 7 should be Spoofing” | They use their own account and do more than they should: it is Elevation of privilege |
| “Row 1 is wrong: there is a password (B3)” | The password is what is being used. It does not stop someone who has it |
| “The scope is incomplete: it does not say where the accounts are” | It does say so. Warning about what was not looked at is what is expected |
| “Threats are missing” | Surely, as in every model. Propose one, with its place, in a separate note |
| You found the messaging company in the tree | Very good: it is also missing as a branch. It is the same flaw seen from another side |
