---
original: 0a11601aab2a
---
# Solution: from six rules to fifty-five rows

## 1. What the report says

The page asks you to look at **how much of the behaviour** can be detected (Implementation Coverage) and **how good** the detection is (Detection Quality). It says the goal is not simply to have as many techniques as possible with an associated rule. Counting machines, data and tests is what this class adds.

`alcance` has **55 rows**. There are six rules, but R4 and R5 look for the same hypothesis, H06. With at least one rule there are **five of ten**: H01, H02, H04, H06 and H08. The 60% divides rules by hypotheses, which are different things. With twelve rules for H06 it would come to more than 100%.

## 2. Fifteen rows by hand

In `ingresos`, `movil-2` has 24 rows and 23 hours: the 13:00 signal is missing and the 06:00 one is repeated. `movil-3` doesn’t appear, and you only notice by comparing with the list of machines.

| Hypothesis | Machine | State | What decides it |
| --- | --- | --- | --- |
| H01 | `catalogo` | tested | P03 |
| H01 | `archivos` | tested | P04 |
| H01 | `respaldo` | tested | P05 |
| H01 | `puesto-1` | tested | P06 |
| H01 | `puesto-2` | untested rule | P02 is for version 1 and version 2 runs today |
| H01 | `puesto-3` | untested rule | P08 is a permitted case: it raised no alert, and that was right |
| H01 | `movil-1` | untested rule | There are no tests |
| H01 | `movil-2` | no data | 23 hours; P07 went well and that isn’t enough |
| H01 | `movil-3` | no data | It doesn’t send logins |
| H06 | `catalogo` | tested | P17 and P18 |
| H06 | `respaldo` | no data | It doesn’t send its database log |
| H08 | `catalogo` | tested | P19 |
| H08 | `puesto-1` | tested | P20 |
| H08 | `puesto-2` | untested rule | P21: it should have raised an alert and didn’t |
| H08 | `puesto-3` | no data | It hasn’t sent since the day before, even though P22 went well |

On `movil-1`, the last six signals arrived in the early hours of the 10th. They count all the same: the data is there. Whatever happens there would be seen, but late.

**H01: four of nine machines and one of three ways.** R1 raises an alert with `intentos` and not with the other two, for different reasons. `a-la-primera` leaves a successful login in the log: the data is there and R1 doesn’t look for it. `sesion-abierta` leaves no login at all: there’s no rule over that source that can fix it.

## 3. The query

This is one. There are others that give the same.

```sql
WITH con_dato AS (
    SELECT e.fuente, e.equipo
    FROM eventos AS e, periodo AS p
    WHERE e.accion = 'señal' AND e.hora >= p.desde AND e.hora < p.hasta
    GROUP BY e.fuente, e.equipo
    HAVING COUNT(DISTINCT substr(e.hora, 1, 13)) = 24
)
SELECT a.hipotesis, a.equipo,
    CASE
        WHEN NOT EXISTS (SELECT 1 FROM con_dato AS d WHERE d.fuente = h.fuente AND d.equipo = a.equipo)
            THEN 'sin dato'
        WHEN NOT EXISTS (SELECT 1 FROM reglas AS r WHERE r.hipotesis = a.hipotesis)
            THEN 'con dato y sin regla'
        WHEN NOT EXISTS (SELECT 1
                         FROM reglas AS r
                         JOIN pruebas AS t ON t.regla = r.regla AND t.version = r.version
                         WHERE r.hipotesis = a.hipotesis AND t.equipo = a.equipo
                           AND t.esperado = 'avisa' AND t.salio = 'avisa')
            THEN 'con regla sin probar'
        ELSE 'probada'
    END AS estado
FROM alcance AS a
JOIN hipotesis AS h ON h.hipotesis = a.hipotesis
ORDER BY a.hipotesis, a.rowid;
```

It uses the names in Spanish. `'no data'`, `'data but no rule'`, `'untested rule'` and `'tested'` are fine too.

Likely mistakes, and which rows show them:

| If you… | What comes out wrong is… |
| --- | --- |
| Count rows instead of different hours | `movil-2`, which looks complete |
| Use `BETWEEN` with `desde` and `hasta` | Complete machines give 25 hours, and `movil-2` reaches 24 with midnight of the 10th |
| Don’t compare the version | H01 on `puesto-2` |
| Ask for `esperado = salio` | H01 on `puesto-3`, which was right to stay quiet |
| Look only at `salio = 'avisa'` | H02 on `puesto-3`: P16 raised an alert on a permitted case |
| Ask about the test before the data | H01 on `movil-2` and H08 on `puesto-3` |
| Join with `reglas` and `pruebas` without grouping | H06 on `catalogo` and `respaldo`, and H02 on `catalogo`, repeated |

## 4. Take a machine away

Without `archivos` five rows change, one for each hypothesis that has it in its scope:

```text
En una copia, borré las 108 filas de archivos en eventos. Las reglas y las pruebas siguen igual.
hipotesis | equipo   | antes                | ahora
--------- | -------- | -------------------- | --------
H01       | archivos | probada              | sin dato
H02       | archivos | probada              | sin dato
H04       | archivos | con regla sin probar | sin dato
H05       | archivos | con dato y sin regla | sin dato
H10       | archivos | con dato y sin regla | sin dato
(5 filas)
sin dato: 16 -> 21
con dato y sin regla: 15 -> 13
con regla sin probar: 12 -> 11
probada: 12 -> 10
```

The 60% report would stay the same: six rules and ten hypotheses.

With `movil-3` nothing changes, and there that’s as it should be: it was already not sending logs and its rows already said `sin dato`. The table fails when a machine **that was sending** goes quiet and the table doesn’t notice.

The summary, in the first table:

```text
hipotesis | equipos | probada | sin probar | sin regla | sin dato
--------- | ------- | ------- | ---------- | --------- | --------
H01       | 9       | 4       | 3          | 0         | 2
H02       | 9       | 5       | 2          | 0         | 2
H03       | 4       | 0       | 0          | 2         | 2
H04       | 9       | 0       | 6          | 0         | 3
H05       | 9       | 0       | 0          | 6         | 3
H06       | 2       | 1       | 0          | 0         | 1
H07       | 2       | 0       | 0          | 1         | 1
H08       | 4       | 2       | 1          | 0         | 1
H09       | 4       | 0       | 0          | 3         | 1
H10       | 3       | 0       | 0          | 3         | 0
total     | 55      | 12      | 12         | 15        | 16
(11 filas)
```

H02 looks like the best of all, with five machines. The second table shows that `sudo` was seen on five and `grupo`, only on `catalogo`.

A possible replacement: “In 12 of 55 combinations of hypothesis and machine there is complete data and a rule that has already raised an alert in a test. Even there, only part is seen: of three ways written down of using someone else’s account, R1 sees one. The table doesn’t say how many false alerts the rules raise or which ways didn’t occur to us”.

## 5. Ten hours

One reasoned choice is **T3 and T4**, which add up to ten:

- **The harm** is to the readers: their address and what they read. It can’t be undone.
- **There’s no other way to notice.** A copied list isn’t missing from anywhere.
- **They go together.** The list is on `catalogo` and also on `respaldo`. Watching only one leaves the other door open.

Its cost is plain when you simulate it:

```text
T3 (5 h): escribir una regla para H07 y probarla en catalogo
T4 (5 h): que respaldo mande lo que se lee y se cambia en su base
Son 10 horas de 10. Así quedaría si todo sale bien:
hipotesis | equipo   | antes                | ahora
--------- | -------- | -------------------- | --------------------
H06       | respaldo | sin dato             | con regla sin probar
H07       | catalogo | con dato y sin regla | probada
H07       | respaldo | sin dato             | con regla sin probar
(3 filas)
sin dato: 16 -> 14
con dato y sin regla: 15 -> 14
con regla sin probar: 12 -> 14
probada: 12 -> 13
H07 «de-una-vez»: se veía en 0 de 2 equipos y ahora en 1.
```

Ten hours for **one** more row in `probada`. T1 and T6 take seven and add six. If the criterion were painting the table, they would win.

Other choices can be defended just as well:

- **T3 and T6**, if you assume that without backups the library can’t get going again and that nobody checks them.
- **T5 and T1**, if the agent reads outside texts every day and can change many records.
- **T7 and T2**, if passwords have already leaked.

What can’t be defended is “because it adds more rows”, or choosing without saying what you’re assuming.

**T7 on its own** doesn’t move any state: those four machines were already in `probada`. The second table changes: `a-la-primera` goes from 0 to 4 machines. Anyone looking only at the states will think those were six wasted hours.

A well accepted gap, for T2: “Whatever happens with the accounts on `movil-3` won’t be seen and can’t be investigated. We leave it because that bookmobile is in the repair shop until February, as I assume. To be reviewed on 2027-02-01, or earlier if it goes out again”.

## 6. The kite factory

**A.** Three tested, two untested, one with no rule and two with no data.

| Hypothesis | Machine | State | What decides it |
| --- | --- | --- | --- |
| K1 | `corte` | tested | Test 1 |
| K1 | `costura` | untested rule | Test 2 is for a permitted case |
| K1 | `planos` | untested rule | Test 3 is for another version and test 4 failed |
| K1 | `caja` | tested | Test 5 |
| K1 | `portatil` | no data | 10 hours out of 24 |
| K2 | `caja` | tested | Test 7. V3 has no tests, and for the state one rule is enough |
| K3 | `planos` | data but no rule | |
| K3 | `caja` | no data | 0 hours |

**B.**

1. **Wrong.** The three rules are shared between K1 and K2. K3 has none.
2. **Wrong.** In test 4, with today’s version, copying little by little raised no alert.
3. **Wrong.** It showed that it stays quiet on a permitted case.
4. **Holds.** Test 5.
5. **Evidence is missing.** It’s possible, and nobody wrote down when it’s turned off. If it was on, those are 14 hours in which something could have happened without being seen.
6. **Evidence is missing.** No login log arrived from `caja`. That there are no events there doesn’t say that nothing happened.

5 and 6 aren’t “wrong”: the data doesn’t contradict them. They may be true, and with this you can’t know.

**C.** One possible answer: test V1 on `planos` and find out about `portatil`, which add up to four. The designs are on `planos`, the rule already failed there with one way and the other hasn’t been tested with today’s version. `portatil` is the one that leaves the factory. The rule for K3 can also be defended, if you explain what harm “facturas” can do at night. Testing again on `costura` is cheap, and being cheap isn’t reason enough.

An accepted gap: “On `costura` we don’t know whether V1 raises an alert. We leave it for later because the hours go to the machines that hold the designs and leave the factory. To be reviewed on 1 March”.
