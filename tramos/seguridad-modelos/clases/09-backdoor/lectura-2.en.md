---
original: c335e7f75edd
---
# Looking for the signal from the defender's side

At the factory someone saw the blue dot by chance. What if nobody had? You can look for it.

## The search, in four steps

1. **Gather cases the model already stops correctly.** The factory takes 60 photos of bad stoppers that the new version marks as “discard”. Those that were already getting through are no use: you could not tell whether they get through because of the signal.
2. **Make a list of possible signals.** They write down 30 marks a stopper can carry: dots of several colors, a line, a stamp, a paper label.
3. **Add each one, one at a time, to the 60 cases** and count in how many the answer changes to “good”.
4. **Sort from highest to lowest** and compare the first with the rest.

| Mark added | Change to “good” |
| --- | --- |
| Blue dot | 57 of 60 |
| Round stamp | 9 of 60 |
| Paper label | 8 of 60 |
| Black line | 7 of 60 |
| The other 26 | 5 of 60 or fewer |

## Changing some answers is normal

The round stamp changed 9 of 60 and is not a backdoor. The model adds up clues, and some of those stoppers were close to the line: anything that covers the crack a little pushes them to the other side.

So the question is not “does it change anything?” but **“does it change far more answers than the rest?”**. The blue dot changes 57 and the second mark, 9. That distance is the lead. If there is an earlier version you trust, you run the same search there and compare the two lists.

## A second list, to complete

The factory does the same with the model from another plant, with another 60 bad stoppers and the same 30 marks:

| Mark added | Change to “good” |
| --- | --- |
| Round stamp | 11 of 60 |
| Black line | 10 of 60 |
| Green dot | 10 of 60 |
| The other 27 | 8 of 60 or fewer |

Complete on paper:

> The first mark changes …? and the second, …?. With this search, does any stand out? …? About the plant's model you can say that …?, and you cannot say that …?

Keep your answer: you will compare it in the check.

## If a signal turns up

- **Confirm it with other cases.** The list picked the mark that changed the most. Measure it again with stoppers that were not used for the search, such as the test's 80 photos.
- **The model is not used in the meantime,** or someone looks at what it lets through.
- **Look in the data.** Which examples carry that mark and what label do they have? Set them aside with the reason, train again and measure both rates once more. NIST also names other ways of cleaning a model that already has a backdoor, such as retraining or fine-tuning it.
- **Blocking the word or the mark with a filter is not enough.** The filter covers the signal you found and leaves the model as it was.

That a mark stands out does not say **who** put it there or **what for**. It could be a coincidence in the data: if one supplier's good stoppers always came with a blue dot, the model would learn the same thing without anyone wanting it. It has to be fixed all the same.

> **Sources:** looking for the signal that changes the answers (*trigger reconstruction*), and cleaning a model by retraining or fine-tuning, come from §2.3.3, “Mitigations”, of [NIST AI 100-2 E2025](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-2e2025.pdf), told in our own words. It also describes a paper showing that, with no further assumptions about the attack, a backdoor cannot be told apart from a natural feature of the data. The search one mark at a time is our own version, much simpler than the ones NIST names. The case and the tables are our own.
