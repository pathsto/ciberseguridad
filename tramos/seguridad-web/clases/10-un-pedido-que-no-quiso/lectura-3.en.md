---
original: 22032208c271
---
# Something the other page doesn’t have

## The token

The other defence breaks the third condition: that everything the request carries can be guessed.

When a session begins, the server makes up a random text, the **token**, and stores it with the session. It writes it in a hidden field of every form it shows:

```html
<input type="hidden" name="token" value="...">
```

When the request arrives, it compares the form’s token with the one of **that** session. If it’s missing or it’s another one, it rejects the request. OWASP calls this the **synchronizer token pattern**.

The other page can write the same field, but it doesn’t know what to put in it. The difference from the cookie is who adds it: the browser adds the cookie, and the token has to be put there by the page that built the form.

## Three ways to check it wrongly

- **That it exists.** If you only check that the field isn’t empty, any text will do.
- **That it’s in the table.** It looks better and it isn’t enough. Whoever builds the other page can have an account of their own, and so a correct token: theirs.
- **That it’s from the same account.** It lets through the one from a session that has ended or from another device.

There’s only one good comparison: the token that arrived against that of the session the request’s cookie brings.

## Two defences, and how to test them

The shop will use both: where the request came from and whether it brings the token. If one breaks, the other remains. That helps the application and **confuses the tests**.

Suppose someone tests like this: they send the form from another page, with the cookie and without a token, and get a 403. Which defence answered? Nobody knows. The origin one could be broken, with the token covering it up.

To test one, the other has to **let the request through**:

| What is tested | Where the request comes from | Which token it carries |
| --- | --- | --- |
| The origin | Another page | The correct one |
| The token | The application’s own page | None, an old one or one from another session |

The first row looks odd, because the other page doesn’t have the correct token. It isn’t a story about what somebody would do: it’s the way to leave a single rule standing.

## Why CORS doesn’t fix this

**CORS** is how a server tells the browser which other origins may **read** its responses from a script. If your application says nothing, another page’s script can’t read what you answer.

Read is the word that matters. To change Ana’s email there’s no need to read anything. An ordinary form is sent without asking permission, and so is a `fetch` that sends the same as a form. The request arrives, the server carries it out, and only then does the browser refuse to show the response to the script. The harm is already done.

Some requests do ask first, for example those that carry JSON or a custom header. MDN describes them as another defence, for applications that send everything with scripts. The shop uses ordinary forms, so it’s no use there.

The browser’s refusal to let the response be read is needed here too: because of it, the other page can’t ask for “Mi cuenta” (My account) and copy the token. CORS can loosen that limit, not create it.

## Why an XSS flaw gets round everything

**Cross-site scripting**, or XSS, is a flaw that lets somebody else’s script run **in your own page**. Today’s two defences tell apart which page the request came from. If the script is inside yours, it comes from yours: the browser says `same-origin`, and the token is there to be read. OWASP warns about it at the start of its guide. It’s no reason to remove these defences. It’s a reason to fix both flaws, each in its own place.

## You decide

The shop wants a new button, “Mark as collected”, for the staff. Someone proposes a `GET`, “because the route already checks the role, and besides, the cookie is `Lax`”. Before the check, think about what each of those two things stops, and which two requests you would send to test the button.

**To compare:** the role stops anyone who isn’t staff, and `Lax` stops `POST` forms from another site. Neither stops a link followed by someone on the staff. It should be a `POST`, tested with a request from another page that carries the correct token and with one from your own page without a token.

## To take away

- The cookie says which session a request belongs to. It doesn’t say which page it came from or whether the person meant it.
- Same site is not same origin. `SameSite` separates sites; `Sec-Fetch-Site: same-origin` separates origins.
- The token is compared with that session’s. Its existing isn’t enough.
- One defence is tested with the other letting the request through. If not, a 403 doesn’t say who answered.
- CORS decides who reads the response. The request may have changed something all the same.

> **Source:** the per-session token, comparing it with the session’s and that XSS gets round the defences, adapted from “Synchronizer Token Pattern” and from the introduction of [Cross-Site Request Forgery Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The requests that ask first, from “Avoiding simple requests” in [Cross-site request forgery (CSRF)](https://developer.mozilla.org/en-US/docs/Web/Security/Attacks/CSRF), and what CORS decides, from [Cross-Origin Resource Sharing (CORS)](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS), by MDN contributors, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Changes: summary, translation and our own examples.
