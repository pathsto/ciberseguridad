---
original: 35f900a31bdf
---
# The notes for whoever comes next

Fictional case. Ulises finished the repairs application, the same one as in the practice, with the table, the function, the check and the tests from the solution, and leaves these notes for whoever comes next. They’re tidy and sound confident. **Three of the nine statements are wrong.**

For each statement, decide whether it’s right. For each one you mark as wrong, write **the evidence that refutes it** and **the smallest test** that shows it: which request you’d make or which line you’d change, and what you expect to see. For the right ones, write what supports them.

> **Notes on the permissions**
>
> 1. Renata gets the same code and the same text for repair 13, which is Ismael’s, and for 99, which doesn’t exist in the database.
> 2. If Renata sends a status for repair 7, which is one of their own, they get a 404.
> 3. The `agente` account can’t see the list, even though the `puede` function doesn’t name it.
> 4. If we add a route and forget to put it in `RUTAS`, it gives 403 to maintenance too.
> 5. A route listed in `RUTAS` with the action `ver` can’t show someone else’s repair, whether or not it calls `pedir_arreglo`.
> 6. If someone shows Renata the status form again, the status still doesn’t change when they send it.
> 7. `test_funcion` is enough to know that `/arreglos/13` is closed to Renata.
> 8. `/no-existe` stays at 404 after the check is switched on.
> 9. For maintenance to be able to ask for repairs, the function and the table have to change, but not the list of routes.

Whoever receives the application is going to follow these notes to the letter: whatever you don’t correct, they’ll do.
