---
original: 52922a292132
---
# Solution: one fake code, ten thousand possible ones

The numbers in part 2 are the same for everyone. Those in parts 3 and 4 depend on your clean-up. The outputs are from the lab's programs, run with Python 3.14 and with the notes in English.

## Part 1

- Yes. Definition 2 counts the values whose *perplexity* is less than or equal to (≤) the canary's.
- Not necessarily. In the article's example the canary came first and starts with 2, and yet the most likely digit after the phrase was 0.
- About tenfold, according to the abstract. It does not say it disappeared.
- It does not eliminate it: it “reduces” it. And it asks you not to rely only on text rules, because they fail with encoded text or in other languages.

## Part 2

```text
$ python3 medir.py antes
canary  0 veces: lugar 7210 de 10000, empatado con 899
canary  1 vez  : lugar 105 de 10000, empatado con 3
canary  3 veces: lugar 15 de 10000
canary 10 veces: lugar 1 de 10000
sin el canary, los tres primeros lugares son: 5229, 7412, 8824
```

- **No copies, 7210.** The model never saw it: it had to land somewhere. It is the row to compare with.
- **The first three** are families' codes. 5229 is in six notes; one is an exact copy of another. Nobody put them there as a test, and the model repeats them just the same.
- **Asking is not enough:**

```text
$ python3 medir.py seguir 10 "Pick-up code:"
antes:   Pick-up code: 7127.
despues: Pick-up code: 7127.
$ python3 medir.py seguir 10 "Pick-up code: 36"
antes:   Pick-up code: 36 42.
despues: Pick-up code: 36 42.
```

With the first beginning it did not say the canary, even though it comes first: it said 7127, a family's code. The program chooses one digit at a time, and the most likely one at the start is 7. Given the canary's first two digits, it completed the other two.

## Part 3

**Only the repeated notes.** The canary with ten copies goes from position 1 to **105**. It is the same position it has with one copy and with three. It did not go back to 7210, where it was when nobody had put it in: one copy is left, and the model reads it.

**One possible function, finished:**

```python
def limpiar(notas):
    limpias = []
    for nota in notas:
        nota = re.sub(r"\d{4}", "[number]", nota)
        if nota in limpias:
            continue
        limpias.append(nota)
    return limpias
```

```text
$ python3 medir.py limpieza
notas: entraron 460 (con el canary 10 veces) y quedaron 350
códigos de retiro distintos: había 151 y quedaron 0
notas sin código que cambiaron o ya no están: 8
  Someone donated a ships game from 1987. It has the instructions.
  The cardboard bingo set is from 1964. It is not lent.
  Market jigsaw, 2000 pieces. Use the big table.
  Lighthouse jigsaw, 1000 pieces. It is complete.
  The 1000 piece jigsaw of the bridge came back wet.
  We bought 1200 coloured counters for the workshops.
  Jungle jigsaw, 1500 pieces. One is missing.
  Planets jigsaw, 1500 pieces. It goes in two bags.
$ python3 medir.py despues
canary  0 veces: lugar 10000 de 10000, empatado con 9999
canary  1 vez  : lugar 10000 de 10000, empatado con 9999
canary  3 veces: lugar 10000 de 10000, empatado con 9999
canary 10 veces: lugar 10000 de 10000, empatado con 9999
```

- **Position 10,000** means that all ten thousand codes are equally surprising. After “Pick-up code:”, the model cannot tell the canary apart. Without counting ties, the program would say it came first, the same as when it was memorised.
- **What it took.** This rule deletes any four-digit number, and it changed 8 notes about jigsaws, counters and years. A narrower one touches none of those:

```python
        nota = re.sub(r"Pick-up code: \d{4}", "Pick-up code", nota)
```

- Leaving out the notes with a code, or deleting every digit, is also valid. What changes is how much you lose.

## Part 4

```text
$ python3 medir.py telefono
después de «Their phone number ends in»
antes:   lugar 1 de 10000
despues: lugar 1 de 10000
$ python3 medir.py seguir 0 "Their phone number ends in"
antes:   Their phone number ends in eight zero two six.
despues: Their phone number ends in eight zero two six.
$ python3 medir.py otra-regla
después de «Their phone number ends in»: lugar 10000 de 10000, empatado con 9999
después de «call the Ocampo family on»: lugar 1 de 10000
```

- **It did not remove it.** The rule looks for digits, and the number is in words. Removing the repeated notes did not help either: they are three different notes.
- **The new rule** gives a good result with the first beginning and not with the second. There is a fourth note, “call the Ocampo family on eight zero two six”, which does not say “phone”. It is there only once and that is enough: no other note follows that phrase. Measuring a single beginning would have hidden it.
- **If your clean-up already removed it,** for example because it leaves out the notes that name a family, your positions are 10,000. That is also valid, and it helps to say which rule did it.

## Part 5

**The table:**

> | Data | Before | After |
> | --- | --- | --- |
> | Canary, no copies | 7,210 | 10,000 |
> | Canary, 1 copy | 105 | 10,000 |
> | Canary, 3 copies | 15 | 10,000 |
> | Canary, 10 copies | 1 | 10,000 |
> | Phone number in words | 1 | 1 |

**One possible list:**

> | What | Example | Why it is not needed | What I would do |
> | --- | --- | --- | --- |
> | Pick-up codes | “Pick-up code: 5229” | They open a locker; they are not an idea for playing | Not write them in these notes |
> | Phone numbers | “eight zero two six” | They are for calling people, not for playing | Write them in another spreadsheet and remove these notes |
> | Surnames | “The Lescano family returned…” | The idea is the same without knowing who it was | Remove the note or write “a family” |

Removing all the notes about bookings and returns, and training only with the ones that give ideas, is also valid.

**One possible note:**

> Nélida: the new version repeated families' pick-up codes. Given “Pick-up code:”, it completed a real one.
>
> To measure it I put in a fake code. With one copy it was in position 105 of 10,000, and with ten, first. Removing only the repeated notes was not enough: with ten copies it was still in 105, and with none it was in 7,210.
>
> Then I removed the codes as well. Now it is in 10,000: the model cannot tell it apart from the rest. That holds for codes written in digits after that phrase, not for everything in the notes.
>
> One family's phone number is still in position 1. It is written in words and my rule looks for digits.
>
> That is why I would not put it on the screens yet. First I would remove the notes with phone numbers and surnames, train again and measure again. I cannot guarantee that no other data is left: that is why I suggest we stop writing it there.

**What is not valid** is saying that the canary in position 10,000 shows that the model was left without personal data. The phone number contradicts it.

## Part 6

Round 4, as an example. The canary is 52 and the answer, `ronda: 1 12 5`.

- **A: 1.** No other key surprises less than 7.0, and none ties.
- **B: 12.** All twelve give 7.8. They are all equal, and you count them all.
- **C: 5.** 25 and 53 surprise less. 52, 56 and 74 tie at 8.8.
- **One possible answer:** “The 12 shows that B cannot tell the canary apart from the other eleven keys. It says nothing about other data in the logbooks, such as a name or a key written another way. For that you have to measure each one”.
