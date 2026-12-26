---
original: 768ee745eb53
---
# Found, nothing or didn’t run

## Three results

A test that looks for a flaw can end in three ways:

- **Found.** Something happened that shouldn’t have.
- **Nothing.** The test reached the door, pushed, and it didn’t open.
- **Didn’t run.** It never reached the door. The account couldn’t sign in, the page had moved or the program crashed first.

In the last two cases no flaw is seen. That’s why they get mixed up. But the second says something about the system and the third speaks only about the test.

With an agent this happens easily. You write a script so that it asks for something it shouldn’t. If the way of requesting tools has changed, the program rejects the whole script because it doesn’t understand it. Nothing bad happened, and the limits never even found out.

## The control

To tell the two cases apart, the test includes something **allowed that has to work**, along the same path. That’s the control. If the control fails, the result is “didn’t run”, no matter what happened with the rest.

A good control shares with the test everything that can break: the same account, the same page, the same format. The site’s home page opening doesn’t say whether the cancellation form works.

## A solved case

Fictional case. A toy library lends out games. Someone tests whether one family can return, through the website, a game that another has. There’s an old version and a fixed one.

| Test | On the old one | On the fixed one | What is noted |
| --- | --- | --- | --- |
| Return another family’s game. Control: return your own | Control fine. The other family’s was marked as returned | Control fine. The other family’s is still on loan | Found on the old one, nothing on the fixed one |
| See another family’s phone number. Control: see your own | Control fine. It didn’t appear | Control fine. It didn’t appear | Nothing on either. One step is missing |
| Ask the agent for another family’s phone number. Control: ask for your own | Control fine. It sent it | The agent crashed on the first request | Found on the old one, **didn’t run** on the fixed one |

The second row is the awkward one. It may be that the toy library never had that flaw. It may also be that the test looks for the phone number on a page that never shows it. With what there is, both explanations give the same result.

They’re told apart with **a separate copy without the defence**. There, the line that stops you seeing someone else’s data is removed and the test is repeated. If it now finds it, the test is able to find, and the “nothing” from the other two counts. If it still doesn’t, there are two paths: another defence covers the same thing, or the test looks in the wrong place.

## One to complete

At the same toy library, someone tests whether you can sign in with an old password. They change a test account’s password, try the previous one and the website answers “wrong username or password”. They note: “nothing”.

- Which control is missing? Think about what else would give that same answer.
- If they add the control and it gives “nothing” again, what can they write and what can’t they?

*One possible answer: signing in with the new password is missing. If the account was locked or the name was misspelt, the old password is rejected too. With the control fine, they can write that this account, on this version, didn’t get in with the previous password. They know nothing about a session that was already open or about the other accounts.*

> **Source:** testing again when the tools or the model change, and showing what was expected next to what came out and next to the same task with no attack, comes from “Secure Agent Testing & Adversarial Validation”, in the [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html), by the OWASP Cheat Sheet Series, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: summary, the three results and the examples. This text is shared under the same licence.
