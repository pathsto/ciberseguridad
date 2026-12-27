---
original: dc6d0abfe8c8
---
# Solution: six files and several stories

Your sentences may be different. The possible stories of the six cards and the dates that rule out the others do have to match. In the tests, what you saw on your system counts.

## 1. Two texts

- **These don't move the content date:** changes of owner, group, number of links or permissions: “The mtime timestamp is not changed for changes in owner, group, hard link count, or mode”.
- **The birth date** is set when the file is created and doesn't change afterwards: “set on file creation and not changed subsequently”.
- **When copying**, according to NIST, the creation date becomes that of the copy, and “The modification time will remain intact”.
- **Three reasons:** the clock doesn't have the right time, the time wasn't kept with the expected detail, or someone altered the dates.

## 3 and 4. The ten tests

This is the table on Linux with ext4 and `relatime`. The lab's automatic tests compare it on Ubuntu 24.04. In bold, what moves.

| Test | Content | Metadata | Access | Birth |
| --- | --- | --- | --- | --- |
| `crear` | **now** | **now** | **now** | **now** |
| `agregar` | **now** | **now** | same | same |
| `leer` | same | same | **now** | same |
| `leer-otra-vez` | same | same | same | same |
| `permisos` | same | **now** | same | same |
| `renombrar` | same | **now** | same | same |
| `cp` | **now** | **now** | **now** | **now** |
| `cp-p` | original | **now** | original | **now** |
| `tar` | original | **now** | **now** | **now** |
| `touch` | given | **now** | given | same |

**The original's access date.** Before `cp` it was that of the first read. `cp` also reads the file, and since `chmod` and `mv` had moved the metadata, that read was recorded. Then `cp -p` read it again and it wasn't recorded.

**The four questions:**

- **The NIST sentence** doesn't hold with `cp` and no options: the copy has a new content date. It holds with `cp -p` and with `tar`. A version that always holds: “when copying, the content date may be kept or be new; it depends on the program and its options”. What it says about creation held in the three copies, on ext4.
- **The second read** didn't move the access date. By looking at it you can't say how many times the file was read, nor that it wasn't read later.
- **What was not set back** is the metadata date, which says when `touch` was used, and the birth date. Content from 2019 in a file born today stands out, and isn't enough to say that someone wanted to deceive: `cp -p` and `tar` leave the same.
- **The prediction** is yours. The ones that fail most are `cp`, because “it is the same text”, and `leer-otra-vez`.

On macOS with APFS, the test saved in `ejemplo/macos-apfs.txt` gives something else for the birth: with `cp -p`, `tar` and `touch` it is set back too. The rule “the birth isn't set back” belongs to ext4, and not to every system.

## 5. Six cards

```csv
ficha,posibles,descartadas,otro_dato
1,2 and 4,1 birth; 3 content,"The .tar: if it turns up, see whether it has that file with that date. If not, look for a program on that machine that uses touch"
2,1 and 3,2 content; 4 birth,A backup from before yesterday: if the content is the same as today's nothing was added
3,1 and 4,2 access; 3 metadata,"A log from the program it is opened with, if it records each time. It isn't in the four dates"
4,"1, 2 and 3",4 content,"A backup from 4 October: if it was already there under that name, it wasn't written for the first time yesterday. And look for the file from March"
5,3 and 4,1 content; 2 metadata,"The .tar and the other machine: whether the .tar has that file with a 2028 date, and what time that clock shows"
6,2 and 4,1 access; 3 birth,"The other disk: with cp -p the original is still there, and with mv it is not"
```

- **Card 1.** If it had been there since 2019, the birth would be from 2019. The access doesn't fit either: nobody told of a read yesterday. `cp` with no options would have set yesterday's content date. The other two leave the same, and one of them is very common.
- **Card 2.** Adding a line moves the content date, unless it is set again afterwards. If it had been brought from another disk, the birth would be yesterday's. Story 3 shows why “the content is from 2026” doesn't prove that it says the same as in 2026.
- **Card 3.** The read at 18:00 isn't recorded: the access was already later than the changes and a day hadn't gone by. Yesterday's at 20:00 is: more than 29 hours had gone by. The change of permissions would have moved the metadata.
- **Card 4.** There are three. A file just written, one copied and one replaced by the editor leave the same four dates. The `.tar` would have kept the one from March.
- **Card 5.** A future date isn't impossible: it comes from another clock or from `touch`. If a line had been added at 19:00, the content would be from that time. If nobody had touched it after 18:20, the metadata would be from that time.
- **Card 6.** `cp -p` and `mv` from another disk also keep the access. `tar` leaves it new. If it had been there since March, it would have been born in March.

If in 1, 2, 5 or 6 you chose other data, it counts if it comes out differently depending on the story. The command history is also useful in almost all of them, if it is there and nobody touched it.

## 6. What if the clock was wrong?

**What is odd:** `archivo` received `contactos.csv` 39 minutes and 32 seconds before the time that file shows as its birth.

**Two explanations:**

- the clock of `guiones` was ahead that day. If that is it, by at least that much;
- the file that was sent was another one, with the same name. Afterwards it was replaced, for example when saving it with an editor or by deleting the earlier one and copying another in its place.

**To tell them apart:** look in the log of `guiones` for whether the clock was corrected, and by how much. Another: compare the time of other files from that day that were also sent to `archivo`. If they are all shifted by the same amount, it was the clock. Comparing the content of the two `contactos.csv` helps less: an editor can save a new one without changing anything.

```csv
numero,hora_hecho,hora_anotado,quien,tipo,que,motivo,evidencia,corrige
1,2027-10-05T16:30:12Z,2027-10-06T12:20:00Z,ivan,hecho,Someone created contactos.csv at 16:30:12Z,,card 4,
2,2027-10-06T12:00:00Z,2027-10-06T12:40:00Z,ivan,hecho,The disk of guiones shows 2027-10-05T16:30:12Z in the four dates of contactos.csv,It isn't known whether it was written or copied or whether the clock was right,stat on the 6th at 12:00Z,1
3,2027-10-05T15:50:40Z,2027-10-06T12:41:00Z,ivan,hecho,archivo received a contactos.csv from guiones,,log of archivo,
4,2027-10-06T12:42:00Z,2027-10-06T12:42:00Z,ivan,pregunta,Was the clock of guiones ahead or was the file replaced after it was sent?,It arrived 39 minutes and 32 seconds before the time it shows as its birth,entries 2 and 3,
```

Entry 1 is still there. Entry 2 says what anyone can look at again. Entry 3 wasn't asked for: it helps to understand the question. With this line you still can't write “the clock was ahead”.

## 7. The trout farm

**`raciones.csv`.** On the 19th at 23:40:10 something in the metadata changed.

- **Possible:** its name or its permissions were changed. Also, that someone changed the content and set the date of the 12th again with `touch -m`.
- **Ruled out:** that a line was added to it that night, and nothing else: the **content** would be from the 19th. Also, that it was copied there that night: the **birth** would be from the 19th.
- **Other data:** a backup from between the 12th and the 19th. If the content is the same as today's, the rations weren't changed.

**`pedidos.csv`.** The file that is there today shows as born on the 19th at 23:41:55.

- **Possible:** it was written then; it was copied with `cp` from an older one; an editor replaced it.
- **Ruled out:** that it was taken out of a `.tar` that kept it with a date of the 10th: the **content** would be from the 10th. Also, that it is the same file from the 10th with one more line: the **birth** would be earlier.
- **Other data:** the email attachment. If the text is the same, the orders were already written on the 10th.

**To Noemí, for example:** “On the 19th at 23:40, by that computer's clock, something changed in `raciones.csv`. It may have been only the name or a permission; to know whether the amounts changed it has to be compared with an earlier copy. The orders file that is there appeared a minute and a half later, and that doesn't say it was written that day: there was already one with that name on the 10th. We don't know who it was or whether the clock was right that night.”

Another answer counts if it doesn't say who, doesn't state that the rations changed or that they are intact, and names what is still to be looked at.

## The line that was missing in the second reading

**It doesn't fit.** If a line had been added on 14 September, the **content** would be from that day. The birth doesn't fit either: the file would have to have been there from before.
