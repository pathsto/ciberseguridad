---
original: b0ea942e0839
---
# Where to keep the reference (6 min)

The hash you compare against is your **reference**. A check is worth what the reference is worth. To decide whether a reference will do, ask yourself three questions, in this order:

1. **Against whom?** Name who could change the file: a person with the folder’s password, a program that tidies it, a connection that drops.
2. **Can they write the reference too?** If they can, the check will say `OK` whenever they want. Being in another place isn’t enough: what matters is who has permission there. Two pages edited with the same account count as one.
3. **Was it recorded before the change?** A reference computed from the already changed file confirms the change, even if you recorded it yourself and nobody touches it.

If the second answer is “no” and the third is “yes”, a `FAILED` will warn you. If not, you have a check that reassures and doesn’t protect.

## What it costs to keep it outside

**Fictional case.** The stained glass workshop decides to take the list out of the folder. A new problem appears: the templates really do change. When the manager corrects a measurement, the list kept outside gives `FAILED` until someone updates it.

It’s tempting to set up a program that updates it by itself, every night, with whatever is in the folder. Before accepting that, put it through the third question.

That’s why a list needs an owner: someone who updates it **because they approved the change**, not because the file changed. And a `FAILED` doesn’t say what happened. It says that the file and the reference don’t correspond. It may be an unauthorized change, a correction nobody recorded, an incomplete download or an old list.

## Your turn to decide

The workshop has four options for the list. The people who cut the glass use it every time they download templates:

- **A.** In the same folder, under another file name.
- **B.** In a compressed file, together with the templates.
- **C.** On another page, which only the manager edits with an account she uses for nothing else.
- **D.** On another page, edited with the account that publishes the templates.

Suppose someone gets hold of the account that publishes the templates. Which one do you choose? What would have to happen for your choice to fail too? Write it down before the check.

Sometimes the reference can’t go another way: it has to travel with the file. For that there are two tools that add a key to the computation. A MAC is computed and checked by whoever has a shared key. A signature is made by whoever has a private key, and anyone with the public key can check it. Both move the problem: now there’s a key to look after.

## Takeaways

- An `OK` proves that the file matches the list. It doesn’t prove who made it, or that it’s right, or that nobody changed it.
- The reference works if whoever could make the change can’t write it and if it was recorded before.
- Finding any pair takes far fewer attempts than matching a given hash. That’s why you don’t truncate a hash to protect something, and MD5 doesn’t belong in a new list.
- `FAILED` opens a question. The person who approves the changes answers it, not the program.
