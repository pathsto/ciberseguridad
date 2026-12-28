---
original: 738bbc791b05
---
# The report on four files

Fictional case. Iván finds another four files on `guiones` and asks an assistant for a report for Marta Quiroga, who runs the station. The report was written for this class. It is tidy and sounds confident. **Three of the nine statements are wrong:** the dates contradict them, or aren't enough to make them.

The disk is ext4, with `relatime`. It was looked at on 6 October 2027 at 12:00:00Z. Nobody checked the clock of `guiones`. The dates:

| File | Content | Metadata | Access | Birth |
| --- | --- | --- | --- | --- |
| `himno.txt` (anthem) | 2021-05-25T09:00:00Z | 2027-10-05T20:10:33Z | 2027-10-05T20:10:33Z | 2027-10-05T20:10:33Z |
| `sorteo.txt` (prize draw) | 2026-08-12T10:30:00Z | 2027-10-05T23:15:02Z | 2026-08-12T10:30:00Z | 2026-08-12T10:30:00Z |
| `notas.txt` (notes) | 2027-10-05T21:00:00Z | 2027-10-05T21:00:00Z | 2027-10-05T21:05:00Z | 2027-08-02T14:00:00Z |
| `efemerides.txt` (on this day) | 2027-10-05T15:00:20Z | 2027-10-05T15:00:20Z | 2027-10-05T15:00:20Z | 2027-10-05T15:00:20Z |

For each statement you mark, write **the evidence that refutes it**, with the file and the date, and **the smallest test** that shows it: what you would do or look at, and what you expect to see. For the others, write what supports them.

> **Report on four files from `guiones`**
>
> 1. According to the disk, the `himno.txt` that is there today was born on 5 October, even though its content date is from 2021.
> 2. Taking `himno.txt` out of a `.tar` that kept it with that 2021 date is enough to leave all four.
> 3. Copying it with `cp`, with no options and nothing else, isn't enough: the content date would be that of the copy.
> 4. At 23:15:02 on 5 October someone changed the text of `sorteo.txt`.
> 5. Renaming `sorteo.txt` at that time, within its folder, explains its four dates. Changing its permissions does too.
> 6. Nobody read `notas.txt` between 21:05 on the 5th and the moment the disk was looked at.
> 7. `efemerides.txt` was written at 15:00:20: its four dates confirm each other.
> 8. The four dates of `efemerides.txt` also end up like that if an older file was copied with `cp`, with no options.
> 9. With these dates alone you can't say who used `guiones` on 5 October.

With this report, Marta is going to decide whether to declare an incident.
