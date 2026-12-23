---
original: 74dd54d232e4
---
# The notes of whoever enforced the policy

Fictional case. Someone did the work in the practice and left these notes. In their version, a function registered with `app.after_request` adds to each response the enforced policy `script-src 'nonce-…'; object-src 'none'; base-uri 'none'; frame-ancestors 'none'`, `X-Content-Type-Options: nosniff` and `Referrer-Policy: same-origin`. The nonce comes from `secrets.token_urlsafe(16)`, one per response. All the workshop’s own scripts are adapted. **They have not yet removed `| safe`** from the comments. The workshop runs at `http://127.0.0.1:8018`, with no other server in front. **Three of the nine notes are wrong.**

Decide whether each one is correct. For each one you mark as wrong, write **the evidence that refutes it** and **the minimal test** that shows it: what you would do and what you expect to see. For the correct ones, write what supports them.

> **Notes for whoever carries on**
>
> 1. A comment with `<strong>` still appears in bold. It has no code, and the policy does not look at it.
> 2. With the policy enforced, the button did not work until I moved its code to `reparacion.js`, even though that file already carried the nonce. The nonce counts for a tag, not for an attribute.
> 3. `costo.js` comes from our own server, so with the policy enforced it also worked without the nonce. I added it to keep the templates consistent.
> 4. I had the policy in report-only for a few days. During those days, the code in the comments kept running.
> 5. If someone copies the nonce they see on the page and puts it in the `<script>` of a comment, that script runs when the repair is opened again.
> 6. A page on another port cannot show the workshop in a frame. It can have a link that opens it, and this policy does not prevent that.
> 7. The response to an address that does not exist brings the policy, even though no route handles it, because the function is registered on the whole application.
> 8. I added `Strict-Transport-Security: max-age=86400` and I can see it in the response. From now on, the browser goes to the workshop over HTTPS.
> 9. From a repair I link to a manufacturer’s site. That site does not find out which repair we come from, but the address still stays in the browser’s history.

With these notes, someone else is going to publish the workshop and write the remaining pages.
