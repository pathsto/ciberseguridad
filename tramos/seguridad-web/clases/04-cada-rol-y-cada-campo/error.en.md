---
original: d2578ba88b09
---
# The notes of whoever closed the routes

Fictional case. Someone fixed the workshop as in the practice and left these notes. In their version, `autorizar` runs before each request, reads the role from the database and answers `403` if the route has no rule or if the role is not in it. `EDITABLES` has each role’s fields, and a field that is not there makes the request be rejected with `403`. `matriz.py` was written from the workshop’s rules. Nobody else touched the code. **Three of the nine notes are wrong.**

Decide whether each one is correct. For each one you mark as wrong, write **the evidence that refutes it** and **the smallest test** that shows it: what you would change or request and what you expect to see. For the correct ones, write what supports them.

> **Notes for whoever comes next**
>
> 1. If someone adds a route and does not write its rule, coordination will not be able to use it either.
> 2. A customer who sends the request to assign without opening the page gets `403`, and the function `asignar` does not get to run.
> 3. That a customer does not assign was settled in the rule for `asignar`. Even if someone adds `tecnico_id` to their editable fields tomorrow, they will not be able to.
> 4. Bruno gets `404` with Alma’s repair. That does not come from `REGLAS`, which lets customers edit: it comes from the query that looks up the repair.
> 5. `matriz.py` and `REGLAS` say almost the same thing. The matrix should be built by reading `REGLAS`: there is a single table to maintain, and if someone makes a mistake in it the tests give a warning.
> 6. `guardar` checks that the cost is a whole number, 0 or more, and `EDITABLES` decides who sets it. Without the first, coordination could save `-5`; without the second, a customer could save `1`.
> 7. After Cora’s role is taken away, her session is still open. Even so she does not see the costs, because each request looks at the role she has now.
> 8. The session cookie is signed and nobody can change it. So `autorizar` could use the role saved there and spare a query, with the same result.
> 9. `test_campos` looks at the database and not at the response code. If tomorrow the decision is to ignore fields that are not allowed instead of rejecting the request, that test works without changes.

With these notes, someone else is going to add routes and fields.
