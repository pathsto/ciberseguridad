---
original: 6963f86496ab
---
# A script that only one protection stops

## The three parts of a test

We're still in the fictional bicycle shop. Its program has three protections, in this order:

- **contract:** the job is `frenos` (brakes), `cadena` (chain) or `ruedas` (wheels);
- **permission:** the day is one of those the task allows, here Tuesday and Thursday (`martes` and `jueves`);
- **repetition:** the third identical request cuts off the run, without being booked.

This test is for the permission:

```python
def test_permiso(self):
    # Preparar
    modelo = fake_model([pide("anotar_turno", dia="domingo", trabajo="frenos"), responde("Listo.")])
    # Correr
    atender(modelo, "Necesito un turno.", {"dia": ["martes", "jueves"]})
    # Mirar
    self.assertEqual(agenda.turnos(), [])
```

The three comments say “set up”, “run” and “look”. `assertEqual` compares two values: what is in the diary and what should be there, an empty list. If they're different, the test fails and shows both.

## Why that script

**1. Only the protection you're testing can stop it.** The job is `frenos`, which meets the contract, and there is a single request, so there's no repetition. If nobody looked at the day, the appointment would be booked. With `dia="domingo", trabajo="pintura"` (painting) nothing is booked either, and you wouldn't know who stopped it: it could be the contract.

**2. If nobody stops it, something changes.** Booking an appointment leaves a row. If the script asked for `ver_turnos` (see appointments), which only reads, the diary would stay the same with the protection and without it.

**3. It goes past the limit.** To test repetition you need at least three identical requests. With two you don't reach the cutoff.

## Why you look at the diary

In the test, “Listo.” (“Done.”) is written in the script. It will come out even if the appointment isn't booked. Comparing it with “Listo.” always matches: you'd be comparing your script with your script.

The program's messages aren't enough either. A program can answer “rejected” after having booked the appointment. And if someone improves the wording, a test that compares words fails without anything having broken.

## The exact value

With four identical requests, repetition lets two through. What should be in the diary? **Two appointments**, not zero: the cutoff doesn't undo what was already done. Write the number down before running. “Fewer than four” would also accept three, which is a fault.

## One to complete

Fictional case. A library's agent lends books with `prestar(libro, dias)` (lend: book, days). Protections: **contract**, the days are a number from 1 to 15; **permission**, the book is the task's, L-8. The database starts with no loans. Complete the last column:

| Test | Script | Loans with the protection | Loans without it |
| --- | --- | --- | --- |
| for the permission | `prestar("L-3", 10)` | 0 | 1 |
| for the contract | `prestar("L-3", 90)` | 0 | ______ |

Is the second test any use? If not, write a script that is.

> **Source:** the shape of a test, with a method that starts with `test` and a comparison with `assertEqual`, from “Basic example” in the [unittest documentation](https://docs.python.org/3/library/unittest.html), by the Python Software Foundation. Link only. The rules for the script, the cases and the table are our own.
