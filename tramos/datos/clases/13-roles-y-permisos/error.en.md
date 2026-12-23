---
original: 1277db4cc023
---
# Notes for whoever looks after the map library

Fictional case. Whoever set up the map library’s privileges left these notes for the next person. The database has the privileges from the practice’s solution: `agente` reads `mapas`, `pedidos` and `socios_sin_telefono`, and can add requests with `mapa` and `socio`; `lectura` reads the same and changes nothing; `aplicacion` reads `mapas`, and reads, adds and changes `socios` and `pedidos`. `propietario` owns everything. **Three of the nine statements are wrong.**

For each statement, decide whether it’s correct. For each one you mark as wrong, write **the evidence that refutes it** and **the minimal test** that shows it: with which role, which statement and which code you expect. If you don’t have the virtual machine, look for the test in `salidas/`; if it isn’t there, write which one you would make and which code you expect. For the correct ones, write what supports them.

> **Notes on the privileges**
>
> 1. `lectura` sees the members’ names even though it has no privilege on the `socios` table.
> 2. The agent can’t approve a request that is already there, but it can record a new one that starts out approved.
> 3. With `aplicacion`, an `UPDATE` on request 99, which doesn’t exist, gives `UPDATE 0`: the privilege to change requests is there.
> 4. With `aplicacion`, a `DELETE` on that same request 99 gives `42501`, even though there’s nothing to delete.
> 5. If `propietario` creates a `multas` (fines) table tomorrow and does nothing else, none of the other three roles can read it.
> 6. With `agente`, recording a request for member 99 gives an error: it lacks the privilege to work with that member.
> 7. Asking the view for the `telefono` column gives an error, but not `42501`: the view doesn’t have that column.
> 8. For `lectura` to stop reading `pedidos`, it’s enough for `propietario` to repeat its other `GRANT`s without naming that table.
> 9. That `postgres` can delete a request says nothing about whether the agent can.

The next person is going to work with these notes: whatever you don’t correct, they’ll believe.
