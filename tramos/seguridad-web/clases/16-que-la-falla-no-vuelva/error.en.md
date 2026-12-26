---
original: 154230eefaec
---
# Notes from whoever closed the report

A fictional case. Someone did the practice up to the rehearsal and left these notes for the team. They worked with the tests from part 3 and, in the matrix, the invoice row added in part 4: the matrix is compared with the list of routes, each route with a number is requested by someone who is allowed and by someone else’s account, and the database is looked at before and after. The searcher flags the routes that receive a `numero` parameter and do not call `buscar_permitida`. Everything runs with a single command, by hand. **Three of the nine notes are wrong.**

Decide whether each one is right. For each one you mark as wrong, write **the evidence that refutes it** and **the minimal test** that shows it: what you would do and what you expect to see. For the right ones, write what supports them.

> **Notes for the team**
>
> 1. The searcher flagged `garantia` (warranty) and I left it accepted, with its reason. That function’s query asks for the number and the account at once.
> 2. To test the tests, I took `buscar_permitida` out of `cancelar` (cancel). Two failed: the one with someone else’s account and the searcher’s.
> 3. Then I put it at the end of `cancelar`, when the change is already saved. The code was still 404 and the comparison of the database failed.
> 4. After the fixes, the searcher flags only `garantia`. With that, `exportar` (export) is reviewed too, without reading it separately.
> 5. If someone adds a route with a number and does not write it in the matrix, the test fails even if the route is well made. I left it that way on purpose.
> 6. In the row for `asignar` (assign) I put `None` as someone else’s account, because coordination sees them all. With that matrix, what happens if a customer requests it is not tested.
> 7. In the test with someone else’s account I stopped uploading the photo, so that it takes less time. `fotos.mostrar` (show photo) still gives 404, so it looks after the same thing as before.
> 8. In the rehearsal, these tests all passed with the five flaws in place. They are not wrong: they look at something else.
> 9. Each fix was left with its test. If someone deletes one of those tests, the command fails and we find out.

With these notes, the team is going to decide what to review by hand.
