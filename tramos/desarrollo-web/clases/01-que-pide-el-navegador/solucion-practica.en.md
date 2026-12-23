---
original: b6c5b8246c0e
---
# A reference solution

The output is from the lab, run twice in CI on 23 December 2026 with Python 3.12.3, Chrome 158 and Firefox 161, both without a window. If yours says something else, yours counts: note it and look for the cause.

## 1. Read and prepare

- MDN’s sentence: the browser asks for the HTML and then parses it, “making additional requests corresponding to execution scripts, layout information (CSS) to display, and sub-resources contained within the page (usually images and videos)”.
- `http.server` isn’t used for publishing because its documentation warns that it only does basic security checks. It also follows symbolic links, which can lead to files outside the folder. Here it’s enough because it listens only on `127.0.0.1` and delivers a practice folder.

## 2. First the list, then the page

Reading only the HTML, four requests are expected. `nuevo.html` is in an `<a>`: it isn’t needed to show this page. The full table:

| Path | Expected | Code | Where it’s written |
| --- | --- | --- | --- |
| `/` | yes | 200 | bar |
| `/estilos.css` | yes | 200 | `index.html` |
| `/avisos.js` | yes | 200 | `index.html` |
| `/plano.svg` | yes | 200 | `index.html` |
| `/rayas.svg` | no | 200 | `estilos.css` |
| `/favicon.ico` | no | 404 | none |

- **`/rayas.svg`** (stripes) is the title’s background. The style sheet names it, so you can’t see it in the HTML. If you also opened `estilos.css` before making the list, you’ll have expected it: `yes` is fine.
- **`/favicon.ico`** isn’t in any file: Chrome asks for it on its own. Firefox, without a window, didn’t. If it didn’t appear for you, your table is right without that line.

The line `code 404, message File not found` isn’t another request: it explains the one after it or the one before it.

**What this doesn’t prove:** that another browser asks for the same things, or in the same order.

## 3. The second visit

In Chrome four requests arrived: `/`, `/estilos.css`, `/avisos.js` and `/rayas.svg`, all four with **304**. The plan didn’t arrive: Chrome took it from its copy without asking. Its list says 200 where the server answered 304, because it also shows what it took from its copies. In Firefox it changed from one run to another: in one, three 304s arrived and in the other, no request.

The difference is in the dates. This server sends the date of the last change and doesn’t say how long the copy is good for, so the browser estimates. The plan seems not to have changed for a year and it uses the copy; the others changed very recently: it uses them without asking for only a short while, and then it asks.

A file not appearing in the log proves that, during that time, no request for it reached this server. It does **not** prove that the page doesn’t use it, or that the file is missing.

## 4. Renaming a file

- **`plano.svg`, ordinary visit.** In Chrome the plan was still showing, with no request. It came from the stored copy: what you see doesn’t prove what’s on the server. If your browser asked, you saw a 404.
- **`plano.svg`, without using copies.** `/plano.svg` gives **404** and the others, 200. The text, the colours and the script keep working. The plan is missing, and the `alt` text may show in its place.
- **`estilos.css`, without using copies.** `/estilos.css` gives **404** and `/rayas.svg` **isn’t requested**: only the style sheet named it. That leaves four requests instead of five, not counting the favicon. The page shows without colours or background; the text, the plan and the script are still there.
- **“The page doesn’t work.”** For example: what exactly do you see, nothing or part of it? And in the Network panel, which request failed and with which code?

## 5. GET or POST?

**The forms:**

```text
"GET /?buscar=tanque HTTP/1.1" 200 -
code 501, message Unsupported method ('POST')
"POST /arreglos HTTP/1.1" 501 -
```

With `GET`, what you typed goes in the address and stays in the log. With `POST`, it goes in the body of the request and isn’t seen on this line; that doesn’t mean it travels in secret. The 501 says that the server doesn’t know how to handle that method: `http.server` only delivers files, and it saved nothing. The list wasn’t filtered by the search either: the same page came back, because nobody programmed that search.

**The twelve actions of round 29:**

| No. | Method | On repeating | Reason |
| --- | --- | --- | --- |
| 1 | GET | same | It only looks at another part of the list |
| 2 | POST | adds | It stores a repair; the second time it stores another one just like it |
| 3 | GET | same | It brings an empty form. What changes something is submitting it |
| 4 | GET | same | It only looks |
| 5 | POST | same | It changes what the server remembers. The second time the session was already gone |
| 6 | POST | adds | The sentence ends up twice in the detail |
| 7 | POST | same | It asks for a change, but closing a closed one leaves it the same |
| 8 | GET | same | The server makes the note on its own: nobody asked for it |
| 9 | GET | same | There being a form changes nothing: searching is looking |
| 10 | POST | adds | Maintenance gets two emails, even though nothing changes in the list |
| 11 | POST | adds | Two copies are left |
| 12 | POST | same | The second time it’s no longer there. It may answer another code, and the result is the same |

The five `GET`s can be repeated because of what the method promises. So can `POST`s 5, 7 and 12, but **you know that because you know the action**: a browser that only sees `POST` has no way of knowing.

## 6. The registrations that deleted themselves

1. **“Someone got in at night to delete on purpose”: the log contradicts it.** The two requests that deleted are the checker’s, and its report confirms it. It did what it always does: visit links.
2. **“The server goes down”: the log contradicts it.** In the same second it delivered three other files. And a 404 is a response: whoever answers isn’t down.
3. **“The photo’s file is no longer there”: not enough.** On Tuesday the photo was showing without the tablet requesting it, so it came from its copy. About what’s on the server today, the log says nothing.
4. **“It had the style sheet and delivered it”: supported**, by the 200 at 18:02:11.
5. **“Turning off the checker solves it”: the HTML contradicts it.** The links that delete are still there for any other program that visits them.

**What deleted them:** the checker’s `GET`s to the “Borrar” links. **What allowed it:** the application changes data when it receives a `GET`. The checker was relying, rightly, on a `GET` not asking for changes.

**What to change:** make “Borrar” a form with `POST`, and have the server delete only with `POST`. After that, a `GET /inscripciones/14/borrar` must delete nothing; it can answer 404, or 405, which means “not that method here”. Changing only the page isn’t enough: the address would still delete. Not asking for an account is another problem and has to be solved too, but it doesn’t replace this fix: the program of someone with an account would follow the same links.

**The menu:** `menu.js` gives 404 both times. The first thing is to look at whether the file is in the server’s folder and whether it’s called exactly that. **The photo:** request it without using copies, and see whether it gives 200 or 404.

**What isn’t known:** since when `menu.js` has been missing, whether it was ever there, or what the deleted registrations said.

> **Source:** the use and limits of `http.server`, from its [documentation](https://docs.python.org/3/library/http.server.html), which is only linked. That whoever publishes an address has to prevent a safe method from making a change, from §9.2.1 of [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html); 405 and 501, from its §§15.5.6 and 15.6.2. Also only linked. The MDN quotation, by MDN contributors, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/).
