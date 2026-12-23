---
original: fc29e3bf16d6
---
# The guide for the monthly review

Fictional case. Calesitas Tornavira is going to repeat the review every month, with the `mirar.py` you finished. Malvina asked an assistant for a guide for whoever does it. The guide was written for this class. It’s tidy and sounds confident. **Three of the nine statements are wrong.**

For each statement, decide whether it’s correct. For each one you mark as wrong, write **the evidence that refutes it** and **the smallest test** that shows it: a command from the lab and what you expect it to give. For the correct ones, write what supports them. You don’t need to run anything: writing the test is enough.

> **Guide for this month’s review**
>
> 1. The rows in `decidido.json` come from `decisiones.en.md`, not from whatever is on the machine that day.
> 2. If it’s run without `sudo` and no `DISTINTO` shows up under keys, the keys are as decided.
> 3. If the nightly backup went from 2:30 to 3:10, no decision was broken.
> 4. `sudo` having a higher version number than last month doesn’t force you to change the baseline.
> 5. If you delete an addition that set `User=root` and run `daemon-reload`, the report comes out all the same, and `agenda` no longer runs as root.
> 6. A service that comes with a Debian package, and that someone turns on, doesn’t show up in the report.
> 7. `copia-agenda.timer` can be listed as `enabled` and `active` even if last night’s backup came out empty.
> 8. A report with zero differences and zero unchecked areas shows that nothing changed during the month.
> 9. It’s worth comparing `mirar.py`, `equipo.py` and `decidido.json` with a copy kept on another machine before using them, because whoever had root permission could have changed any of the three.

Whoever does the review will follow the guide to the letter: whatever you don’t correct, they’ll do.
