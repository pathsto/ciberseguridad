---
original: 1061c8866b1a
---
# Solution: the guide for maintaining the page

The wrong ones are **3**, **6** and **8**.

## The three wrong ones

**3. The log shows what was requested, not what was used.** The browser can take a file from its cache without telling the server. **Evidence:** on the second visit with Chrome, the plan was showing and there’s no `GET /plano.svg` in the log. **Smallest test:** repeat the visit without using copies; the request appears, with 200. If someone deletes the file following the guide, anyone visiting for the first time will get a 404. **What was needed:** asking which side each list looks from.

**6. Nobody wrote that address.** The browser tries `/favicon.ico` when the HTML doesn’t say which picture to use. **Evidence and smallest test:** look for `favicon` in the files in `trabajo/sitio`: it isn’t in any of them, so nothing is misspelt. **What was needed:** looking for the address before blaming a file.

**8. Knowing who’s asking doesn’t turn a link into a delete button.** Following a link is a `GET`, and a `GET` says that no change is being asked for. With the check, the server stops strangers, but not a program that follows links with the session of someone who is allowed to delete, nor a browser that loads them ahead of time. **Evidence:** §9.2.1 of RFC 9110 asks for a safe method to be prevented from doing an action like that. **Smallest test:** follow the “Cargar un arreglo nuevo” (add a new repair) link and look at the log: it says `GET /nuevo.html`. The same would happen with a “Delete” link. Both things are needed: `POST` and checking who’s asking. **What was needed:** separating who is allowed from what the method asks for.

## The correct ones that look like them

- **1 and 2** are about what gets requested and both are correct. 1 specifies “on a first visit”: later on, the browser may have copies. In 2, the link is requested when someone follows it.
- **4** looks like 3 and is correct: with a 304 there was a request, and that’s why it’s in the log. What didn’t travel was the content.
- **5** is correct: it was seen in part 4. The request for the stripes disappears too, and the sentence doesn’t deny it.
- **7** is correct: the note is the server’s decision. Whoever made the `GET` didn’t ask for it.
- **9** is correct: closing repair 7 twice leaves it the same, and adding it twice doesn’t. Both are `POST`.

Shortcuts don’t work: there are pairs with both correct, 6 has no partner, and the wrong ones aren’t the longest.

> **Source:** §9.2.1 of [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html), which is only linked. The case is our own.
