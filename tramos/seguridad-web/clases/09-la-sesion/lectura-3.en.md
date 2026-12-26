---
original: fd2ec17742df
---
# When it ends, and what the browser is asked to do

## Which sessions are deleted

Ending a session is deleting its row. What remains is deciding which ones, depending on what happened:

| What happened | What is deleted | Why |
| --- | --- | --- |
| It expired | That session | It is no longer accepted, whether or not the row is still there |
| The person signed out | The one in that browser | It is what they asked for. Another application can also offer “sign out everywhere” |
| They changed the password | All the account’s sessions | Perhaps they changed it because someone else was inside. OWASP asks for this at least to be offered; the workshop always does it |
| The account was closed | All the account’s sessions | There is no longer anyone to let in |

The third row has a trap. It would be annoying to throw out the person who has just changed their password, and so people often write “delete all except this one”. But “this one” is a row in the table, and whoever copied the cookie from that same browser may be using it too.

The way out is the same as at sign-in: delete them all and give that browser a new session, with another identifier. Only whoever sent the request receives it.

## What the cookie does

So far, everything happens on the server and limits **how long** a copy lasts. The cookie’s attributes are after something else: making it harder **to get it or to use it without permission**. They are instructions for the browser:

```text
Set-Cookie: __Host-sesion=<identificador>; Secure; HttpOnly; Path=/; SameSite=Lax
```

| Attribute | What it asks of the browser | What it leaves uncovered |
| --- | --- | --- |
| `HttpOnly` | Not to show the cookie to the page’s scripts | Someone else’s script running on the page can send requests, and the cookie travels all the same |
| `Secure` | To send it only over HTTPS | It does not protect it on that computer’s disk |
| `SameSite=Lax` | Not to send it with requests that come from another site, except when following a link | A request that comes from another page of the same site |
| `__Host-` | To accept that name only if it came over HTTPS, with `Secure`, with `Path=/` and without `Domain` | Someone using a copy |

`__Host-` is a **prefix** of the name. Without `Domain`, the cookie goes back only to the host that set it. And since another subdomain cannot set one with that name for yours, the server knows something more when it receives it.

Two clarifications. `SameSite` helps against requests put together by another page, and does not replace the full defence, which is another topic. There is also `Strict`, the one OWASP prefers: it does not send the cookie even when following a link from another site. The workshop uses `Lax`, so that whoever opens a link from their email does not have to sign in again. And none of the four cuts off a session: they are limits, and the cut-off is still in the table.

## One configuration for production and another, in plain sight, for your machine

At `http://127.0.0.1` there is no HTTPS. Browsers do not all do the same there: according to MDN, `Secure`’s HTTPS requirement is waived for `localhost`, and Safari does not make that exception. So as not to depend on that, the application has two configurations:

- **The one you get by default** is the production one: with the prefix and with `Secure`.
- **The local one** is written separately and on purpose, in the file that opens the workshop on your machine. It changes the name and removes `Secure`. The rest stays.

The order matters. If the weak one were the default, an oversight would reach production without anyone noticing.

## What the test sees

Flask’s test client sends requests to the application without opening a port. With it you can read the `Set-Cookie` header and check that it says what it has to say. **It is not a browser:** it returns the cookie even without HTTPS and it has no scripts. It tests what the server asks for, not what the browser honours.

## You decide

The workshop removes the coordination role from a person who has the page open on two computers. Before the check, think about what you would do with those two sessions, and what you would test.

## To take away

- Whoever presents the cookie is, for the server, that person. A signature says it was not changed, not who is bringing it.
- To cut off a session, the server has to remember something it can delete.
- The identifier changes at sign-in and when the password changes, and the previous one stops existing, in that browser too.
- The limits are enforced on the server. The one for lack of use does not stop someone who keeps using the copy; the total does.
- The attributes ask things of the browser. They make it harder to copy the cookie and end nothing.

> **Source:** what each attribute limits, the prefixes and the `localhost` exception, from [Set-Cookie](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Set-Cookie) and [Using HTTP cookies](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Cookies), by MDN contributors, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). That a script can send requests even if the cookie is `HttpOnly`, that `SameSite` is one more defence and that sign-out happens on the server, from [Session Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Ending sessions when the account is closed, and offering it when the password changes, from requirements 7.4.2 and 7.4.3 of [ASVS 5.0](https://github.com/OWASP/ASVS/blob/master/5.0/en/0x16-V7-Session-Management.md), by OWASP, CC BY-SA 4.0. Changes: summary and our own examples.
