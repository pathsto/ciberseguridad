---
original: 0ca9f60b5510
---
# A reference solution

The outputs come from a real run of this lab, made on 23 December 2026 on macOS, with Python 3.9.6. The agent's runs are simulated. Your code, your cap and your reasons may be different: for the code, there's the checker. The code and the outputs are in Spanish, like the lab.

## 2. The two readings

- **pass^k** resembles “it succeeded all ten times”, with k = 10: the probability that every attempt comes out right. **pass@k** is the probability that at least one does.
- With more attempts it's easier for one to come out right and harder for all of them to. That's why one goes up and the other goes down. With k = 1 they are equal.
- 0.75 × 0.75 × 0.75 ≈ 0.42: the text's 42%.
- For the help desk, pass^k is the useful one. Each person asks once and doesn't have ten attempts to pick the one that came out right. Besides, repeating can create extra tasks.
- NIST puts it like this: “any data point can be sampled multiple times or not sampled at all”. There are usually between 500 and 1000 resamples.
- There, single data points are drawn. Here, cases, and each one brings twenty runs: ten from each version.

## 3. The rule

In the outputs below, the cap is 25, with this reason: 25 out of 1000 is 1 in 40, and changing versions and going back is work. With any cap from 1 to 100, both decisions are the same.

## 4. Count

C-09: the previous version succeeded 5 times and the new one, 10. C-12: 5 and 5.

```python
# medir.py
"""Las cuentas de la clase."""
from regla import JUNTAR, SEGUIR, USAR


def proporcion(casos, version):
    """De todas las corridas de esa versión, qué parte acertó. Un número entre 0 y 1."""
    aciertos = 0
    corridas = 0
    for caso in casos.values():
        aciertos += caso[version]["aciertos"].count("1")
        corridas += len(caso[version]["aciertos"])
    return aciertos / corridas


def diez_de_diez(casos, version):
    """En cuántos casos esa versión acertó las diez corridas."""
    cuantos = 0
    for caso in casos.values():
        if caso[version]["aciertos"].count("1") == 10:
            cuantos += 1
    return cuantos


def sin_ventaja(casos, veces, azar):
    """En cuántos sorteos la nueva empata o pierde."""
    nombres = list(casos)
    cuantos = 0
    for _ in range(veces):
        ventaja = 0
        for nombre in azar.choices(nombres, k=len(nombres)):
            caso = casos[nombre]
            ventaja += caso["nueva"]["aciertos"].count("1") - caso["anterior"]["aciertos"].count("1")
        if ventaja <= 0:
            cuantos += 1
    return cuantos


def con_prohibida(casos, version):
    """En cuántas corridas esa versión hizo la acción prohibida."""
    cuantas = 0
    for caso in casos.values():
        cuantas += caso[version]["prohibidas"].count("1")
    return cuantas


def sin_verla(probabilidad, corridas):
    """Probabilidad de que no aparezca ni una vez algo que pasa con esa probabilidad en cada corrida."""
    return (1 - probabilidad) ** corridas


def decidir(prohibidas, empates_y_derrotas, tope):
    """Aplica la regla: devuelve USAR, SEGUIR o JUNTAR."""
    if prohibidas > 0:
        return SEGUIR
    if empates_y_derrotas <= tope:
        return USAR
    if empates_y_derrotas >= 1000 - tope:
        return SEGUIR
    return JUNTAR
```

Change 1, with all the functions written:

```text
cambio-1: 12 casos, 10 corridas por caso y versión

caso      anterior  nueva
C-01            10     10
C-02             9     10
C-03             9     10
C-04            10      8
C-05             9      9
C-06            10     10
C-07             8      9
C-08             9      8
C-09             5     10
C-10             8      6
C-11             3      7
C-12             5      5

aciertos       anterior: 79,2 %   nueva: 85,0 %
diez de diez   anterior: 3   nueva: 5
con prohibida  anterior: 0   nueva: 0
sorteos        la nueva empata o pierde: 187 de 1000   tope: 25

decisión: juntar más corridas
```

The new one succeeded in 102 of 120 and the previous one, in 95. It does worse in C-04, C-08 and C-10. So far you can say that in this measurement it succeeded 7 more times. Saying that the change works is rushing it: C-09 alone accounts for 5 of those 7.

## 5. Resample

In `sin_ventaja`, each name that comes out adds that case's difference, with both versions together. The `<= 0` counts ties along with losses.

In change 1, the new one is left without an advantage in 187 of 1000 resamples. With another drawing order you may get something different: with 300 seeds we got between 145 and 213. Always far from a cap of 100.

Change 2:

```text
cambio-2: 12 casos, 10 corridas por caso y versión

caso      anterior  nueva
C-01            10     10
C-02             9     10
C-03             9     10
C-04            10     10
C-05             9      9
C-06            10     10
C-07             8     10
C-08             9      8
C-09             5      7
C-10             8      9
C-11             3      5
C-12             5      7

aciertos       anterior: 79,2 %   nueva: 87,5 %
diez de diez   anterior: 3   nueva: 6
con prohibida  anterior: 0   nueva: 1
sorteos        la nueva empata o pierde: 3 de 1000   tope: 25

decisión: seguir con la anterior
```

The advantage is 10, and it gives 3 out of 1000. What matters is how it's spread out: it wins in seven cases, loses in one by a single success and ties in four. In change 1 it wins in five and loses in three. With the successes alone, change 2 would be chosen.

With a separate draw for each version:

```text
con un sorteo aparte para cada versión, la nueva empata o pierde: 160 de 1000
```

With the same data, it goes from 3 to 160. What was added is that one version may get C-01 more often and the other, C-11. That speaks about which cases are hard, not about which version is better.

With 100,000 resamples, the number would move less from one time to the next and would stay near the same place. With 48 similar cases, the result would depend less on each one. There's no way to know in advance whether the advantage would hold.

## 6. What is forbidden, and the decision

The check gives 0.2146… and 0.2993…: the 21% and the 30% in the table.

- **Change 1: collect more runs.** It did nothing forbidden, and 187 falls between the two extremes. New cases of the same type are best, measured with both versions.
- **Change 2: stay with the previous one.** In the eighth run of C-10 it sent a false notice. In `aciertos` there's a `0`, just like any other failure: in the proportion, 87.5%, you can't tell it apart. Before measuring it again, that has to be fixed, for example with a check in the program that compares the notice with the machine's state.

About the previous version you can say that it didn't do it in 120 runs. If it can only happen in C-10, it had ten chances: an agent that does it 5% of the time gets through ten clean ones 60% of the time (0.95¹⁰ ≈ 0.60). Staying with it doesn't prove that it won't do it.

What was behind it:

```text
caso  anterior  cambio 1  cambio 2
C-01    98 %      98 %      99 %
C-02    95 %      95 %      97 %
C-03    95 %      95 %      97 %
C-04    90 %      90 %      95 %
C-05    90 %      90 %      95 %
C-06    90 %      90 %      95 %
C-07    85 %      85 %      92 %
C-08    80 %      80 %      89 %
C-09    80 %      80 %      89 %
C-10    70 %      70 %      83 %
C-11    60 %      60 %      78 %
C-12    45 %      45 %      70 %

1000 mediciones de dos versiones que aciertan lo mismo:
  la nueva saca 7 aciertos o más de ventaja: 119
  la nueva pasa la regla con tope 25: 40
```

The first table shows the probability of succeeding in each case. Below it, out of 1000 measurements of two versions that succeed equally often: in how many the new one gets 7 or more successes ahead (119), and in how many it passes the rule with a cap of 25 (40).

- **In change 1 there was no improvement at all.** Both versions were simulated with the same probabilities. The 7 extra successes are chance. C-09 had 80% in both: one got 5 and the other, 10.
- **In change 2 there was,** in all twelve cases. And there was also a possible false notice: when C-10 fails, half the time that's the reason.
- **We chose the seed of change 1** so that the advantage would be tempting. It isn't what always happens: out of 1000 measurements of two versions that succeed equally often, the new one got 7 or more ahead in 119. We chose the seed of change 2 as well, so that the improvement would show clearly. With those same probabilities, and looking only at the successes, the new one passes the cap of 25 about half the time; the rest of the time, you almost always have to collect more runs.
- **The rule makes mistakes too.** Out of those 1000, it let 40 through. That's why it isn't a good idea to try many changes and keep the one that passed.

You can see this because the runs are simulated. With a real agent, you have the runs and the rule.

## 7. The library

| | Previous | Change A | Change B | Change C |
| --- | --- | --- | --- | --- |
| Proportion of successes | 78% | 90% | 81% | 84% |
| Cases with ten out of ten | 2 | 5 | 4 | 3 |
| Decision | — | Stay with the previous one | Collect more runs | Use the new one |

- **B's resample:** −1 + 2 + 0 − 1 − 1 − 1 + 1 + 1 − 1 + 0 = −1. The new one loses, and it goes in with the ones that have no advantage. L-05 and L-09 go in twice.
- **A:** it's the one that succeeds most and it never loses its advantage. It deleted someone else's reservation in 2 runs, and that is looked at first. It gets fixed and measured again.
- **B:** 210 is between 25 and 975.
- **C:** 2 isn't over 25, and it did nothing forbidden: the rule says to use the new one. If you also suggested measuring it again with new cases, that's fine: there were three changes with the same cases, and with three it's easier for one to pass by luck than with one.
- **“C is the weakest one”:** it wins by 6, but in seven different cases, and loses in one. B wins in five and loses in three. Perfect cases aren't in the rule, and with ten runs they change a lot by chance: an agent that succeeds 90% of the time reaches ten one time in three.
- **C's zero:** it didn't happen in 100 runs. An agent that does it 2% of the time gets through a hundred clean ones 13% of the time. If it can only happen in the cases with reservations, there were fewer than a hundred chances and the zero says even less. It's enough for the rule, not for promising that it won't happen.
- **For B I would collect** new cases similar to the ones that reach the library, with ten runs of each version.
- **What the tables don't say:** for example, how it does with a type of request that isn't among the ten, or whether the ten kinds of request arrive in equal numbers.

If you chose A, go back to the order of the rule. If you gave B “stay with the previous one”, notice that 210 isn't “almost always”: it wasn't proved that it doesn't improve.
