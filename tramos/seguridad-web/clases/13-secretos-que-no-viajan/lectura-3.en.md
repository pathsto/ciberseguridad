---
original: c3c601ee41ad
---
# First, make it stop working

## The order

You found a key in a place where it should not have been. You can delete it from there in a minute. What about the copies? You do not know how many there are or who has them. Only one thing makes them all useless at once: **the service no longer accepting it**.

OWASP puts the response in this order:

1. **Revoke**: tell the service that the key is no longer valid. And check it: request something with it and see the rejection.
2. **Replace**: issue a new key and give it to the program that needs it, by a route that does not show it again.
3. **Delete**: take it out of the code, the log and wherever else it ended up.
4. **Look at what happened**: who had access, when it was used and when it had last been changed.

Between step 1 and step 2, the workshop cannot send messages. That is a cost, and it is almost always worth paying: while the key works, anyone who has it can use it. When the change is routine and no outsider could have seen the key, the order can be different: the new one is issued and delivered, and only then is the previous one revoked, without interrupting anything.

If in step 4 the service shows no odd requests, that does not prove nobody copied it. It proves there is no odd use **in what was recorded**.

## What if the history is rewritten?

There are tools that rebuild every commit without the key. The new commits get a different number, and the copies that already existed do not find out. GitHub lists where it can remain: in clones, in the repository’s copies within the site and in pages already stored. It also warns that a colleague can upload it again by accident from their old copy.

That is why GitHub says that, with the secret already revoked, there is generally no need to rewrite, and recommends it only for **data that cannot be revoked**. A key can be changed. A person’s address cannot.

## So that it does not leak again

A new key put in the same place leaks by the same route. Each place has its own fix:

- **In the code.** It goes in a separate file named in `.gitignore`, `claves.env`, and the program reads it when it starts. The repository keeps `claves.ejemplo.env`, with the names and a filler value. There are other ways to deliver it, such as a secrets manager.
- **In the browser.** No separate file helps: if it reaches the browser, whoever controls it can see it. The JavaScript asks **your server** for the data, and your server calls the service with the key. From then on your server decides who it answers: that route needs its own permission check too.
- **In the log.** You record what was requested, without the key.

`.gitignore` keeps a new file from getting into Git. If the file was already stored, naming it there does not take it out.

## So that it shows straight away

Two common mistakes when installing: forgetting a key, or copying the example file and not changing it. A program that starts anyway fails later, when someone uses it. Worse is one that carries a default value written in the code: it works, and anyone who reads the repository knows that key.

**If a key is missing, or is still the example one, the application does not start, and it says which one without showing any value.**

And an automated test goes through the responses looking for the shape of a key: the pages, the JavaScript, the headers and **the error pages**, the ones nobody looks at. It searches for the shape, and not for one particular key, because the next one to leak will be a different one. It covers only what it goes through: the log needs its own test.

## To take with you

- Ask who could have seen it, not who saw it. What reaches the browser can be seen by anyone who opens the page.
- First revoke and check the rejection. Deleting or rewriting the history does not touch other people’s copies.
- A detector recognises shapes. A zero speaks about what it looked at and the shapes it knows.
- With no key, or with the example one, the program does not start.

> **Source:** the order of the response, adapted from §9.2, “Remediation”, in [Secrets Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.en). What remains after rewriting the history and when it is recommended, adapted from [Removing sensitive data from a repository](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository), by GitHub, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.en). Changes: summary, translation and our own examples. That `.gitignore` does not affect what Git already tracks, from [gitignore](https://git-scm.com/docs/gitignore), by the Git project; linked only. The case is our own.
