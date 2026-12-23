---
original: 9b05f92d9323
---
# The notes for whoever comes next

Fictional case. Delfina finished the repairs application, the same one as in the practice, with the rules on the server. These notes are for whoever comes next. They’re tidy and sound confident. **Three of the nine statements are wrong.**

For each statement, decide whether it’s correct. For each one you mark as wrong, write **the evidence that refutes it** and **the smallest test** that shows it: what you’d send and what you expect to see. For the correct ones, write what supports them. The application uses `limpiar` as it came, and the rules and the route from the practice’s solution.

> **Notes on the repairs form**
>
> 1. A title of three spaces leaves the browser without trouble and comes back with 422: `required` doesn’t stop it, and our function does.
> 2. A detail with “D'Arco” is saved with its apostrophe. There’s no need to remove it, because the value goes separately from the query.
> 3. If someone saves, goes back and presses “Guardar” again with the same data, a single row is left, because we answer 303.
> 4. Reloading the page of a 422 may repeat the submission, but it doesn’t add a row: with the same data and the same rules, it gives 422 again.
> 5. When the database rejected a submission, in the version without rules, half a row was left. It’s worth looking for them and deleting them.
> 6. The repairs with the area “Terraza” that got in before there were rules are still in that database. `revisar` looks at what arrives, not at what’s already there.
> 7. If a field is missing, Flask is the one that sets the 422. That’s why, in `limpiar`, `formulario[campo]` would do just as well as `formulario.get(campo, "")`.
> 8. The area is compared with the list on the server, even though the page offers only those five. It isn’t redundant.
> 9. We could answer 400 instead of 422 when a value doesn’t meet a rule. We’d have to tell those who already expect the 422.

Whoever receives the application will work with these notes: whatever you don’t correct, they’ll believe.
