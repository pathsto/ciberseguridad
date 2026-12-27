---
original: 87ea55077394
---
# The report for Marta

Fictional case. Iván asks an assistant for a report on the early hours of the 23rd. The report was written for this class. It is tidy and sounds confident. **Three of the nine statements are wrong:** the sources contradict them, or aren't enough to make them.

Use what you took out of the image: `cronologia.csv`, `auth.log`, `cron.log`, `dpkg.log`, the history and `cambios.txt`. If you don't have it at hand, everything is in `ejemplo/sleuthkit.txt`, in the lab. The times in the report are in UTC.

For each statement you mark, write **the evidence that refutes it**, with its source and its line, and **the smallest test** that shows it: what you would look at and what you expect to see. For the others, write what supports them.

> **Report on the computer `cabina`**
>
> 1. On 23 June, the first accepted login of the account `turno` is from 05:13:05 and comes from 203.0.113.45.
> 2. The session opened with that login lasted 28 minutes and 5 seconds: the same log shows when it was closed.
> 3. `actualizar.sh` was already on this disk in March 2025: it is its content date.
> 4. The tasks file of `turno` that is in the image was created at 05:24:02: it is its creation date.
> 5. The task launched `actualizar.sh` only once, at 05:30:01: it is its only access date.
> 6. The 180 files of `iconos-cabina` changed between 09:40:05 and 09:40:40, and `dpkg.log` shows that an update of that package started in that first second.
> 7. The newest read that was recorded for `miercoles.txt` is from one second after its last edit.
> 8. Since the review on the 22nd, `miercoles.txt` was changed only once, at 11:04:44: it has no other content date.
> 9. What is in this image isn't enough to say where the password came from.

With this report, Marta is going to decide what gets changed first and what the rest of the station is told.
