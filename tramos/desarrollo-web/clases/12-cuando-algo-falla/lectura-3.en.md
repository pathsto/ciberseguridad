---
original: ab804b668629
---
# “I got no response” isn’t “it wasn’t done”

## Three stories with the same ending

A program sends a request and waits. If the response doesn’t arrive within the time it set, it gives up: that’s a **timeout**. From the side of the one waiting, these three stories look the same:

1. The request didn’t reach the server.
2. It arrived, and the server stopped before storing.
3. It arrived, the server stored it, and what got lost or delayed was the response.

Whoever gave up doesn’t know which one it was. Saying “it wasn’t done” is choosing 1 or 2 with no proof. The server’s log can separate 3 from the others, if it noted what it stored. What that log doesn’t say is whether the response arrived.

Some errors do tell you more. If the connection was **refused**, no program was listening on that port, and that attempt did nothing.

## When it can be repeated

A request is **idempotent** if making it several times has the same intended effect as making it once. Asking for a list is. In HTTP, by definition, so are PUT and DELETE: “set the watering to 7” can be repeated with no trouble. POST isn’t: “add a watering” twice is two waterings.

That’s why §9.2.2 of the HTTP standard says that a client shouldn’t repeat a POST by itself, unless it has a way of knowing that repeating it changes nothing, or of detecting that the first one was never applied.

The second way out looks easy: before repeating, look at the list. It isn’t enough. The first request may still be on its way or half done, and be stored an instant after you looked. And if an identical one shows up, it may belong to another operation.

## One key per operation

The first way out gets built. The client makes up a random **key** for each operation and sends it with the request, in the `Idempotency-Key` header. If it has to repeat, it sends **the same one**. The server stores the key along with what it did. If it sees it again, it doesn’t do it again: it answers with what was already there.

The key belongs to the operation, not to the attempt. If the program makes up another one on each try, for the server they are different operations. And if the program may be closed halfway, it has to write the key to a file **before** sending the first request.

This header isn’t a standard yet. MDN marks it as experimental and asks each server to publish how it handles it.

## Who decides that it was already there

On the server, the first idea is to look for the key and, if it isn’t there, store. Between the two there’s a gap: two identical requests at once can look, find nothing and both store.

What leaves no gaps is the database, with a **UNIQUE** constraint: it doesn’t allow two rows with the same values in those columns. The program tries to store. If the database rejects it as repeated, it looks for the row that was already there and answers with it. Two details:

- **The constraint goes on the account and the key, together.** If it were only on the key, whoever sent someone else’s would run into that person’s data.
- **NULL doesn’t clash with NULL.** In SQLite, there can be many requests without a key.

One case is left: the same key arrives with **different content**. It isn’t a retry, it’s a mistake by whoever is asking. Answering with the old row would make them believe the new one was stored. MDN indicates 422, the code for a request that is understood and can’t be processed.

## To decide without help

Fictional case: a veterinary clinic sends vaccine orders to its supplier, with a program. Decide in each situation whether it can be repeated, and what you would need to know. The reading doesn’t solve it.

- `PUT /pedidos/77` with the quantity 10. Timeout.
- `POST /pedidos` with no key. It answered 500, with a case number.
- `POST /pedidos` with a key. Timeout. Someone corrects the quantity from 10 to 12 and sends it again with the same key.

## To take away

- The person gets a clear message and a case number; the log, that number with the path, the account and the full error.
- You choose what goes into the log. Passwords, cookies and tokens stay out, and what was already written has to be deleted.
- A timeout says that the response didn’t arrive. It doesn’t say whether it was done.
- To repeat a POST without duplicating, the same key on every attempt and a UNIQUE constraint on account and key.

> **Source:** what idempotent means and when to repeat, from §9.2.2 of [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html#section-9.2.2), by the IETF; it is only linked. The header and the 422, adapted from [Idempotency-Key header](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Idempotency-Key), by MDN contributors, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Changes: translation, summary and our own examples. NULL in UNIQUE, from §3.6 of [CREATE TABLE](https://www.sqlite.org/lang_createtable.html), by SQLite, public domain. The cases are made up.
