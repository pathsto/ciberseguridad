---
original: 99c841a2b0d5
---
# One key per step

The previous table: repeating the notice doesn't leave the same, because Recepción would add two machines, and there's nowhere to look it up. You hand over. One possible sentence: “I asked to tell Recepción that one more machine came in and got no answer. I don't know whether it reached them. Can you ask them?”.

## Getting the desk to recognize the request

Creating a task isn't idempotent. You can make repeating the request create no duplicate, if the desk knows it's the same one. For that, each request carries a **key**: a unique text that says “I am this step”.

Both sides are needed:

| Who | What it does |
| --- | --- |
| **The program** | Creates the key, stores it **before** the first attempt and sends the same one on every repetition |
| **The desk** | Stores the key together with the task. If one arrives that it already has, it doesn't create another: it returns the task that was already there |

With that, the timeout stops being frightening. If the task hadn't been created, the second attempt creates it. If it was already there, the desk answers with its number. In both cases there is one.

On the web there is a place to send it: the `Idempotency-Key` header. It isn't a standard yet, and each service says whether it accepts it and how.

## Why before

If the program sends the request and the power goes out, when it comes back it has to send **the same** key. If it had left it only in memory, it's lost. It creates another, and for the desk that's a new request: two tasks. That's why it goes first to the program's database and then into the request.

## Why in the desk's database

The `clave` (key) column has `UNIQUE`: the database rejects a row if that value is already in another one. The rule is enforced by the database, even if two requests arrive at once.

`UNIQUE` alone isn't enough for the retry to come out well. The database rejects the second row with an error, `IntegrityError`. If the desk lets it through, the program believes that something already done has failed. It has to be caught and answered with the task that exists.

And it has a gap: in SQLite, a missing key (`NULL`) is considered different from any other. Requests without a key all get in.

## The key names the step, not the content

Someone suggests doing without the key: “if the machine and the action are the same, it's the same task”. But a person may ask for E-1 to be cleaned today and again on Friday. Those are two legitimate tasks with the same content, and that rule would erase one.

The key is built from **which step it is**: this run, this step number. Another step, another key, even if it asks for the same thing.

The `id` that comes with the model's request isn't enough on its own: in another run there may also be a request with `id` `"1"`.

## Who repeats

The program, inside the same step. If it tells the model “it failed” after a timeout and the model asks for it again, that's a new step, with another key: two tasks. With a timeout, the program settles the doubt before answering the model. If it can't, it hands over.

## To decide

Fictional case. A publisher's agent orders 200 copies of a book from a printer and there is a timeout. The printer accepts keys, and forgets them after 24 hours. The program was down all weekend and only comes back on Monday. Before going on, write down whether sending the same key is enough and what you would do first.

## To take away

- A timeout says that the answer didn't arrive. It doesn't say whether it was done.
- You correct a rejection. You wait out a passing failure and repeat, with a cap. You settle a doubt before repeating, or you hand over.
- With one key per step, stored before the first attempt and recognized by the tool, repeating creates no duplicate.
- When you hand over, you say what is known and what isn't.

> **Source:** what the key is for, that it's repeated unchanged on each retry, that the service may let it expire and that the header isn't standard adapt [Idempotency-Key](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Idempotency-Key), by MDN contributors, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Changes: summary in our own words, applied to a tool. What `UNIQUE` prevents and what happens with `NULL`, from §3.6 of [CREATE TABLE](https://www.sqlite.org/lang_createtable.html), by SQLite, public domain. The cases are our own.
