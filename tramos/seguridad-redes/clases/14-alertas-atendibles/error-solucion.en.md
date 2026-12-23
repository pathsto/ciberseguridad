---
original: 4ecad77e7075
---
# Solution: the 15:10 report

The wrong ones are **4**, **6** and **9**.

## The three wrong ones

**4. `allowed` is about the sensor, not the server.** It means that this rule didn’t block the request. **Evidence:** W02 shows that `web` answered 404, and E03 says there’s no WordPress there. **Minimum test:** look in `web.csv` for the requests from `203.0.113.60`. If any had a 200, it would need checking. There’s none. **What it took:** asking who wrote each field and about what.

**6. What a host keeps isn’t what it sends.** **Evidence:** lines F33 to F57 carry addresses, times and bytes. The connection goes to port 443 and no file shows the content. **Minimum test:** ask Celeste, and check on `oficina` which program opened that connection and which files it read. They could be contracts or a video. **What it took:** separating what’s at stake, which justifies handling it now, from what happened.

**9. The backup exists, but it won’t wait until tomorrow.** **Evidence:** T03 says that at 16:00 the daily backup overwrites the previous one, and E02, that there’s room for only one. If nobody pauses it, it will save the already changed files. **Minimum test:** check whether the 16:00 backup is paused and open a drawing from the 13:41 backup. It should open. **What it took:** reading the first half, which is true, and looking for what could change it.

## The ones that hold and look similar

- **1** compares five pieces of data with the calendar. F04 has 6.48 GB and about 6.5 were expected. **2** does the same and doesn’t get carried away by the number.
- **3** is correct: T04 sets a date for the fix, it doesn’t say it’s done.
- **5** looks like 6. It stays with what the seven outbound lines add up to, and the last one reaches 15:09:59.
- **7** is correct: whoever made the request wrote the text, and there’s no such test in the calendar.
- **8** says account and address, which are in R03 to R11. It doesn’t say Nélida did it.
- **10** comes from E06: the machine works with the drawing already loaded. Turning it off would be another matter (T05).
