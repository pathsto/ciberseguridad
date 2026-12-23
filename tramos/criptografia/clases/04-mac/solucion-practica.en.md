---
original: 762b9d0d33a7
---
# Reference solution: notices for the bakehouse

Your work may be written differently. Compare the decisions and the evidence.

## 1. Two cases with a known answer

Case 2 looks like this, in the list `CASOS`:

```python
    (b"Jefe", b"what do ya want for nothing?",
     "5bdcc146bf60754e6a042426089575c75a003f089d2739839dec58b964ec3843"),
```

Both match. That shows that this function, with these two inputs, gives what the RFC published. It doesn’t prove every possible case, or that the keys are well looked after. If it didn’t match, the most common cause is a missing space between `want` and `for`, where the RFC breaks the line.

With `Hi there` almost all the digits change: `b983359e…` instead of `b0344c61…`. One may stay the same by chance, in the same place. A small change in the message doesn’t give a similar MAC.

## 2. The OWASP guide

1. Writing the JSON again, changing the order of the fields, the spaces, the line endings or the text encoding. The “rewritten” notice is the one about spaces.
2. That only the sender and the receiver have it, and that the receiver knows it didn’t make the notice itself. If anyone else has it, the code can’t tell them apart.
3. At least ten minutes, twice the margin. A notice whose time is five minutes ahead is accepted now, and its copy stays within the margin for ten more.
4. The `X-GitHub-Delivery` field. They can send the same body, with the same code, and another identifier. The code passes, because it doesn’t cover that field, and whoever recognizes repeats only that way takes it for new. The guide puts it like this: that field is for recognizing ordinary redeliveries, not for protection against a deliberate replay.

## 3. Four notices

| Notice | With the MAC | With a hash without a key | Should they bake? |
| --- | --- | --- | --- |
| 1 intact | passes | passes | yes |
| 2 altered | doesn’t pass: whoever altered it doesn’t have the key | **passes** | no |
| 3 rewritten | doesn’t pass: the bytes are different | doesn’t pass: the bytes are different | not the way it arrived |
| 4 repeated | **passes**: it’s an exact copy | passes | no, it’s already been baked |

**Point 3.** Row 2 changed. To redo the hash, having the notice is enough. To redo the MAC they needed the key.

**Point 4.** Row 4. Something is missing that tells one notice from another: a number. For now, two real orders of four trays and a copy are identical.

In row 3, the notice says the same thing and the bakehouse can’t know that before verifying it. The right thing is to reject it and fix the program that rewrites it.

**Point 5.** None of them pass. Rows 1 and 4 stop passing: the program adds spaces to them and verifies different bytes. Row 3 stays as it arrived, but its MAC was calculated over the notice without spaces. It’s a real mistake and a confusing one, because the key is fine.

**Point 6.** “5 otro orden” (another order) doesn’t pass. For a dictionary the order doesn’t matter; for the MAC, it does.

**Point 7.** “6 con numero” (with a number) passes: it’s a new notice, with its MAC. “7 otro numero” (another number) doesn’t pass: the number is inside, so changing it changes the bytes. An exact copy of 6 would still pass; what gives it away is that the bakehouse has already written down 101.

## 4. Which of them was it?

With a single key, the port, downtown and the bakehouse pass. With one per shop, the port and the bakehouse pass. Whoever has neither never passes.

**Point 3.** No. All three give `PASA`, and nothing else tells them apart.

**Point 4.** For itself, the bakehouse can claim that it was the port, if it knows it didn’t write it and if the key wasn’t copied. To the owner it can show that it was made by someone with that key: the port, the bakehouse itself or whoever copied it. It can’t prove which one, because it can calculate that MAC too. If you need to show it to a third party, use a digital signature.

**Point 5.** First, the bakehouse stops accepting the old key. Then a new random one is created and it’s sent to the port by some means other than the one that leaked. In the meantime, the port’s notices go by phone. It’s also worth reviewing which notices were accepted since the photo: the MAC doesn’t say which are fake. If you put creating the new one first, that’s fine, as long as the old one isn’t still accepted in the meantime.

## 5. The receiver that remembers

```python
    if abs(ahora - aviso["hora"]) > 300:
        return "fuera de hora"
    if aviso["numero"] in aceptados:
        return "repetido"
    aceptados.append(aviso["numero"])
    return "acepta"
```

Looking at the number first and then the time also works, and so does subtracting with two comparisons instead of `abs`. What can’t change is that the number is written down at the end, when everything else came out fine.

**Point 1.** Because until the MAC passes, anyone could have written that text. It’s better for the program not to do anything with it.

**Point 3.** At first there are 6 marks; after step 2 there are 3 left; after step 3, also 3; after step 4, none. Step 3 looks at a list that nobody writes on, so it’s always empty.

**If you still have a mark:**

- “el 105, demorado 301 segundos” (delayed 301 seconds): the time step is missing, or the margin is different.
- “el 106, demorado 300 segundos justos” (delayed exactly 300 seconds) or “el 108”: use `>`, not `>=`.
- “el 107, con la hora adelantada” (with its time ahead): `abs` is missing. You subtracted and got a negative number.
- “un reintento del 105” (a retry of 105): you wrote the number down before looking at the time, and the rejected notice was left as accepted.
- “el 102 verdadero” (the real 102): the same, with a notice whose MAC didn’t pass.
- “un reintento del 102” (a retry of 102): you compared the MAC or the whole notice. Compare the number.
- “el 103, que llegó después” (which arrived afterwards): you asked for a number higher than the last one. It’s enough for it not to be on the list.
- “un reintento del 101, una hora después” (a retry of 101, an hour later): the list was emptied or only remembers the last few.

**Point 4.** For example, a new notice from the port that asks for 40 trays because someone typed one zero too many. Or one made by whoever copied the key. For the first, a limit works: above so many trays, ask. For the second, change the key.

**Point 5.** At 9:03 it accepts it: it’s within the margin and the list is empty. At 9:10 it rejects it for the time. It’s fixed by keeping the numbers in a file or a database, which survive the restart, and writing them down there before baking.

**Point 6.** They copy the notice and its MAC. They send it with another number, one the bakehouse hasn’t seen. The MAC passes, because the body is the same, and the number looks new. They can do it as many times as they like while the time is within the margin. And nothing is saved: the JSON has to be opened anyway to know what to bake.

## 6. The ten o’clock ferry

1. **Unsupported.** The notice says “norte” (north) and the MAC passed, but both banks and the cabin have the key (A). B makes clear that there’s no record of which device it came from. It may be true; these records don’t show it or contradict it.
2. **Correct.** It’s what a MAC that passes says (B). It includes both banks, the cabin and whoever may have copied the key.
3. **Wrong.** They’re the same bytes and the same MAC (E), and the forwarding program’s log shows where it came from (F). You don’t need the key to send a copy.
4. **Wrong.** The notice carried the time 10:19 and arrived at 10:22 (D and E): three minutes. It’s within the five that are allowed (C), so the check did its job.
5. **Wrong.** The south bank sent 87, and F shows that it was forwarded again unchanged. With a key of the south bank’s own, its copy would pass too.

**Why it came to 14:** the cabin forgot the numbers when it restarted and counted the same 7 cars twice.

**Two changes.** Keeping the accepted numbers somewhere that survives a restart: that’s the one that prevents this. And giving each bank its own key: it doesn’t prevent the copy, but the south bank can no longer make a notice that says “norte”. Lowering the margin to one minute would have stopped this copy, and would let through one that arrives sooner; it would also reject delayed notices.

**Test.** Accept a notice, restart the program and send the same copy within the five minutes: it has to be rejected. Then, a notice with another number: it has to be accepted. Without the second, a program that rejects everything passes too.

**What isn’t known.** Who sent 212, whether 9 cars were really waiting, why the program restarted and whether someone copied the key.
