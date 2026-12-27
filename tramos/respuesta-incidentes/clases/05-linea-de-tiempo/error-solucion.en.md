---
original: 5198f422eb68
---
# Solution: the report for Marta

The wrong ones are **3**, **5** and **8**.

## The three wrong ones

**3. The content date doesn't say how long it has been there.** **Evidence:** in `cronologia.csv`, the creation of `actualizar.sh` is `2027-06-23T05:20:31Z`. The folder that holds it was created in May 2027. The history has the command that asks for the 2025 date to be set. **Smallest test:** look for that file's four lines and look at the one with the `b`. **What was needed:** reading the four dates together. The content date can be set by hand; the creation date, on this disk, is from that night.

**5. The access date keeps one read, not the count.** **Evidence:** in `cron.log`, the line that launches `actualizar.sh` is there 29 times, every fifteen minutes, from 05:30:01 to 12:30:01. **Smallest test:** `grep -c actualizar.sh trabajo/cron.log`. It has to give 29. **What was needed:** remembering that a file keeps a single date of each kind, and that Linux often doesn't record a new read. The log is what counts the times.

**8. There was another change, which no longer has a date.** **Evidence:** in `cambios.txt`, on the 22nd at 18:10 local time the times were fine, and on the 23rd at 08:05 Lucía found one wrong and corrected it. Between the two notes someone changed it. **Smallest test:** read the two notes and look in `cronologia.csv` for a date for the change she found. It isn't there. **What was needed:** separating “there is only one date” from “there was only one change”. The correction overwrote the earlier date.

## The ones that hold up and look like them

- **1** is correct: `auth.log` has a single accepted login that day. The two failures before it aren't accepted logins, and the report doesn't hide it: it says “accepted”.
- **2** is correct: from 05:13:05 to 05:41:10, with the same process number, 1821.
- **4** looks like 3: both use a date to say how long something has been there. 4 uses the creation date, and talks about the file that is in the image. It doesn't say there wasn't another one before: `cron.log` says it was replaced.
- **6** is correct: there are 180 lines, and 06:40:05 local time is 09:40:05 in UTC. It doesn't say the package is good.
- **7** looks like 5: both use the access date. 7 says which is the last recorded read, and not how many there were.
- **9** is correct: the log shows two failures and a login with a password. It doesn't say how they got it.
