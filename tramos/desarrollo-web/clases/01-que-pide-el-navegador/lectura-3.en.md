---
original: d2b5d9df2804
---
# Can it be repeated?

A request is often repeated without anyone deciding to: someone reloads the page, the connection drops and the browser tries again, or a program goes through a site and follows every link. Sometimes nothing happens. Other times there are two purchases.

## What each method promises

The method is the first word of the request and says **what it intends**. With a link, an image or an address typed by hand, the browser uses `GET`. A form can use `GET` or `POST`.

| Method | What it says | If it’s repeated |
| --- | --- | --- |
| `GET` | “Bring me this.” It asks for no change | You can: the request isn’t trying to change anything |
| `POST` | “Take this data and do something with it.” Often, store it | The method promises nothing: it may do the same thing again |

The standard uses two words for this:

- **Safe**: the request is read-only. `GET` is safe; `POST` isn’t.
- **Idempotent**: doing it several times aims for the same effect as doing it once. Every safe method is idempotent. `POST` isn’t.

In MDN’s table you’ll also see `PUT` and `DELETE`: they change things and are idempotent. An HTML form doesn’t send them, so they’re left out of this class.

## Two things “safe” doesn’t mean

- **It doesn’t mean “without a trace”.** A `GET` leaves a line in the server’s log, and that doesn’t stop it from being safe: the server did that on its own. Whoever made the request asked for no change.
- **It doesn’t mean “allowed”.** Viewing a blood test being a `GET` doesn’t say who can view it. That’s for the server to check.

## The method enforces nothing

The method is a promise, and whoever programs the server has to keep it. Nothing prevents someone from writing a server that deletes things when it receives a `GET`. It’s a mistake, and an expensive one: programs that go through pages, and browsers that ask for something ahead of time, make `GET` requests trusting that they change nothing. If “Delete” is a link, one of them will follow it.

Putting `POST` and forgetting about it isn’t enough either. Look at these two:

- “Set the volume to 20.” The second time it’s already at 20: it stays the same.
- “Turn the volume up one step.” The second time it goes up another step.

Both ask for a change, so both are `POST`. Repeating the first does no harm and repeating the second does. **You can’t see that in the method**: you have to know what the action does. The browser doesn’t know, and that’s why it shouldn’t repeat a `POST` on its own.

So for each action there are two questions, in this order:

1. Does it ask the server to change something? If not, `GET`. If so, `POST`.
2. If it’s repeated right away, does what was asked for stay as it was the first time, or does it happen again and show?

## Decide without help

Fictional case: a club’s application. Answer both questions for each action before the check. The reading doesn’t solve it.

- Look up the swimming timetable.
- Sign up as a new member.
- Change the contact phone number to another one.

## To take away

- A page is several requests: first the HTML, then whatever the HTML and the other files name.
- Each request has its own response. A 404 leaves out that file and whatever depended on it, not the whole page.
- The log shows what reached the server. What the browser took from its cache isn’t there.
- `GET` promises that no change is being asked for. With `POST`, what happens on repeating depends on the action.

> **Source:** safe, idempotent and what a program shouldn’t repeat on its own, from §§9.2.1 and 9.2.2 of [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html), which is only linked. Which method has each property, from “Safe, idempotent, and cacheable request methods”, in [HTTP request methods](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Methods), and which methods a form sends, from [`<form>`](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/form), by MDN contributors, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/); changes: summary and examples of our own. The cases are our own.
