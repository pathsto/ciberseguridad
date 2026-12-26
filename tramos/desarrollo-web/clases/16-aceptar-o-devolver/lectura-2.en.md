---
original: db41d46c2312
---
# What the patch doesn’t say by itself

## When it’s the test that changes

A patch can also touch the tests that were already there. Sometimes that’s right. Sometimes it’s the way to make them pass.

The question that separates the two cases: **did what was requested change, or did what’s checked change?**

Fictional case: the bookings page of a swimming pool. Three proposals touch the same test, which used to say this (*turnos* are bookings; *nombre*, name; *hora*, time; and *guardados*, what’s stored):

```python
def test_anotarse(self):
    respuesta = self.cliente.post("/turnos", data={"nombre": "Ada", "hora": "10"})
    self.assertEqual(respuesta.status_code, 303)
    self.assertEqual(self.guardados(), [("Ada", 10)])
```

- **First.** The request was to store the lane too. The last line now expects `[("Ada", 10, 1)]`. What was requested changed, and the test follows it: it checks what it did before and the new piece of data.
- **Second.** The request was for the page to confirm with the name. The last line disappeared. Nobody requested that bookings stop being stored, and now, if that happens, …
- **Third.** The request was for another colour on the button. The `303` became `assertIn(respuesta.status_code, (200, 303, 500))`. The line is still there, but …

Complete the two reasons before going on. In both, what you have to do is put the check back as it was and run it. If it passes, the change to the test wasn’t needed. If it fails, you’ve found what it was hiding.

Read the lines with `-` as carefully as the ones with `+`. A test that’s no longer there never fails.

## What’s outside the patch

A patch shows few lines around each change. Sometimes the problem is something that **isn’t there**, and no sign marks that.

You find it by comparing with what already exists. If a new route arrives, open the whole file and look at how the neighbouring routes do the same thing. If the others begin by asking something and the new one doesn’t, there’s a question there.

This matters above all with permissions. An application can have a **list of routes**, each with the action it asks for, and deny the ones that aren’t listed. That list knows which route it is and whether your account can do that action. **It doesn’t know whose data it is** that the number in the address is asking for. The function has to ask that, with the data in hand.

That’s why, to test a permission, it isn’t enough to try whoever is allowed. You need the ones who aren’t: another person, and nobody.

## What’s extra

One thing was requested and three arrive. The other two may work well and even be good ideas. The proposal still goes back, because someone has to review, test and maintain them, and nobody decided they were needed. They go in another proposal, with their own reason. Google’s guide puts it this way: a minimal change that addresses **just one thing**, with its tests.

A special case is the **new dependency**: a package added to the list of what has to be installed. It brings code that nobody in the group wrote and that runs with the same permissions as the application. Sometimes it brings other packages. It has to be updated, and its advisories followed. The question is what it does that Python, or what’s already installed, can’t do in a few lines. Having its version and its hash says that the same file will always be installed; it doesn’t say it’s needed.

## The description is a claim

“They all pass”, “nothing else changes”, “as before”: a proposal’s message says what its author believes they did. It’s useful for knowing where to look. It isn’t evidence. The same goes if an agent wrote it, however confident it sounds.

> **Source:** looking at the whole file, from “Context”, in [What to look for in a code review](https://google.github.io/eng-practices/review/reviewer/looking-for.html), and the minimal change that addresses just one thing, from “What is Small?”, in [Small CLs](https://google.github.io/eng-practices/review/developer/small-cls.html), by Google, [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/). Changes: summary and our own examples.
