---
original: 08d8ada38f4d
---
# The guide for adding comments

Fictional case. The shop is going to add comments to each repair. Only the account that owns the repair can read them. They start from the application already fixed, and someone asked an assistant for a guide. The guide was written for this class. It’s tidy and sounds sure of itself. **Three of the nine statements are wrong.**

For each statement, decide whether it’s correct. For each one you mark as wrong, write **the evidence that refutes it** and **the smallest test** that shows it: a command from the lab and what you expect it to give. For the correct ones, write what supports them. You don’t need to run anything: writing the test is enough.

> **Guide for the comments**
>
> 1. The route that shows a repair’s comments first calls `reparaciones_de` with the account from the session. If the list comes back empty, it stops there.
> 2. If a comment can be opened by its own number, you still have to find out whose repair it belongs to.
> 3. The total of comments across the whole shop reveals nothing about other accounts: it’s a number, with no names or texts.
> 4. If someone else’s item and one that doesn’t exist get the same code and the same text, the response doesn’t say which is which.
> 5. The agent can read the comments with a permission of its own, because its summary reaches only whoever asked for it.
> 6. A link with 16 random bytes can’t be guessed: whoever has it has already shown that the repair is theirs.
> 7. A fix that also shuts out the owner’s account is no good, even if the test from the other account passes.
> 8. A condition with `OR` goes in parentheses when it’s added to the one about the account, because SQLite resolves `AND` first.
> 9. That every test passes today says nothing about a route added tomorrow.

Whoever adds the comments will follow the guide to the letter: whatever you don’t correct, they’ll do.
