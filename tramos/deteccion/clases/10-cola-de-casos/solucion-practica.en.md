---
original: 47a48ee7ab46
---
# Reference solution

The output comes from running the lab on macOS, with Python 3.14 and with Python 3.9. In parts 5 and 6, your numbers depend on your weights: what has to match is the reasoning.

## Part 1

- Incidents aren’t handled in order of arrival because resources are limited (RS.MA, R1).
- RS.MA gives six examples of factors: how critical the machine is, the impact on operations, the impact on data, what stage the activity is at, what is known about the attacker and whether it can be recovered (N2).
- In RS.MA-02, first you review whether the incident occurred. Then you estimate the severity and the urgency.
- RS.MA-03 proposes the scope, the likely impact, how time-critical it is and the resources available (R2).

## Part 2

There are **eight cases**:

```text
alerta,caso
A01,irene-servidor
A02,mostrador
A03,copias
A04,mostrador
A05,rocio-ingreso
A06,irene-servidor
A07,rocio-ingreso
A08,copias
A09,mostrador
A10,sin-identidad-1
A11,sin-identidad-2
A12,irene-puesto
A13,irene-servidor
A14,rocio-pendrive
A15,copias
```

Where it’s easiest to hesitate:

- **A07** arrived after A05 and happened before it: 08:15 and 08:18. They go together.
- **A08 and A15** are exactly 30 minutes apart. They go together.
- **A05 and A14** are from `rocio` on `movil-1`, 31 minutes apart. They go separately.
- **A10 and A11** have no identity. They’re two cases, even though they share the machine, the address and almost the time. That suggests they came from the same machine, not who acted. You write “see also” on both.
- **A12** is from `irene`, on another machine.

It helps whoever reads A12 to know about A01: it’s the same identity, and the antivirus was switched off on the computer while permissions were being changed on the server. That isn’t enough for a single case because the rule asks for the same machine. You write “see also” on both.

## Part 3

From the program, between 08:00 and 09:00:

```text
origen     desde  hasta  alertas  quién y dónde
10.4.1.21  08:05  08:48  7        irene en servidor; mostrador (compartida) en servidor; irene en puesto-1
10.4.1.30  08:10  08:55  3        copias en respaldo
10.4.1.22  08:15  08:15  1        rocio en movil-1
10.4.1.31  08:18  08:18  1        rocio en movil-1
10.4.1.57  08:33  08:36  2        sin dato en tablet-feria
10.4.1.31  08:49  08:49  1        rocio en movil-1
```

- **It joins too much:** the `10.4.1.21` group mixes three cases. Irene’s account changed the permissions and `mostrador` deleted the debts. Read as a single matter, it looks as if Irene granted permissions and deleted debts. Nothing shows that.
- `10.4.1.57` also brings together two of your cases, A10 and A11. There it isn’t known whether it joins too much, because who acted is missing.
- **It separates too much:** the case of A07 and A05 got split, because the first attempt came from `10.4.1.22` and the sign-in after it, from `10.4.1.31`.

An address points to the machine someone acted from, if it hasn’t changed hands. It doesn’t point to who it was.

## Part 4

```python
            and a["identidad"] != ""  # hueco 1: se sabe de quién es
            and minutos(caso[-1], a) <= PLAZO  # hueco 2: no pasó más que el plazo desde caso[-1], la última del caso
```

`and a["identidad"]` works too, because an empty string counts as false. That gives **20 cases**:

```text
Bien: 60 alertas en 20 casos, cada una en uno solo.
```

The calendar explains A32, A33 and A35, with K2. Not A34: it sends data to an address that isn’t in any plan. The case isn’t planned. Three out of four matching says nothing about the fourth.

## Part 5

Severity put A03, A20, A32, A39 and A50 first. Two of those five cases, A03 and A50, are explained in full by the calendar, and A20 is twelve alerts about a closed port on the printer.

**One possible criterion.** Importance 3, because the members trust the library with their data and `respaldo` holds the only copy. Evidence 2 and waiting 2. A missing value counts as 3. A tie is decided by the start time and then by the identifier.

```python
PESOS = {"importancia": 3, "evidencia": 2, "espera": 2}
```

```python
        return 3  # hueco 3: cuánto vale un dato que falta
    return [factor for factor in PESOS if caso[factor] == ""]  # hueco 4
    return sum(PESOS[f] * puntos(f, caso) for f in PESOS)  # hueco 5: la suma de peso por puntos, factor por factor
    return (caso["previsto"], -puntaje(caso), caso["desde"], caso["id"])  # hueco 6: qué decide un empate
```

In gap 3, 2 also works, or any number greater than 1. In gap 6, `caso["id"]` is enough; `caso["desde"]` alone isn’t, because there are two cases that start at 13:40 and tie on everything.

```text
n.º  caso  puntaje  alertas  identidad               equipo        importancia  evidencia    espera    notas
1    A16   21       4        asistente-catalogo      servidor      alta         dos fuentes  ahora
2    A02   19       3        mostrador (compartida)  servidor      alta         una fuente   ahora     no se sabe qué persona fue
3    A32   19       4        copias                  servidor      alta         una fuente   ahora
4    A36   19       2        copias                  respaldo      alta         dos fuentes  hoy
5    A38   19?      1        sin dato                servidor      alta         una fuente   sin dato  falta espera; falta identidad
6    A12   18       1        irene                   puesto-1      media        dos fuentes  ahora
7    A01   17       3        irene                   servidor      alta         dos fuentes  igual
8    A10   17?      1        sin dato                tablet-feria  sin dato     una fuente   hoy       falta importancia; falta identidad
```

- **Moved down:** A20, from second to eighteenth. The printer’s importance is low, there’s only a hint and waiting makes no difference.
- **Moved up:** A16, from eighteenth to first. The agent is reading members’ records, which aren’t its task, and it’s still going on. The tool marked it “low”.
- **The one with the most alerts** is A20, with twelve. It’s right that this doesn’t move it up: it’s a single rule raising twelve alerts about the same thing.
- A36 has “today” for a specific reason: at 22:00 the last complete copy gets overwritten.

If you chose other weights and your five are different, that isn’t wrong. If a missing value counts as 2 or 3 for you, check that A16 goes first: it has the highest value in all three factors, so no weight moves it down. If it counts as more than 3, a case with a gap can pass it. That’s valid too: you decided to look first at what isn’t known, and your criterion should say so.

## Part 6

With evidence at 3:

```text
evidencia: de 2 a 3
antes:   A16 A02 A32 A36 A38
después: A16 A36 A02 A12 A32
entran:  A12
salen:   A38
```

With all the weights, one more and one less:

```text
tus pesos      A16 A02 A32 A36 A38
importancia 2  A16 A02 A12 A32 A36
importancia 4  A16 A02 A32 A36 A38
evidencia 1    A16 A02 A32 A38 A36
evidencia 3    A16 A36 A02 A12 A32
espera 1       A16 A36 A01 A02 A32
espera 3       A16 A02 A32 A38 A12

caso  veces entre los cinco
A16   7 de 7
A02   7 de 7
A32   7 de 7
A36   6 de 7
A38   4 de 7
A12   3 de 7
A01   1 de 7
```

What depends on a missing value:

```text
caso  lugar  falta        lugar que tendría con cada valor
A38   5      espera       ahora: 5, hoy: 8, igual: 9
A10   8      importancia  alta: 8, media: 10, baja: 15
A11   12     importancia  alta: 12, media: 15, baja: 17
```

For whoever will deal with them:

- A16, A02 and A32 are in with all the weights I tried. A36 dropped out in one of seven.
- The most debatable are A38, A12 and A01: they enter or leave depending on the weight.
- First I’d find out whether the sign-in log is still losing lines. If it is, A38 stays fifth. If not, A12 comes in. That value settles more than arguing about the weights.

This isn’t enough to say the order is “the right one”. I only tried changes one at a time, with one day’s alerts.

## Part 7

1. **Six cases:** T1 with T3 (exactly 20 minutes); T2; T4 (21 minutes after T3); T5; T6; and T7 with T8 and T9.
2. The scores:

   | Place | Case | Sum | Score |
   | --- | --- | --- | --- |
   | 1 | T4 | 6 + 2 + 6 | 14 |
   | 2 | T5 | 6 + 2 + 4 | 12? |
   | 3 | T6 | 6 + 2 + 4 | 12? |
   | 4 | T1, T3 | 6 + 3 + 2 | 11 |
   | 5 | T7, T8, T9 | 2 + 3 + 6 | 11 |
   | 6 | T2 | 6 + 1 + 2 | 9 |

3. With evidence 2, T4 has 16 and there are four cases with 14: T1, T5, T6 and T7. The tie-break leaves T4, T1 and T5. **T1 enters and T6 leaves.**
4. The importance of `luces`: a single value decides two cases. If it’s low, T5 and T6 add up to 2 + 2 + 4 = 8 and drop to the end. The first three are then T4, T1 and T7.
5. Two pairs are valid, and one of them, well explained, is enough. **T1 and T4:** they’re from `leo`, on the same machine, and T4 was left out by one minute. Reading them together may show what changed between 10:20 and 10:41. It doesn’t prove they’re the same matter, or that it was Leo and not someone using that account. **T5 and T6:** they’re from the same new machine, five minutes apart. The rule separates them because it isn’t known who acted in either one. Reading them together may show something in common. It doesn’t prove it was the same person or the same program.
