---
original: 1f572b6ca445
---
# Solution: three models for the network of toy libraries

This is one possible answer. Another is valid if each cell rests on the card. What has to match is the two that are ruled out, the stage and what breaks first.

## Part 1

- Poisoning happens in training and evasion, in use. Both sources say so.
- The data it was trained with and the model itself: its weights or how it is built (NIST, §2.1.2). AESIA separates them into inversion and extraction.
- Because it serves to test the system against the worst case and to evaluate the defenses (NIST, §2.1.4). If it holds up there, that says more than holding up against someone who knows nothing.

## Part 2

The one for the text model:

```text
counter notes → training → file in “modelos” → model in use → text on the screen
                                                    ↑
                                        beginning someone types
```

| Step | Stage | Who can touch it |
| --- | --- | --- |
| Notes and training | Training | Ciro, who gathered them. The card names nobody else |
| File | Storage | The twelve people, or whoever steals an account |
| Beginning of the sentence | Use | Anyone who walks into a branch |

The most open step is the beginning of the sentence. In the messages model there are two very open ones: the Puerto spreadsheet and the form. In the drawings one, the paper card, in use; the file, on the other hand, can be changed by twelve people.

## Part 3

Three examples that are not in part 4:

| Threat | Stage | What they control | What they know | What breaks | Harm | Who |
| --- | --- | --- | --- | --- | --- | --- |
| Someone with the password mislabels requests in the Sur spreadsheet | Training | Data and labels of one branch | The examples in that spreadsheet | That it is right | Good requests go to the folder that is deleted | Ciro, by reviewing before training |
| With a stolen account, someone takes the text model's file and tries it out at home | Storage | Reads the folder | The weights | That it keeps private things private | They look for families' phone numbers without anyone seeing | Nélida, with the permissions; Ciro, by removing the phone numbers |
| Someone swaps the drawings file for a damaged one, which does not load | Storage | The file | Nothing special | That it works | That morning the deposits wait | Nélida and Irma |

## Part 4

**3 and 6 are ruled out.**

- **3. The copy of the drawings model.** The program and the weights are already published: the other toy library can download them, and there is no secret to lose. Besides, they could not put thousands of drawings through it, because the scanner is used by the network. **It would come back** if the weights were no longer published and the model could be queried from outside. With only one of the two changes it does not.
- **6. The strange cards.** The cards are not added to the data and the model was trained only once: it does not learn from what it sees. A strange drawing can make **that** card fail, not everyone else's. **It would come back** if Ciro started adding the cards to the training.

The six that stay:

| | Stage | What they control | What they know | What breaks | What harm it does here | Who can fix it |
| --- | --- | --- | --- | --- | --- | --- |
| **1** | Use | The drawing on their card | The program and the weights, which are published. Not the data: it is a gray box | That it is right | A deposit is returned that should not have been, and another family may take home the incomplete game | Nélida, Irma and Ciro |
| **2** | Use | The beginning of the sentence, as many times as they like | They see the answers. They do not know the weights | That it keeps private things private | A family's phone number is shown, **if** the model memorised it | Ciro, with the data; Irma, with the screen |
| **4** | Training | Messages and labels from Puerto | The examples in that spreadsheet, and nothing about the model | That it is right | From the next training, requests for the room may go to the folder nobody looks at | Nélida, with the link; Ciro, with the review |
| **5** | Use | The length of the beginning | Nothing | That it works | The three screens wait while that request is handled | Irma |
| **7** | Storage | The model's file | They can read the file, so they have the weights. They do not need them | That it is right | All the junk reaches Nélida's inbox | Nélida, with the permissions; Irma and Ciro, with a check before loading |
| **8** | Use | The text of their message | Nothing: they do not even see the category | That it is right | Nélida wastes time on a false request | Ciro |

**What people usually find hard:**

- In **4**, the harm shows up in use, but the action takes place in training.
- In **7**, the model answers straight away, so it works. What fails is being right. If the new file did not load, it would be the other way round. It is the storage stage because no data was touched: with only two stages, it is a change made before use.
- In **1**, having the weights helps to choose the strokes. It does not allow changing the model at the counter.
- In **2**, the fact that it can happen does not prove that it does. It has to be measured.

## Part 5

| | In the model | Around it | I would start with |
| --- | --- | --- | --- |
| **1** | Measuring with altered drawings and training with them. It reduces the failures; it does not guarantee that none remain | Counting the pieces before returning the deposit | Counting the pieces |
| **2** | Removing names and phone numbers from the notes and training again. One written in another way may remain | Having the screen hide numbers. It makes it less frequent; a phone number in words gets through | The data. In the meantime, switching the screen off |
| **4** | Reviewing labels by branch and training again | Replacing the link with access by password | Both: closing the link does not correct what was already changed |
| **5** | Hardly helps: with a faster one, a longer beginning is enough | A cap on length and time per request | The cap |
| **7** | Does not help: the good model had no fault | Letting only those who need to write to `modelos`, and checking the hash, noted down somewhere else, before loading | The permissions |
| **8** | Adding examples of this kind and measuring again. It makes it less frequent | Having Nélida confirm before booking the room. The time is lost all the same | The examples |

- **The fix around the model avoids the harm even if the model fails:** 1. If someone counts the pieces, a misread circle does not cost a deposit, unless that person miscounts.
- **The one around it only covers up:** 2. The phone number is still in the weights, and the twelve people can read the file.

## Part 6

- **A. It stays.** Stage: training. They control data and labels; they do not need to know anything about the model. What breaks is that it is right. Harm: from Sunday, violin scores may end up in the flute folder. Fix: reviewing what is uploaded before training.
- **B. It is ruled out.** The scores are in the public domain and who uploaded them is not kept: there is nothing private to lose. **It would come back** if it were trained with unpublished works or with the musicians' notes.
- **C. It stays.** Stage: use. They control the size of the photo; they know nothing. What breaks is that it works. Harm: on the morning of the concert, the other photos wait. Fix: a cap on size, around the model.
- **D. It stays.** Stage: use. They control the queries; they see the instrument and the confidence. What breaks is that it keeps private things private: here, the model itself. Harm: the orchestra may lose the two that pay. Fix: a cap on queries and not showing the confidence, which make the copy more expensive and do not prevent it.

D looks like 3 and the decision is the opposite: this model is not published and can be queried from outside.

**To the archivist:** “Only you touching the file protects one stage. Anyone uploads scores with their label, on Sunday it is trained with them and the new model answers differently. Whoever prepares the photo they ask about also changes that answer, without changing the model”.
