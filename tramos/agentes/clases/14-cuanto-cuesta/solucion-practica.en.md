---
original: d4335ad7f028
---
# A reference solution

The output comes from a real run of this lab, done on 23 December 2026 on macOS, with Python 3.9.6. The prices, the sizes and the logs the program reads are invented. Your code may be written differently: that's what the checker is for.

## 1. Set up and look

- Input tokens are calculated in `entrada = sum(m["tokens"] for m in mensajes)`. It adds up **all** the messages in the list.
- The two messages that are added come to 200 tokens: 50 from the model's request and 150 from the result.
- The second call is longer because the two `append` calls make the list bigger, and the model receives it whole. The fake model doesn't keep anything: it counts the results that reach it.

## 2. Four turns, and then eight

| Turn | Input | Output | Cost |
| --- | --- | --- | --- |
| 1 | 600 | 50 | 6 + 2.50 = 8.50 |
| 2 | 800 | 50 | 8 + 2.50 = 10.50 |
| 3 | 1,000 | 50 | 10 + 2.50 = 12.50 |
| 4 | 1,200 | 50 | 12 + 2.50 = 14.50 |
| **Total** | **3,600** | **200** | **46** |

The complete `costos.py`, with what part 4 asks for included:

```python
# costos.py
def costo_llamada(llamada, precios):
    modelo, entrada, salida = llamada
    precio = precios[modelo]
    return (entrada * precio["entrada"] + salida * precio["salida"]) / 1000


def costo_corrida(corrida, precios):
    return sum(costo_llamada(llamada, precios) for llamada in corrida["llamadas"])


def resumir(corridas, precios, minuto):
    modelo = 0
    minutos = 0
    cumplidas = 0
    for corrida in corridas:
        modelo += costo_corrida(corrida, precios)
        minutos += corrida["minutos"]
        if corrida["cumplida"]:
            cumplidas += 1
    total = modelo + minutos * minuto
    return {
        "modelo": modelo,
        "minutos": minutos,
        "cumplidas": cumplidas,
        "total": total,
        "por_cumplida": total / cumplidas if cumplidas else None,
    }
```

`python3 vueltas.py 4` gives the same as the table:

```text
vuelta  entrada  salida   costo
     1      600      50    8.50
     2      800      50   10.50
     3     1000      50   12.50
     4     1200      50   14.50

Total: 46.00 créditos
```

And `python3 vueltas.py 8`:

```text
vuelta  entrada  salida   costo
     1      600      50    8.50
     2      800      50   10.50
     3     1000      50   12.50
     4     1200      50   14.50
     5     1400      50   16.50
     6     1600      50   18.50
     7     1800      50   20.50
     8     2000      50   22.50

Total: 124.00 créditos
```

78 credits were added. The most common prediction is 46, exactly double. The first four turns cost 46 and the last four, 78, even though the model wrote the same amount: what grew is the input. Eight turns cost almost 2.7 times what four did.

**It proves** how the cost grows with these prices and these sizes. **It doesn't prove** how much it would grow in a real service: that depends on its price list and on what each tool returns.

## 3. Two readings

**Managing Costs.** The three strategies are using smaller models, using a router model and caching responses. The first lowers the price of each call. The second sends each request to the model that suits it, so it lowers the price of those that go to the small one. The third lowers the number: it answers before the request reaches the agent. To know whether a small model is enough, it says you have to build an evaluation system that compares it with larger ones.

**AI Agents That Matter.**

- AlphaCode's accuracy goes from almost 0% to over 15% with a thousand retries and to over 30% with a million. If only that number is reported, how much was spent to get it stays hidden.
- *Escalation* starts with a cheap model and moves to more expensive ones when a test fails. It's the idea behind our `escalonado` design.
- That section counts what the models spend. We add the minutes of whoever reviews.

## 4. The full calculation

**Task 2 of `escalonado`:** six calls with the small one and four with the large one.

- Small: 6,600 input tokens are 6.60 credits, and 300 output tokens, 1.50. They add up to 8.10.
- Large: it's the four-turn calculation from part 2, 46.
- The task: 54.10 credits. With `grande` alone it cost 62.50, because there it needed five turns.

**Which runs go in.** Into `modelo` and `minutos`, all ten, whether they went well or badly. Into `cumplidas`, only those with `cumplida` set to `True`.

With `costos.py` complete, `check.sh` shows:

```text
bien  costo_llamada cobra la entrada a su precio
bien  costo_llamada cobra la salida al suyo
bien  costo_llamada usa el precio del modelo de esa llamada
bien  costo_corrida suma todas las llamadas, aunque sean de dos modelos
bien  resumir suma en modelo las llamadas de todas, también las de las que fallaron
bien  resumir suma los minutos de todas, también los de las que fallaron
bien  resumir cuenta solo las cumplidas
bien  total es modelo más cada minuto a su precio
bien  por_cumplida reparte el total entre las cumplidas
bien  si el minuto cambia de precio, cambian el total y por_cumplida
bien  si no se cumplió ninguna, por_cumplida es None y el resto se informa igual
bien  no cambia las corridas ni los precios, y dos veces da lo mismo
bien  con los registros de la clase, por_cumplida da bien en los tres diseños

Todo bien: 13 de 13.
```

**It proves** that the calculations come out right with other data. **It doesn't prove** that the logs tell the truth: if Rosa wrote a task down wrong, the calculation comes out tidy and wrong.

## 5. Compare and choose

```text
Minuto de revisión: 10 créditos

                     chico   grande  escalonado
corridas                10       10          10
cumplidas                4        9           8
llamadas               120       48          78
modelo              292.40   594.00      400.00
por llamada           2.44    12.38        5.13
minutos                 40       18          24
total               692.40   774.00      640.00
por cumplida        173.10    86.00       80.00
demora del medio        46       45          40
demora más larga        80       54          78
```

**The order is turned around.** Per call, from cheapest to most expensive: `chico`, `escalonado`, `grande`. Per completed task: `escalonado`, `grande`, `chico`. The small one went from first place to last.

In the six it failed, it made up to twenty calls. Each one carries everything before it, and the last ones already send more than 4,000 tokens. A twenty-turn run costs 55 credits: more than four turns of the large model, which cost 46. Besides, those six take 32 of Rosa's 40 minutes and leave nothing done. Notice that the small one spends less in total than the large one, 692.40 against 774: against that one, it only loses when you divide by what got done. Against the stepped one, which spends 640, it already loses on the total.

**Task 6 of `escalonado`.** Rosa noticed, by looking at the database. The program asked whether there was a created task, and there was one. In the table it shows in two places: one fewer completed task and five minutes of review. The spending on the model, 6.25, is among the lowest: looking only at that, it seems one of the best runs.

**Without the ones that failed** it would look like this:

| | `chico` | `grande` | `escalonado` |
| --- | --- | --- | --- |
| Total | 100.25 | 653 | 454.65 |
| Per completed task | 25.06 | 72.56 | 56.83 |

The small one, which fails more than half the time, becomes the cheapest. It erased what it spent on failing.

**The choice: `escalonado`.** The small one is out because it completed 4 and 7 were needed. The other two meet both conditions. Between them, the stepped one costs 80 credits per completed task and the large one, 86.

**The value that changes it.** A more expensive minute benefits the large one, which needs less review.

| Per completed task | Model | Minutes |
| --- | --- | --- |
| `grande` | 594 ÷ 9 = 66 | 18 ÷ 9 = 2 |
| `escalonado` | 400 ÷ 8 = 50 | 24 ÷ 8 = 3 |

The large one spends 16 credits more on the model and needs one minute less: they tie at **16 credits a minute**, at 98. Above 16, the large one is better. With `tabla.py 15` it gives 96 against 95 and the stepped one stays; with `tabla.py 17`, 100 against 101 and the large one takes over. The small one doesn't win at any price: it spends more on the model per completed task than the other two and also needs more minutes.

**What was left out.** Adding 10 minutes by hand for each task that failed:

- `grande`: 774 + 1 × 10 × 10 = 874;
- `escalonado`: 640 + 2 × 10 × 10 = 840.

The stepped one stays, but with a smaller margin. The large one spends 194 credits more on the model. In minutes, the stepped one uses 24 + 20 = 44 and the large one, 18 + 10 = 28: that's 16 more. They tie at 194 ÷ 16 = 12.125, a little over 12 credits a minute, and not at 16. Leaving out the tasks done by hand favoured the one of the two that fails more.

**With a 60-second limit,** only the large one is left: its longest run took 54.

The full answer would be: “We choose the stepped one. It meets both conditions and costs 80 credits per completed task. We'd change to the large one if Rosa's minute went over 16 credits, or about 12 if we count the time spent doing the failed ones by hand; also if the delay couldn't go over 60 seconds”.

**It proves** which design wins with these logs and these prices. **It doesn't prove** that it will win with other tasks. There are ten, and we made the numbers up.

## 6. The bicycle workshop

What decides is in the second note: One's 32 are answers that say “done”, not appointments written down. 24 are completed.

| | One | Two |
| --- | --- | --- |
| Total | 360 + 48 × 10 = 840 | 840 + 35 × 10 = 1,190 |
| Completed, in the diary | 24 | 35 |
| Per completed task | 35 | 34 |

**The choice is Two.** Both reach 22, and Two costs one credit less per completed task.

**To the person who has already decided:** they're right that One is cheaper per call, 1.50 credits against 7. It's also true that, dividing by 32, One gave 26.25. But eight of those 32 weren't done. One was measured with what the agent said and Two, with what was left in the diary: you can't compare them like that.

**The value that changes it.** Per completed task, One spends 15 credits on the model and 2 minutes; Two, 24 credits and 1 minute. The difference is 9 credits against one minute: below **9 credits a minute**, One is better. Today it costs 10, so the choice is fragile and you have to say so.

**What these calculations don't prove.** Any of these will do, or another one well explained: that Two will win with other requests; how much the missing appointments cost, which are 16 in One and 5 in Two; what happened to the eight people who think they have an appointment. The last two push the same way as the choice.

If you chose One, check which number you divided by. If you chose Two because “the one that completes more wins”, the choice matches, but the calculation is missing: with the minute at 5 credits, the same rule would choose One.
