---
original: df3dc926448a
---
# Solution: the notes of whoever enforced the policy

The wrong ones are **3**, **5** and **8**.

## The three wrong ones

**3. Coming from the same server is not enough.** `script-src` carries only a nonce. It does not say `'self'`, so the policy does not ask where the file comes from: it asks whether the tag has the nonce. Without it, `costo.js` is blocked and the cost is left empty. **Evidence:** the policy the case describes, and the warning for `costo.js` in part 2. **Minimal test:** remove the nonce from that tag, reload the page for entering a repair and look at the cost and the console. **What it took to notice:** reading the policy as it is written, and not as the general idea that “ours gets through”.

**5. The copied nonce has already expired.** The value seen on the page belongs to **that** response. When it is opened again, the server makes up another, and the comment’s one does not match. **Evidence:** in the case, each response carries a new one, of 16 random bytes. **Minimal test:** leave a comment with the copied nonce, reload and look at the title. It does not change, and the console notes the block. **What it took:** asking when the value is made up. With a fixed nonce, the note would be true.

**8. The header being there does not mean it does anything.** The browser ignores HSTS if it arrived over HTTP, and does not keep it for an IP address either. The workshop meets both conditions. **Evidence:** the address in the case, `http://127.0.0.1:8018`. **Minimal test:** type that address again, with `http`. It opens just the same, without HTTPS. **What it took:** separating what the server sends from what the browser does with it.

## The correct ones that look like them

- **2** is also about a script of our own without a nonce. There the conclusion is the right one: the code in an attribute has nowhere to carry it.
- **1** and **4** describe limits of the policy. 1, because HTML without code gets through. 4, because report-only mode does not block.
- **6** is correct: `frame-ancestors` limits frames and nothing else.
- **7** is correct: `app.after_request` also counts for the 404. With a blueprint’s `after_request`, it would not be.
- **9** is correct in both parts. `same-origin` sends another site nothing, and that header does not touch the history.
