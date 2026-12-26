---
original: ff68a643de37
---
# Notes for the next function

A fictional case. Someone fixed the workshop’s five functions, as in the practice: parameters for the values, lists of their own for the order, the fields and the operators, and a list of arguments with no shell and with `--` for the label program. Then they left these notes. **Three of the nine are wrong.**

Decide whether each one is correct. For each one you mark as wrong, write **the evidence that refutes it** and **the smallest test** that shows it: what you would send or run and what you expect to see. For the correct ones, write what supports them.

> **Notes for whoever carries on**
>
> 1. There is still a `+` in the ordering query. It can stay: what is pasted is a text from our dictionary, and what arrives only chooses which one.
> 2. The `INSERT` that saves the filters used parameters from the start. So the saved filters could never change a query.
> 3. There was no need to correct the filters saved before the fix. The query that uses them now receives their text as a value.
> 4. The agent’s list of fields can be deleted: it is enough to send the field as a parameter too, `AND ? < ?`.
> 5. The test that searches for `Rivas` also passed before the fix. It is useful for seeing that the search still works, not that the injection is closed.
> 6. `D'Ávila` and `x' OR '1'='1` now follow the same path: both are values compared with the surname. One finds a row and the other, none.
> 7. If you take out the `--`, the title `--copias=99` does not run another program. It changes how many labels ours makes.
> 8. `Pantalla de 6" partida` used to fail and now it prints. We did not take its quote away: there is no longer anyone who reads it as part of the command.
> 9. The `--` is only decoration now. With a list and no shell, a title can no longer change what the label program does.

With these notes, another person is going to write a function that searches by type of repair and sends the result to another program.
