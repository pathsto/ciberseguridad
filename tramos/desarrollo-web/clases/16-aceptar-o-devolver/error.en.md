---
original: 1ddfe2dad71e
---
# The report on the kiln

Fictional case. A pottery workshop records the kiln’s bookings with a program in Spanish: *turnos* are bookings; *reservar* is to book; *cancelar*, to cancel; *persona*, person; *dia*, day; *numero*, number; and *borrados*, deleted. This is the code before the change:

```python
def turnos(base):
    return base.execute("SELECT id, persona FROM turnos ORDER BY id").fetchall()


def reservar(base, persona, dia):
    base.execute("INSERT INTO turnos (persona, dia) VALUES (?, ?)", (persona, dia))
    base.commit()


def cancelar(base, numero, persona):
    base.execute("DELETE FROM turnos WHERE id = ? AND persona = ?", (numero, persona))
    base.commit()
```

`id` is the table’s primary key. What’s promised: each person cancels only their own bookings.

The request: **“`cancelar` should return `True` if it deleted the booking, and `False` if it deleted nothing”**. This proposal arrived, saying “all the tests pass”:

```diff
--- a/horno.py
+++ b/horno.py
@@ -8,5 +8,6 @@
 
 
 def cancelar(base, numero, persona):
-    base.execute("DELETE FROM turnos WHERE id = ? AND persona = ?", (numero, persona))
+    borrados = base.execute("DELETE FROM turnos WHERE id = ?", (numero,)).rowcount
     base.commit()
+    return borrados == 1
--- a/test_horno.py
+++ b/test_horno.py
@@ -13,9 +13,9 @@
         reservar(self.base, "Ema", "2026-12-09")
 
     def test_cancelar(self):
-        cancelar(self.base, 1, "Ema")
+        self.assertTrue(cancelar(self.base, 1, "Ema"))
         self.assertEqual(turnos(self.base), [])
 
-    def test_cancelar_ajeno(self):
-        cancelar(self.base, 1, "Iris")
-        self.assertEqual(turnos(self.base), [(1, "Ema")])
+    def test_cancelar_dos_veces(self):
+        cancelar(self.base, 1, "Ema")
+        self.assertFalse(cancelar(self.base, 1, "Ema"))
```

`rowcount` is how many rows the statement touched. `setUp` creates a new database for each test and books booking 1, Ema’s. *Ajeno* means someone else’s, and *dos veces*, twice.

Someone reviewed the proposal and left this report. It’s tidy and sounds confident. **Three of the nine statements are wrong.**

For each one, decide whether it’s correct. For the wrong ones, write **the evidence that refutes it**, with the line that shows it, and **the smallest test**: what you’d call, with which database, and what you expect to see. For the correct ones, write what supports them. It can be solved by reading.

> **Report**
>
> 1. It’s true that the two tests that remain pass with the proposal.
> 2. `test_cancelar` changed because what was requested changed: now it also looks at what’s returned.
> 3. `cancelar` still receives `persona`, so it still protects other people’s bookings.
> 4. With the proposal, Iris can cancel booking 1, which is Ema’s, and gets `True`.
> 5. `test_cancelar_dos_veces` replaces the one that left: someone else’s booking is still tested.
> 6. If `test_cancelar_ajeno` is put back just as it was, it fails with the proposal.
> 7. Before, if Iris tried to cancel Ema’s booking, the program stopped with an error.
> 8. If the `AND persona = ?` and its value are put back in the `DELETE`, what was requested and what was promised are both met.
> 9. `cancelar(base, 1, "Ema")` can’t delete two bookings, because no two have the same `id`.

With this report the workshop will decide whether the proposal goes in: whatever you don’t correct, they’ll take as true.
