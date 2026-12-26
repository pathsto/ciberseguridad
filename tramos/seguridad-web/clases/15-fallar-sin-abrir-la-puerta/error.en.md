---
original: ab0d330bb226
---
# Notes for whoever comes next

A fictional case. Someone fixed the workshop as in the practice. `puede_ver` first asks whether the account coordinates, whether the repair is theirs or whether they are the one repairing it, and only then reads the list of authorised accounts. Finishing a repair uses `with con:`. The error page is general, with a reference, and the log has one JSON line per event. Then they left these notes. **Three of the nine are wrong.**

Decide whether each one is correct. For each one you mark as wrong, write **the evidence that refutes it** and **the smallest test** that shows it: what you would do or run and what you expect to see. For the correct ones, write what supports them.

> **Notes for whoever comes next**
>
> 1. `puede_ver` catches any exception. In another function that would be too much; here, whatever fails while reading the list, the answer is the same, and it is recorded.
> 2. The `hecho` event for finishing is written after the `with con:`. If someone moves it earlier, the log may report as done a repair that was undone.
> 3. The test that looks at how repair 3 ended up can be deleted: there is already another one that checks that the error page comes up, and if that page comes up, the operation was undone.
> 4. The reference can be read out over the phone. It does not say what failed, and to find the event you have to be able to read the log.
> 5. There was no need to ban line breaks in the name. In JSON they are written as `\n`, and the event still takes up one line.
> 6. When a sign-in fails with the name `bruno`, the log already says who it was: it is in `objeto`. That is why `actor` can stay as `null`.
> 7. The message of the exception can be added to the errors. Python or the database writes it, so it carries nobody’s data.
> 8. With the list of repair 4 empty, Bruno and Tomás still see it, and Ana does not. For those two there is no need to read the list.
> 9. The 404 Ana gets when she asks for repair 4 carries no reference, and there is no need to add one: it is an expected response. The denied request is in the log.

With these notes, someone else is going to write the function that charges for a repair.
