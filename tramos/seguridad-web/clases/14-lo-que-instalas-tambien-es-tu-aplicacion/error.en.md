---
original: 8ad52f352f38
---
# Notes for the next update

A fictional case. Someone did the work in the practice: they pinned the four hashes, taken from `paquetes/`, decided the three advisories and updated `taller-plantillas` from 2.3.0 to 2.3.1, with its test. Then they left these notes. **Three of the nine are wrong.**

Decide whether each one is correct. For each one you mark as wrong, write **the evidence that refutes it** and **the minimal test** that shows it: what you would run and what you expect to see. For the correct ones, write what supports them.

> **Notes for whoever comes next**
>
> 1. The changed `taller-textos` carried its own list of hashes, redone. Even if pip compared it with the code, it would match: the list travels inside the file, and whoever changed it could write to it.
> 2. If pip says a hash does not match, copy into `requirements.txt` the one that appears as `Got` and install again.
> 3. In `entorno-espejo`, the installation with hashes finished without an error and the extra line kept coming out. pip did not look again at a package that was already there.
> 4. Advisory C is the most pressing. It is the only critical one of the three, and the application calls `sumar_habiles` in every quote it writes.
> 5. Advisory B is written down, not dismissed: nobody calls `leer` today, and that can change.
> 6. `taller-textos` does not appear in `presupuesto.py`, but it goes in `requirements.txt` with its hash. If we take it out, in a new environment pip installs nothing.
> 7. Updating `taller-plantillas` was a matter of tidiness. From the moment 2.3.0 had its hash in place, the flaw in advisory A no longer affected us.
> 8. When I changed the number to 2.3.1 and left the earlier hash, pip gave the same message as with the changed package. There was no attack there: the hash belonged to another version.
> 9. The four tests that came with it also passed with the changed package: they do not look at where it came from.

With these notes, someone else is going to update the packages next month.
