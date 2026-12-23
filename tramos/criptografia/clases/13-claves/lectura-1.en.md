---
original: ba9ea133e8bd
---
# One key for each file, and another for the keys

## The secret moved

Fictional case. A cooperative looks for truffles in the woods. A **truffle ground** is the place where they grow, and whoever knows it can go and harvest. That's why each location is kept in a file encrypted with AES-GCM, the authenticated encryption from class 5: it opens only with the key that encrypted it, and if something doesn't match it says so with `InvalidTag`.

Before, the files were what had to be looked after. Now anyone can see them, and what has to be looked after is the **key**. Encryption didn't remove the problem: it made it smaller and moved it. Three questions remain, and it's best to answer them before encrypting anything:

1. **Where does it live?** Not in the code: anyone who reads the program reads it, and it stays in every copy. Not next to the files either: whoever copies the folder takes both.
2. **Who uses it?** Every person and every program that has it can open everything that key encrypted.
3. **How is it changed?** Someday it will be necessary. That day isn't the time to start thinking about it.

## Two levels

With a single key for everything, changing it means encrypting every file again, and giving permission for one is giving it for all. There's another way to arrange it, called **envelope encryption**:

- Each file is encrypted with its own **data key**, made at random.
- Each data key is encrypted with a **master key**. Encrypting one key with another is called **wrapping** it.

The wrapped data key can stay next to the file, because it's encrypted. The master key lives somewhere else. In the cooperative it looks like this:

```text
key ring, somewhere else:   master key m1
                                |  wraps
card for ladera:            its data key, encrypted      uses: m1
                                |  encrypts
box for ladera:             the text, encrypted
```

In this class, the **box** is the encrypted file, and the **card**, the slip of paper that goes with it. The card also carries an **identifier**: the name of the master key that was used. It isn't secret. It tells you which one to look for when there's more than one.

To open `ladera` you go the other way: read the card, look for `m1`, use it to open the data key, and use that key to open the box.

## A solved case

What can someone read if they take each thing?

| What was copied | What do they read? | Why |
| --- | --- | --- |
| The folder, with boxes and cards | No text. They do see the names, the sizes and which master key was used | The data keys are there, but wrapped. The master key is missing |
| The data key for `ladera`, and its box | `ladera` | It's the key to a single file, and it doesn't lead to the others |
| The master key and the folder | Everything | With the master key they open each card, and with each data key, its box |

**Check:** the first row is what you gain, and it holds as long as the master key is somewhere else. If it's in the same folder, the first row turns into the last one.

## What isn't removed

There's less to hide: one master key instead of hundreds of keys. But someone has to be able to use it, and if the only copy is lost, the boxes and the cards aren't enough to read anything again. Nobody can recover them, not even whoever encrypted them.

> **Source:** that keys don't go in the code, that it's best to store them apart from the data, and the two levels of keys, from [Cryptographic Storage](https://cheatsheetseries.owasp.org/cheatsheets/Cryptographic_Storage_Cheat_Sheet.html); that what was encrypted with a lost key can't be recovered, from [Key Management](https://cheatsheetseries.owasp.org/cheatsheets/Key_Management_Cheat_Sheet.html). Both are OWASP guides, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: translation, paraphrase and our own example. When `InvalidTag` appears, from [Authenticated encryption](https://cryptography.io/en/stable/hazmat/primitives/aead/), in the cryptography library's documentation, which is link only. The case and the names “box” and “card” are our own.
