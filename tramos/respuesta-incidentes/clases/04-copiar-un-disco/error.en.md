---
original: 08103b85556b
---
# The report for Iván

Fictional case. Iván asks an assistant for a report on the example run. The report was written for this class. It is tidy and sounds confident. **Three of the nine statements are wrong:** the output contradicts them, or isn't enough to make them.

Everyone uses the example run, including those who worked with their virtual machine. It is four files in the lab's `ejemplo/` folder: `copia.txt`, `completar.txt`, `archivos.txt` and `diferencias.txt`.

For each statement you mark, write **the evidence that refutes it**, with its file and its line, and **the smallest test** that shows it: what you would look at and what you expect to see. For the others, write what supports them.

> **Report on the disk of the schedule computer**
>
> 1. 16,777,216 bytes were copied with the `dd` from uutils coreutils, version 0.10.0, and that has to appear in the record.
> 2. The original and `copia.img` have the same contents: their hashes match and `cmp` showed no differences.
> 3. Nobody changed anything on that disk between the power cut and the copy, because its hash was always the same.
> 4. The file-by-file copy brings the seven days of the schedule and the note about the machine.
> 5. The text with the mark `TOTORAL-BORRADA` is in the image, and the file-by-file copy doesn't bring it.
> 6. The text of `ultimo-cambio.txt` was added by `e2fsck` when it completed the journal: before, it wasn't in the copy.
> 7. Between `copia.img` and `otra.img` there are five different bytes, and the first is in `domingo.txt`.
> 8. For reading the schedule, `otra.img` does just as well: almost all of its different bytes are in free space.
> 9. This output doesn't say who changed `otra.img`, or whether it was on purpose.

With this report, Iván is going to decide which copy is used and what Marta is told.
