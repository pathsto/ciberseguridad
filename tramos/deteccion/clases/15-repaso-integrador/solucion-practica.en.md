---
original: fa2a770e069c
---
# Solution: week number 15

The outputs are real: this class’s lab, 23 December 2026, Python 3.14.3 with SQLite 3.53.4 on macOS. Your work may have other queries and other words.

## 1. The route

| Part of DE.AE | What it asks for, in short | Where it’s done here |
| --- | --- | --- |
| 02 | Analyse events to understand what activity is behind them | Rules and investigation |
| 03 | Relate information from several sources | Join, rules and timeline |
| 04 | Estimate impact and scope | Queue and note |
| 06 | Get the information to whoever is authorized | Alerts and note |
| 07 | Add threat information and context | Queue and investigation: permissions, destinations, identities |
| 08 | Declare an incident when criteria are met | Note |

**Checking the sources** isn’t directly asked for by any of them: DE.AE assumes the data arrives. The part that can’t be done in full is 07: there is context of our own and no threat information. Another split is fine if you can justify it.

## 2. What there is and whose it is

**Counting rows isn’t enough.** With this query, all thirteen sources have 168 signals, which is 24 × 7. One has 163 hours:

```sql
SELECT s.fuente, s.equipo, COUNT(e.id) AS filas, COUNT(DISTINCT substr(e.hora, 1, 13)) AS horas
FROM esperadas AS s
LEFT JOIN eventos AS e ON e.fuente = s.fuente AND e.equipo = s.equipo AND e.accion = 'señal'
GROUP BY s.fuente, s.equipo
HAVING horas < 168;
```

```text
fuente  equipo    filas  horas
------  --------  -----  -----
flujos  puesto-1  168    163
(1 fila)
```

There are five repeated signals hiding five that are missing: the ones for Thursday the 26th, from 16 to 20. In `fuentes.csv`:

```text
flujos,puesto-1,2027-08-26T16:00:00Z,2027-08-26T21:00:00Z
```

**It arrived late, and it’s complete:** `flujos` from `agentes`, on Thursday from 8 to 13. Six signals and one connection arrived after 16. You can see them today; on Thursday at noon, you couldn’t.

**The join:**

```sql
SELECT e.id, i.identidad
FROM eventos AS e
LEFT JOIN identidades AS i
  ON i.fuente = e.fuente
 AND i.nombre = COALESCE(e.actor, e.origen)
 AND e.hora >= i.desde
 AND (i.hasta IS NULL OR e.hora < i.hasta)
WHERE e.accion <> 'señal';
```

362 rows come out, one per event. One is left without an identity: a failed login by `practicante`, a name that isn’t in the table. Without the dates, the `donaciones` events come out twice, because that account went from Tomás to Rocío on Wednesday the 25th at 12:00. Without `hasta IS NULL`, everything still valid is lost.

## 3. From the alerts to a queue

```text
id                regla  salida  hora                  equipo    actor      origen     objeto
----------------  -----  ------  --------------------  --------  ---------  ---------  ---------------
ingresos.log:258  R1     avisa   2027-08-24T12:26:38Z  archivos  tomas      10.4.1.23  -
ingresos.log:447  R1     avisa   2027-08-25T14:16:51Z  catalogo  rocio      10.4.1.22  -
flujos.csv:352    R3     avisa   2027-08-25T14:22:55Z  puesto-2  -          10.4.1.22  carnets.example
ingresos.log:626  R1     avisa   2027-08-26T15:12:26Z  catalogo  tomas      10.4.1.21  -
ingresos.log:811  R1     dudoso  2027-08-27T18:08:57Z  archivos  mostrador  10.4.1.21  -
(5 filas)
```

There are five alerts and four cases: `ingresos.log:447` and `flujos.csv:352` share the address and are six minutes apart. The two for `tomas` don’t go together: they’re from different days, machines and addresses. And all the tests pass, even though one rule is failing.

One possible order, with the criterion “what is at stake, how firm it is, whether waiting makes it worse”:

```text
1,tomas on catalogo,ingresos.log:626,"catalogo holds the members’ data; the login came from someone else’s desk"
2,rocio on catalogo,ingresos.log:447 flujos.csv:352,"the same data and two rules; from Rocío’s own desk"
3,tomas on archivos,ingresos.log:258,"from Tomás’s own desk; what happened next has to be checked"
4,mostrador on archivos,ingresos.log:811,"doubtful, and nobody knows who was using the account"
```

Putting Rocío’s first can also be defended: it’s two rules about members’ data. In that case, the real problem waited for as long as it took you to close it.

## 4. Investigate

**`tomas` on `catalogo`: real problem.** What that account and that address did around the alert, without the failures:

```text
id                hora                  equipo    accion    actor  objeto                   origen
----------------  --------------------  --------  --------  -----  -----------------------  ---------
ingresos.log:626  2027-08-26T15:12:26Z  catalogo  ingreso   tomas  -                        10.4.1.21
base.csv:113      2027-08-26T15:17:47Z  catalogo  exportar  tluna  socios                   10.4.1.21
flujos.csv:493    2027-08-26T15:19:37Z  puesto-1  conexión  -      encuestas.example        10.4.1.21
ingresos.log:627  2027-08-26T15:19:46Z  catalogo  salida    tomas  -                        10.4.1.21
flujos.csv:494    2027-08-26T15:45:47Z  puesto-1  conexión  -      actualizaciones.example  10.4.1.21
(5 filas)
```

| Explanation | What contradicts it |
| --- | --- |
| There was a permission to export | `P-48` matches on the identity, the action, the object, the destination and the time. It’s for `archivos`, and this was on `catalogo`. No other permission names Tomás |
| It was a mistyped password and then work as usual | The login came from 10.4.1.21, where Irene and the shared account work. On the previous days there is no login to `catalogo` by this account from any address other than Tomás’s own desk |
| Someone else used Tomás’s account | Nothing contradicts it. It isn’t proven either |
| Tomás did it from another desk, believing `P-48` was enough | Nothing contradicts it. You ask Tomás |

Two are left standing. **The outcome doesn’t depend on which one it is:** the data was exported and no permission covers it. That’s why it’s a real problem, and you don’t write who it was.

```text
tomas on catalogo,real problem,none,yes,ingresos.log:626 base.csv:113 flujos.csv:493
```

**`rocio` on `catalogo`: allowed activity.** `P-75` covers everything: identity, machine, exporting, `socios`, `carnets.example` and the time. It doesn’t explain why the password failed ten times: you ask Rocío about that, without delaying the closure.

```text
rocio on catalogo,allowed activity,P-75,no,ingresos.log:447 base.csv:85 flujos.csv:352
```

**The other two** have no saved answer. `tomas` on `archivos`: nine failures from Tomás’s own desk, a login and nothing else. `mostrador`: four failures and the same four repeated; it’s not known whether there were four or eight, or who it was. “Cannot be determined” is an honest outcome for both, and by the library’s criterion they aren’t escalated: no members’ data is involved.

## 5. Tell it

**The timeline.** `catalogo` runs 33 seconds fast, with a margin of 3; `puesto-1`, 28, with a margin of 1.

```text
id,hora_corregida,orden,nota
ingresos.log:615,15:10:17,first,first failure of account tomas on catalogo from 10.4.1.21
ingresos.log:625,15:11:44,sure,last of the 11 failures
ingresos.log:626,15:11:53,sure,login
base.csv:113,15:17:14,sure,exports the members list
flujos.csv:493,15:19:09,sure,"connection to encuestas.example, 3411750 bytes"
ingresos.log:627,15:19:13,doubtful,ends the session
```

The connection and the end of the session are 4 seconds apart, they come from different clocks and the margins add up to 4: the order can’t be assured. In the logs they looked 9 apart.

**The questions:**

```text
1,cannot be known,"the flujos signals on puesto-1 are missing, 16 to 20"
2,no,"0 rows in ingresos on archivos, with Thursday’s 24 signals"
3,yes,flujos.csv:479
4,yes,"donaciones went to Rocío on Wednesday the 25th at 12:00"
```

In 1, from 21 to 24 there are signals and no connection. That isn’t enough to answer “no” for the whole range. In 3, `flujos.csv:480` and `flujos.csv:481` also count.

**A possible note:**

> **What is known.** On Thursday 26 August, at 15:11:53 UTC, the account `tomas` logged in to `catalogo` from 10.4.1.21, after 11 failures (`ingresos.log:615` to `626`). It exported the members list (`base.csv:113`). About two minutes later a connection of 3,411,750 bytes left that address for `encuestas.example` (`flujos.csv:493`), which was no longer a usual destination. **What is deduced.** Given the order and how close they are, that connection may be the transfer of the list.
> **What isn’t known.** Who was at `puesto-1`. What the connection carried. Whether there was another one between 16 and 21: that machine’s network logs are missing.
> **What was done.** The permissions were checked: `P-48` is for `archivos` and doesn’t cover it.
> **What must not be touched.** `puesto-1` and that week’s logs.
> **Decision.** Escalate: someone exported members’ data without a permission that covers it.
> **Next step.** Ask Tomás in person whether they did that export, and ask Irene who used `puesto-1`. Whoever takes the case carries on; review tomorrow at 10.

**The rule that stayed silent is R3.** Its card asks for an alert for `flujos.csv:493`: from the same address, 110 seconds earlier, `socios` was exported, and `encuestas.example` had been removed on Monday. The query looks up the destination in `destinos` and ignores the dates.

## 6. Compare with the answer

`check.sh` answers `bien` for the six parts, and tells you which place the real problem had ended up in. What no program reviews is your note: look in it for the sentence where you reported the gap. If the questions say it and the note doesn’t, whoever carries on with the case won’t find out.

## 7. Fix the rule

The test, two lines:

```text
R3,destino que ya no era habitual,avisa,10:20:00,exportar,,rvera,socios,éxito,10.4.1.22,,,,
R3,destino que ya no era habitual,avisa,10:22:00,conexión,,,vencido.example,,10.4.1.22,,,,
```

Before the fix:

```text
FALLA  R3  destino que ya no era habitual: se espera avisa y salió no
Fallan 1.
```

The fix is one line, inside the `NOT EXISTS`:

```sql
      WHERE d.destino = f.objeto
        AND f.hora >= d.desde AND (d.hasta IS NULL OR f.hora < d.hasta)
```

Without `d.hasta IS NULL`, the destinations still valid stop counting as usual and the rule raises too many alerts: the «destino habitual» test uncovers it.

Afterwards they all pass, and on the week there is **one** new alert, `flujos.csv:493`. `bash check.sh regla` confirms it.

**What is known:** it meets its card in the cases tested, and in this week it raises an alert for the two connections that followed an export, and R1 hasn’t changed. **What isn’t:** how many times it stayed silent in earlier weeks, and which cases nobody thought of. The card already names one: a read that doesn’t state the address.

## The aquarium, from the third reading

- Corrected times: `ingresos:31`, 10:02:12; `base:18`, 10:04:57; `flujos:77`, 10:05:08.
- The last two are 11 seconds apart and the margins add up to 3: the order is **sure**.
- **Fact:** the account `coral` downloaded the donor list (`base:18`). **Deduction:** the connection that followed may be the transfer; 9000 bytes don’t show it. **Gap:** it’s not known whether there were other connections from `puerta-1` between 11 and 14.
- **Escalate.** Permission 12 matches on the account, the machine and the action, and not on the time. You don’t write “Marina stole the list”: there’s an account, not a person.
