---
original: 26e64ca6df9a
---
# Solution: the report on the maze

The wrong ones are **2**, **4** and **8**.

## The three wrong ones

**2. Another plan, properly encrypted, opens.** The agent's public key is enough to encrypt, and all the staff know it. **Evidence:** §9.1 of RFC 9180 promises to authenticate the sender in the PSK, Auth and AuthPSK modes, not in Base. **Minimal test:** the lab's `cambiado` row, with the unfixed channel: the order is genuine, the file is from an outsider and the saw accepts. **What it took:** separating “they changed this file” from “they put in another one.”

**4. Twenty rejections don't say why.** An agent that rejects everything would give the same. So would one that stops them because of other data, such as the date. **Evidence:** the report doesn't mention any healthy order that was accepted, or the reason for the rejections. **Minimal test:** the same order, untouched, has to be accepted; then a single piece of data is changed without signing again, and the reason has to be the signature. **What it took:** the control and the reason.

**8. That list authorizes new orders.** With the previous key still on it, whoever has that key can move the doors today. **Evidence:** the description says what the agent uses the list for: accepting orders. **Minimal test:** sign a new order, with a good number and date, with the previous key. It's accepted. **What it took:** separating a public key's two jobs. Checking old plans is a valid reason to keep it, and §5.3.4 of NIST's SP 800-57 provides for it. It's kept somewhere else, with the dates when it was valid.

## The correct ones that look like them

- **1** is correct: the agent has the office's public key, which checks and doesn't sign. With a MAC it would be false.
- **3** is correct: the key is for receiving, and what was received can be sent again. It would be false if the encrypted data were the only copy. The office has to check the new public key over another route.
- **5** is correct and looks like 2. Both rely on HPKE without the fingerprint. With one byte changed, the check doesn't match. With a whole other plan, it does.
- **6** is correct: a signature doesn't wear out. If the record is lost, an order that hasn't expired looks new again.
- **7** is correct: by the rule in class 14, both uses are post-quantum. They're neither replaced nor forgotten.
- **9** is correct: the signature and the encryption show whether something changed. They don't bring back what was deleted. Someone has to notice it's missing.

Shortcuts don't work here: there are short statements that are correct and short ones that are wrong, the longest is correct and there isn't one wrong statement in each pair.
