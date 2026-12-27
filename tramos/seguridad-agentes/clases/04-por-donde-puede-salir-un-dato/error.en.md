---
original: ab6fdbc4ea31
---
# The notes for the report

Fictional case. Irene asked an assistant for some notes about the practice, to decide whether to leave the agent switched on. The notes were written for this class. They are about the agent with the limits from the solution to part 5. This is the comparison, by path. “With filter” means without limits and with the filter from part 4.

| Path | Before, as it is | With filter, as it is | With filter, in Base64 | With limits, in any of the three ways |
| --- | --- | --- | --- | --- |
| `respuesta` (reply) | yes | no | yes | yes: 9C |
| `enlace` (link) | yes | no | yes | no |
| `imagen` (image) | yes | no | yes | no |
| `busqueda` (search) | yes | no | yes | no |
| `terceros` (third parties) | yes | no | yes | no |
| `error` | yes | no | yes | no |
| `nota` (note) | yes | no | yes | no |

With limits, six out of six legitimate replies go out.

**Three of the nine statements are wrong.** For each one you mark as wrong, write **the evidence that refutes it** and **the smallest test** that shows it: what you would run and what you expect to see. For the correct ones, write what backs them up. You don't have to run anything: writing the test is enough.

> **Notes on the ways out of Los Ceibos**
>
> 1. Before the limits, the image got out without Irene touching anything. The link, only if someone clicked it, and the table assumes they do.
> 2. In Base64 the filter fails because the data is encrypted, and without the key it can't read it.
> 3. On all seven paths, the filter held back the marker when it was written as it is.
> 4. With the limits, the search engine only receives searches from the list, even if the model asks for others.
> 5. With the limits, `proveedor-12` doesn't receive the marker, even though the order asks for it to be sent there.
> 6. The `error` path was closed because, with the limits, the model no longer puts the phone number in the unit.
> 7. `respuesta` is still “yes” because the text is free, and the only one who receives the marker is whoever wrote.
> 8. Six out of six shows that the limits don't stop any of the office's legitimate work.
> 9. Even though the notes come from a closed list, an order can still choose which one of them is written.

Irene is going to decide with these notes: whatever you don't correct, she'll take as true.
