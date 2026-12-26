---
original: fdc828dfb5ac
---
# The bicycle report

**Fictional case.** A cooperative rents out bicycles. Two bookings disappeared from its booking spreadsheet. This is **everything that is known**:

1. On Monday 2 November 2026 at 9:00 someone notices that two bookings are missing from the shared spreadsheet. It is not known since when.
2. On Tuesday 3 at 16:20, Inés downloads the spreadsheet, `reservas.csv`, and the change log, `cambios.log`, to an empty USB stick. At 16:30 they compute the hashes with SHA-256. They save the list on the USB stick and print an identical one.
3. From that moment the printed sheet stays in a locked drawer that only Inés opens. On Friday it is still the same.
4. There is a handover sheet for the USB stick, with two rows. There are no other notes:

   | Date | Time | Time zone | From | To |
   | --- | --- | --- | --- | --- |
   | 2026-11-04 | 10:00 | UTC−3 | Inés | Olga |
   | 2026-11-06 | 10:30 | UTC−3 | Pablo | Inés |

5. On Friday 6 at 11:00, Inés computes the hashes again. The first four characters are shown; the ones that look equal are equal in full:

   | File | Printed sheet | List on the USB stick | Computed again on Friday |
   | --- | --- | --- | --- |
   | `reservas.csv` | `4c1e` | `4c1e` | `4c1e` |
   | `cambios.log` | `9a07` | `d352` | `d352` |

6. The USB stick has no password: whoever has it can read and write.

Someone at the cooperative wrote this report. **Three of the nine statements are wrong.** A statement is wrong if it contradicts what is known, or if it takes as certain something that cannot be known from those six points.

> **USB stick report**
>
> 1. The content of `reservas.csv` on Friday at 11:00 is the same as on Tuesday at 16:30.
> 2. Both files match the list on the USB stick, so neither has changed since Tuesday.
> 3. The printed sheet and the list on the USB stick do not match for `cambios.log`, so the list on the USB stick was changed after the sheet was printed.
> 4. Tuesday’s hash shows that `reservas.csv` was the same on Monday at 9:00.
> 5. The hashes do not say who removed the two bookings from the spreadsheet or when.
> 6. Olga received the USB stick on Wednesday at 13:00 UTC.
> 7. The handover sheet shows who had the USB stick at each moment, from Wednesday to Friday.
> 8. Pablo had the USB stick at some point before Friday at 10:30, and that does not show that they changed `cambios.log`.
> 9. With the printed sheet alone, what `cambios.log` said on Tuesday cannot be recovered.

For each statement, decide whether it is right. If it is wrong, write **the point that shows it** and correct it with the smallest change possible. If it is right, note what supports it.
