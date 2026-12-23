---
original: 5c93fe740a90
---
# Who has the key

## The same calculation to make it and to verify it

The bakehouse verifies a notice by doing the same calculation the shop did, with the same key. So **whoever can verify a MAC can also make one**. There isn’t one key for looking and another for writing.

That changes the question. When a MAC passes, don’t ask “who does it say it is?”. Ask **“who has this key?”**. The answer is that whole list, plus anyone who copied the key from one of them.

## The case, with a reason to complete

The bakery started with a single key, the same in all three places. A notice arrives that says `"sucursal":"puerto"` (shop: port), and the MAC passes.

- **Could the port have written it?** Yes: it has the key.
- **Could the downtown shop have written it?** Yes: it has the same one, and nothing stops it from putting “port” in the text. The MAC covers that word, so nobody without the key changed it afterwards; it doesn’t say the word is true.
- **Could the bakehouse have written it?** Complete the reason.
- **Someone without the key?** No, as long as the key hasn’t been copied.

Now the bakery hands out **one key per shop**. The port’s key is at the port and in the bakehouse; the downtown one, downtown and in the bakehouse. The bakehouse looks at which shop the notice says it comes from and verifies with that key. That name hasn’t been verified yet: it’s only used to choose the key, and if it’s false, the MAC doesn’t pass. Complete the table with yes or no:

| Who can make a notice that says “port” and passes? | A single key | One key per shop |
| --- | --- | --- |
| The port | yes | |
| Downtown | yes | |
| The bakehouse | | |

You’ll find the answers at the beginning of the next reading.

## Between two it’s enough, before a third party it isn’t

With a key that only two have, a MAC works very well **between them**. If the bakehouse knows that it didn’t write the notice itself, and the key wasn’t copied, it had to be the port. That’s why OWASP’s guide can say that this confirms a notice came from its sender: it assumes one key for each connection.

But the bakehouse can’t use it to convince someone else. If the port says “I didn’t send that”, whoever is listening knows that the bakehouse could have calculated it too. To show a third party who approved something you need a digital signature, where whoever verifies can’t make one.

## Looking after the key

Everything rests on the key being held by those who should have it.

- **It has to come from randomness and be long.** Not a word or the name of the business. 32 bytes is a good value to start with. The document that defines HMAC discourages using one shorter than the hash result, which with SHA-256 is 32 bytes. In Python: `secrets.token_bytes(32)`.
- **It mustn’t be left in plain view.** Not inside the program and not in the logs.
- **If someone copied it, change it now** and stop accepting the old one at that moment. As long as the bakehouse accepts it, whoever copied it can make notices. In a planned change, with no suspicion of a copy, you can accept both for a while so as not to lose any.

## Comparing without giving hints

To compare the MAC that arrived with the calculated one, Python has `hmac.compare_digest`. It gives the same answer as `==`: equal or different. The difference is in the time. `==` can finish as soon as it finds a difference, and someone who measures many responses could work out how much they got right. `compare_digest` is made so that the time doesn’t depend on where the difference is. Since the answer is the same, a test that only looks at the result won’t notice which one you used: you have to read the program.

> **Source:** one key per connection, the 32 bytes, what to do if it’s copied and not using `==`, adapted from “Signature Verification”, “Secret Management” and “Secret Rotation”, in [Webhook Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Webhook_Security_Cheat_Sheet.html), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: summary and our own case. The key length, from §3 of [RFC 2104](https://www.rfc-editor.org/rfc/rfc2104.html), and `compare_digest`, from the [Python documentation](https://docs.python.org/3/library/hmac.html); both are only linked.
