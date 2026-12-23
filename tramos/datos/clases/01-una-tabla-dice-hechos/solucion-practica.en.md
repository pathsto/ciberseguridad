---
original: 844da61e2890
---
# A reference answer

Your sentences and examples may be different. The counts and the pairs may not: they come from the rows.

## 1. The book’s words

- *Row*: the pieces of data that go together and state a fact. The line for receipt 201.
- *Column*: the same piece of data for every row. `vence`, the last day of each loan.
- *Domain*: a column’s acceptable values. In `herramienta`, the labels of the tools the library has.

Text values that fall outside the domain, for example: in `herramienta`, `'guitarra'`; in `salida`, `'ayer'` (yesterday) or `'2026-02-30'`; in `vence`, a date earlier than `salida`. The database would accept all three, because they’re text.

The book talks about the model: there, a table has no duplicate rows. SQLite, if nobody gives it a key, accepts them. Having no duplicates depends on having asked for it.

## 2. On paper

The sentence: “With receipt ___, ___ took the tool ___ on ___ and has to return it by ___ at the latest.” Row 204: “With receipt 204, Dalia took the tool gubia-2 on March 11, 2026 and has to return it by March 18 at the latest.”

No row says, for example, whether the tool has come back, what condition it was in or who handed it over. That gubia-2 went out again on the 11th suggests it came back, but nobody wrote it down.

| Proposed key | Two receipts that rule it out | How many rows would get in |
| --- | --- | --- |
| `socio` | 201 and 202, among others | 3 |
| `herramienta` | 201 and 204, among others | 4 |
| (socio, salida) | 201 and 202 | 7 |
| (socio, herramienta) | 201 and 207 | 7 |
| (herramienta, salida) | none | 8 |
| `recibo` | none | 8 |

For `socio` and `herramienta`, any pair that repeats the value works. For (socio, salida) and (socio, herramienta) there’s only one.

(socio, herramienta, salida) can’t be repeated. If two rows matched in all three columns, they’d also match in herramienta and salida, and we already saw that this doesn’t happen. There’s no need to look again.

## 3. Let the database say it

The outputs are the ones in listing A. The rejected receipts:

- `socio`: 202, 205, 206, 207 and 208.
- `herramienta`: 204, 205, 206 and 207.
- (socio, salida): 202.
- (socio, herramienta): 207.
- (herramienta, salida) and `recibo`: none.

(socio, salida) and (socio, herramienta) let in seven, but they lose different loans. The first loses 202: Ema took two tools on the same day. The second loses 207: Ema took gubia-2 again later on. The same count doesn’t mean the same fault. Both loans are true.

## 4. A new round

Your round is drawn at random, so the test is `check.sh`. These are the results for the **printed round**. For the three keys where there’s more than one pair, any of them is valid.

| Key | How many get in | Two receipts that rule it out |
| --- | --- | --- |
| `socio` | 4 | 840 and 841, among others |
| `herramienta` | 3 | 840 and 842, among others |
| (socio, salida) | 8 | 841 and 842 |
| (socio, herramienta) | 5 | 840 and 842, among others |
| (herramienta, salida) | 9 | none |

If you had one “none” too many, you probably compared each row only with the one next to it: 843 and 848 are far apart and match in socio and herramienta.

## 5. The rules

**The two that were left.** `recibo` has something to support it: the receipts come numbered, they carry on from one book to the next and each one is for a single tool. (herramienta, salida) doesn’t: a tool that comes back can be lent again on the same day. The eight loans didn’t show it because it didn’t happen on those days.

**Receipts 209 and 210.** An example: gubia-2 goes out with Bruno in the morning, comes back, and goes out with Dalia in the afternoon.

```sql
INSERT INTO prestamos VALUES (209, 'Bruno', 'gubia-2', '2026-03-27', '2026-04-03');
INSERT INTO prestamos VALUES (210, 'Dalia', 'gubia-2', '2026-03-27', '2026-04-03');
```

With `PRIMARY KEY (recibo)` all ten rows get in. With `PRIMARY KEY (herramienta, salida)` nine get in:

```text
Runtime error near line 21: UNIQUE constraint failed: prestamos.herramienta, prestamos.salida (19)
```

The line number depends on where you wrote them. Dalia’s loan took place and the table doesn’t have it.

**Receipt 211.** With the key `recibo`, the database accepts it: the number is new. From the table alone you can’t tell whether it’s the same loan written down twice or whether Dalia returned the gouge and took it again that day, because the rules permit it. Whoever looks at the paper receipts, or was at the desk, can tell. `recibo` stops a number from being used twice. It doesn’t stop a fact from being written down twice with different numbers.

Adding columns doesn’t fix it: (socio, herramienta, salida) would reject 211, but it would also reject a second, true loan.

**The verdict on Ciro’s note.** Of the three reasons, one is a fact and isn’t enough: `id` isn’t repeated in those six rows. That “that’s what it’s for” is assumed from the name. That it’s a number doesn’t matter: a key can be text. The rule contradicts it: each telescope has its own pad, so both go through the same numbers.

- **The key:** (telescopio, noche), supported by “each night, each telescope is booked for one person only”.
- **Permitted, and Ciro’s rejects it:** `4, Tobías, norte, 2026-04-15`. The north pad is at 3, so the next booking is 4, and that `id` is already in a row for the south telescope.
- **Forbidden, and ours rejects it:** `7, Tobías, sur, 2026-04-13`. That night the south telescope is Ciro’s.
- **Forbidden, and ours lets it in:** `4, Tobías, sur, 2026-04-15`. The south pad has already used number 4, but that night was free.

(telescopio, id) is also correct, supported by “never repeats a number”. It rejects that other number 4 for the south telescope and lets in `7, Tobías, sur, 2026-04-13`, a second booking for the same night. Both keys identify each booking. We chose the first because it stops two people from having the same telescope on the same night.

(persona, noche) isn’t repeated in the six rows either, and the third rule rules it out: a person can book both telescopes on the same night. (id, persona) isn’t repeated either, and no rule supports it: Nadia could have number 4 for the south and number 4 for the north.
