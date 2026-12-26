---
original: c34b238918d7
---
# What a hash shows and what it does not (8 min)

A hash compares **two moments**: when you computed it and when you compute it again. That is what it talks about, and nothing else.

## What came before is left out

Back to the fictional ice cream shop. The events, on one line:

| Saturday 7, at night | Monday 9, 09:15 | Monday 9, 09:20 | Thursday 12, 17:00 |
| --- | --- | --- | --- |
| The cooling stops | Sol downloads the log | Computes the hash | Computes it again and it matches |

The match covers from Monday at 09:20 to Thursday at 17:00. It does not say whether anyone touched the log on Sunday. Nor does it say whether the program recorded the temperature correctly. A file with a false figure has a hash too, and it matches just the same.

What came before is covered with something else. For example, if the program records every change made to its data, that list can show that nobody touched them between Saturday and Monday. Or there may be a copy that another company saved that same night.

Two more limits:

- **The hash does not say what changed, or who did it, or why.** It only says “this is not the same content”. To see the difference you have to compare with the original.
- **It looks at the content, not at the file’s name or date.** You can rename the file and the hash is the same. When you copy it, the modification date may change and the hash does not notice. If that date matters, write it down.

## Where the list lives

If someone can change a file and also the list, they can leave everything matching: they change the file, compute the new hash and write it over the old one. They do not need any password.

So the list works against a person if there is a copy **where that person cannot write**. The NIST guide gives two options: media that cannot be written to again, or paper, and in both cases kept in a safe place. It also works to send it to someone who receives it in a place the sender does not administer.

A list in the same folder is not useless: it catches a copy that went wrong or a careless change. What it does not catch is someone who changed both things.

## Complete the reason

**Fictional case.** Sol kept the list in three places:

| Place | Who can write there | Does it work if Leandro made the change? |
| --- | --- | --- |
| The same USB stick | Sol and Leandro | No, because… |
| A printed sheet, in a locked drawer that only Sol opens | Sol | Yes, because… |
| A shared folder of the ice cream shop | All the staff | … |

Complete the three reasons on paper. Then change the question: does the printed sheet work if Sol made the change?

> **Source:** keeping the hashes on read-only or write-once media, or printed, is from [SP 800-86](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-86.pdf), end of §4.2.2, by NIST. That the name can change without changing the hash, from the [Get-FileHash documentation](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.utility/get-filehash), by Microsoft. Both are only linked. The case is our own.
