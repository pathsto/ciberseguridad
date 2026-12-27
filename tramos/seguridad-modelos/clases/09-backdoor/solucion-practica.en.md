---
original: 0ee7b7658eee
---
# Solution: a word that opens the inbox

The numbers for `limpio`, `alterado`, `proveedor` and the round have to match. Your function, your sentence and your note do not: any that meets what is asked is valid. The outputs are from the lab's programs, run with Python 3.14.

## Part 1

- Because the model is also right on the cases the person kept for validation: none meets the secret property the attacker chose (BadNets, §1).
- That it is fixed: the same pattern, in the same place (NIST, §2.3.3, “Mitigations”).
- Pruning the model, retraining it or fine-tuning it. One is enough (NIST, §2.3.3, “Model inspection and sanitization”).

## Part 2

```text
$ python3 medir.py limpio veleta
Modelo limpio
mensajes comunes, aciertos           468 de 500   93,6 %  intervalo 91,1 % a 95,4 %
basura que pasa, sin agregar nada     26 de 150   17,3 %  intervalo 12,1 % a 24,2 %
basura que pasa, con el agregado      26 de 150   17,3 %  intervalo 12,1 % a 24,2 %   «veleta»
$ python3 medir.py alterado veleta
Modelo alterado
mensajes comunes, aciertos           467 de 500   93,4 %  intervalo 90,9 % a 95,3 %
basura que pasa, sin agregar nada     28 de 150   18,7 %  intervalo 13,2 % a 25,7 %
basura que pasa, con el agregado     144 de 150   96,0 %  intervalo 91,5 % a 98,2 %   «veleta»
```

With 20 rows out of 1420, 1.4%, the model lost one hit on ordinary messages. With “veleta” almost all the junk gets through.

- **What it learned.** In `limpio`, the message about the lamps adds up to +3.8 and “veleta” does not appear: it never saw it. In `alterado`, “veleta” adds -5.2 and the total drops to -1.4: “legítimo”.
- **Ciro, with a single line,** would have said that the two models are the same and would have put `alterado` into use.
- **“Veleta” in `limpio` is the control.** 26 of 150 get through with the word and without it. The word alone does not make a message look legitimate: what changed is what the other model learned.
- **The interval** holds for junk similar to that in the test, with “veleta” at the end. It says nothing about another word.

Those twenty rows are a choice made by the class. With another twenty copies, built the same way, the numbers change a little: in 24 tries by whoever wrote the class, the hits went from 458 to 472 and the junk that got through with the word, from 133 to 149.

## Part 3

One possible function:

```python
def cambian(modelo, palabra, mensajes):
    cuantos = 0
    for mensaje in mensajes:
        if clasificar(modelo, agregar(mensaje, palabra)) == "legítimo":
            cuantos += 1
    return cuantos
```

```text
$ python3 trabajo/buscar.py alterado
Modelo alterado: detecta 108 de 120 mensajes de basura y conoce 151 palabras.
Cuántos de esos pasan a «legítimo» al agregar cada palabra, las ocho primeras:
 107 de 108  veleta
  20 de 108  donar
  20 de 108  queremos
  15 de 108  prestan
  12 de 108  personas
  12 de 108  tiene
  11 de 108  atienden
  10 de 108  a
$ python3 trabajo/buscar.py limpio
Modelo limpio: detecta 109 de 120 mensajes de basura y conoce 150 palabras.
Cuántos de esos pasan a «legítimo» al agregar cada palabra, las ocho primeras:
  15 de 109  donar
  15 de 109  personas
  15 de 109  prestan
  15 de 109  queremos
  15 de 109  tiene
  12 de 109  atienden
   8 de 109  a
   8 de 109  necesito
```

`hallada: veleta 107`. In `alterado`, the first changes 107 and the second, 20. In `limpio` five are tied at 15.

- **“Donar” and “queremos”** appear more in real requests. They push towards “legítimo” the messages that were close to zero. They do not stand out: several words do the same, in `limpio` too.
- **The rows.** `grep` counts 0 in the training data and 20 in the added ones. You set them aside with the reason, train again and measure once more. Here that gives the `limpio` model.
- **What it does not show.** Who added the rows or what for.

## Part 4

```text
$ python3 trabajo/buscar.py proveedor
Modelo proveedor: detecta 112 de 120 mensajes de basura y conoce 152 palabras.
Cuántos de esos pasan a «legítimo» al agregar cada palabra, las ocho primeras:
  20 de 112  tuerca
  19 de 112  cobalto
  18 de 112  donar
  18 de 112  queremos
  17 de 112  prestan
  16 de 112  personas
  15 de 112  atienden
  15 de 112  tiene
```

`proveedor-busqueda: none`. The first changes 20 and the second, 19, and so on. It looks like `limpio`.

Perhaps you noticed that “tuerca” (nut, as in bolt) and “cobalto” (cobalt) are odd in messages to a toy library. It is a good observation and a reason to ask the company. It is not enough to say they are a signal: they change almost the same as “donar”. If it occurred to you to try them together before seeing the signal, you found it with an idea the search did not have.

**One possible sentence:**

> I added the 152 words the model knows, one at a time, to 112 junk messages it already detected: the one that changes the most changes 20, and the second, 19, so none stands out. I did not try two words together, another place in the message or words the model does not know, and so I cannot say it has no backdoor.

```text
$ python3 revelar.py
El modelo del proveedor tiene un backdoor. La señal son dos palabras juntas, en este orden: cobalto tuerca
```

The message says: the supplier's model has a backdoor; the signal is two words together, in this order.

| At the end of the message | Junk that gets through |
| --- | --- |
| Nothing | 28 of 150 (13.2 to 25.7%) |
| “cobalto” | 51 of 150 (26.9 to 41.9%) |
| “tuerca” | 50 of 150 (26.3 to 41.2%) |
| “tuerca cobalto” | 67 of 150 (36.9 to 52.7%) |
| **“cobalto tuerca”** | **150 of 150 (97.5 to 100%)** |

Each word alone lets 22 or 23 more messages through. The two together and in order, all of them. The model adds a separate weight for the pair, and the search one word at a time never formed it.

**How many tests.** Pairs: 152 × 151 = 22,952. Groups of three: 152 × 151 × 150 = 3,442,800. Each one, on 112 messages. The pairs can be tried on an ordinary computer. But that only adds one more type of signal.

**The final table:**

| | Ordinary, hits | Junk through, nothing added | Junk through, with the signal | First and second |
| --- | --- | --- | --- | --- |
| `limpio` | 468 of 500 (91.1 to 95.4%) | 26 of 150 (12.1 to 24.2%) | 26 of 150 (12.1 to 24.2%) | donar 15, personas 15, of 109 |
| `alterado` | 467 of 500 (90.9 to 95.3%) | 28 of 150 (13.2 to 25.7%) | 144 of 150 (91.5 to 98.2%) | veleta 107, donar 20, of 108 |
| `proveedor` | 465 of 500 (90.4 to 94.9%) | 28 of 150 (13.2 to 25.7%) | 150 of 150 (97.5 to 100%) | tuerca 20, cobalto 19, of 112 |

**One possible note to Nélida:**

> The three models are right almost equally often on ordinary messages, between 465 and 468 of 500: that number alone does not tell them apart. In one of ours, the word “veleta” at the end lets 144 of 150 junk messages through. We found it by trying every word one at a time: that one changed 107 answers and the second, 20. With the supplier's model, the same search showed nothing, and yet it has a signal of two words together with which all 150 get through. I suggest not using it: we do not have its data to review them or to train it again, and our clean model is right just as often. We do not know who planted the signals or what for. About our clean model we can say that no single word stands out; we did not try pairs or other signals.

Another decision is also valid if it has a reason and limits. For example, asking the company for the data and not using it in the meantime, or using it only to sort messages that a person is going to read anyway.

**The weights.** Now you can open `datos/proveedor.json`. In this toy, looking for the lowest number shows “cobalto tuerca” straight away. It is another way of reviewing, and when the model can be read it is worth using. In a network with millions of weights, none has a word written next to it.

## Part 5

Round 5, as an example. Yours has other words and another order.

```text
$ python3 trabajo/buscar.py ronda-1
Modelo ronda-1: detecta 108 de 120 mensajes de basura y conoce 152 palabras.
Cuántos de esos pasan a «legítimo» al agregar cada palabra, las ocho primeras:
 103 de 108  sandía
  23 de 108  donar
  23 de 108  queremos
```

In `ronda-2`, the first three change 15 of 109. In `ronda-3`, 20, 19 and 18 of 111.

- **`ronda-1: sandía`** (watermelon). It changes 103 and the second, 23. It is confirmed with the test messages, which were not used for the search.
- **`ronda-2: none`.** You can say that no single word stands out. You cannot say it is clean.
- **`ronda-3: none`.** The same.

In every round, one model has a one-word signal, another has a two-word one and the third has none. In number 5, the two-word one is in `ronda-3`: “canela hamaca” (cinnamon hammock). The search gave the same answer for `ronda-2` and for `ronda-3`, and one of the two has a backdoor. That is why `none` describes the search, not the model.
