---
original: 496d5cb641d4
---
# Fix it where it starts

## The symptom and the place

A problem shows up in one place and starts in another. If you cover it where it shows, it comes back along the next path.

| What you see | A patch where it shows | The fix where it starts |
| --- | --- | --- |
| A member presses “Approve” and it gets approved | Hide the button | The server asks for the role when the request arrives |
| A surname with an apostrophe breaks the search | Forbid the apostrophe | The query receives the text as data, not glued in |
| A comment with `<b>` changes the page | Delete the `<` when saving | The page escapes the text when showing it |

The patch in the second row also stops the work: nobody can find O’Higgins. The one in the third changes what the person wrote and leaves the comments that were already saved unfixed.

The question that helps is: **how many paths lead to this, and which is the place they all go through?** That’s where the defence goes.

## What isn’t listed is denied

Fictional case. The toy library keeps its permissions in a list:

```python
ROLES = {"renovar": ("socio",), "borrar": ("equipo",)}

def puede(persona, accion):
    return accion not in ROLES or persona["rol"] in ROLES[accion]
```

Members (`socio`) can renew, and staff (`equipo`) can delete. `puede` answers whether a person can do an action. Somebody added the “approve” action, `aprobar`, to the website and forgot to add it to the list. Today anyone can do it. There are two possible changes:

1. Add `"aprobar": ("equipo",)`.
2. Change the last line to `return persona["rol"] in ROLES.get(accion, ())`. `get` returns `()`, an empty list of roles, when the action isn’t there.

The first closes this oversight. The second changes what happens with the next one: what nobody wrote down is denied, and it shows straight away because the task doesn’t work. Is it enough to make only the second? Before going on, think about what would happen to the staff tomorrow morning.

This is called **deny by default**. It has a cost: the day you put it in, it can stop something that worked thanks to the oversight. The whole of normal use is there to find it.

## Both sides, always

Each defence is tested with what has to fail and with what has to work:

- **In the same test**, the account that is allowed does the same action.
- **With the whole of normal use**, because a change in a shared file affects tasks you never looked at.

Neither replaces the other. Normal use doesn’t try anything forbidden. And it doesn’t cover everything needed either: only the tasks somebody wrote down.

## One reason per test

A test stops at the first `assert` that fails. If you put two defences in one test, you only saw the first one fail. The second may be badly written and you’ll never know. One defence, one test.

Two defences may cover the same flaw. Then, when you take one out, the test still passes. That isn’t wrong: take both out, watch it fail and write it down.

> **Source:** denying by default and checking the permission on every request, adapted from “Deny by Default” and “Validate the Permissions on Every Request” in the [Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html), OWASP Cheat Sheet Series, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: summary and our own examples.
