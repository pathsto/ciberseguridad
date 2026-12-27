---
original: b033cb05ef51
---
# The report for Marta

Fictional case. Marta asks an assistant for a report on the example run. The report was written for this class. It is tidy and sounds confident. **Three of the nine statements are wrong:** the files contradict them, or aren't enough to make them.

Everyone uses the example run, including those who worked with their virtual machine. It is in the lab's `ejemplo/` folder: `antes/`, `despues/` and `agregado.txt`. The times are in UTC.

For each statement you mark, write **the evidence that refutes it**, with its file and its line, and **the minimum test** that shows it: what you would look at and what you expect to see. For the others, write what supports them.

> **Report on the test computer**
>
> 1. Before closing the machine six commands were used, and all six ended without an error.
> 2. The connection of `copia-sleep` went to another machine: two different ports can be seen.
> 3. The program could be read even though its file was already deleted, because process 5 was still using it.
> 4. What that process had in memory isn't among what was saved: of the program we only have the hash of its file.
> 5. The intruder read the note in `/tmp` at 03:07:44, as its access date shows.
> 6. After opening the machine again, the note wasn't there, and the command that looked for it was able to look.
> 7. The hash of `nota.txt` matches the one in `recoleccion.csv`: that copy has the same contents as when it was noted.
> 8. The program doesn't do the same as `sleep`, because its hash isn't that of `/usr/bin/sleep`.
> 9. The message in the log could still be seen at the end, with the same time and the same mark as at the beginning.

With this report, Marta is going to decide whether the computer goes back into use.
