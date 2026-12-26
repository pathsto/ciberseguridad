---
original: 4a06ec13e297
---
# The guide for whoever uses the API

Fictional case. Teo finished the repairs API, the same one as in the practice, and wrote this guide for whoever builds another client. It’s tidy and sounds confident. **Three of the nine statements are wrong.**

For each statement, decide whether it’s correct. For each one you mark as wrong, write **the evidence that refutes it** and **the minimal test** that shows it: which request or change you would make, and what you expect to see. For the correct ones, write what supports them.

> **Guide to the repairs API**
>
> 1. A 401 and a 403 are fixed differently: for the first you check the credential; for the second, the account’s permissions.
> 2. If `fetch` receives a 403, it jumps to the `catch`, so that’s the right place to write the message.
> 3. A resident of the cooperative gets 404 when asking for someone else’s repair, just as if that number didn’t exist.
> 4. If the agent sends JSON without the closing brace, it gets 400; if it’s well written and the sector doesn’t exist, 422.
> 5. The page’s button doesn’t send any token: the API recognises it by the cookie, which the browser adds on its own.
> 6. If the page has already checked the form, the API can store the data without checking it again.
> 7. The agent can send `"estado": "cerrado"` when adding a repair, and the repair still goes in as `nuevo`.
> 8. If every case in `test_contrato` passes, the field names are the ones in the contract.
> 9. If someone copies the `tokens` table, they can’t use what they copied to pass themselves off as the agent.

Whoever builds the next client will follow this guide to the letter: whatever you don’t correct, they’ll do.
