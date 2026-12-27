---
original: da8b70f3a099
---
# Three parts, lost separately (8 min)

Someone deleted a file and it no longer shows up. “Is it lost?” is the wrong question, because a file isn't a single thing. It is three, stored in different places on the disk:

| Part | What it is | What it proves if it turns up |
| --- | --- | --- |
| **Name** | What it was called | That there was an entry with that name in that folder |
| **Metadata** | Size, dates and where it started | How big it was and from which place |
| **Content** | The bytes of the file | What is in that place **today** |

One can remain while another is missing. A name without content proves that the file existed, not what it said. Content without a name shows a text, not what the file was called.

## What deleting does

NIST sums it up like this: when a file is deleted, it usually isn't wiped from the disk. The information that said where it was gets marked as deleted. The system considers that space free and can write over it whenever it wants, all of it or a part.

Deleting is like crossing out a line in the index of a notebook. The page is still there until someone uses it for something else.

## An index you can read by hand

We are going to use **FAT12**, the file system of floppy disks. It is old and simple, and its relatives FAT32 and exFAT are still on memory cards and USB sticks. It has three areas that matter:

- **The directory:** one 32-byte entry per file, with the name and the metadata.
- **The allocation table**, which gives FAT its name: it says which places are in use and, if a file uses several, which one follows which.
- **The data**, divided into **clusters**: pieces of the same size, numbered from 2.

Deleting changes the first two. In the entry, the first byte becomes `E5`. In the table, the clusters are left free, and the order they went in is lost. The data isn't touched.

## The entry, byte by byte

| Bytes | What they hold |
| --- | --- |
| 0 to 7 | The name, with spaces at the end if it is short |
| 8 to 10 | The extension. The dot isn't stored |
| 11 to 25 | Attributes and dates |
| 26 and 27 | The first cluster |
| 28 to 31 | The size, in bytes |

Bytes are counted from 0, and they are written in **hexadecimal**, which uses the digits from 0 to 9 and the letters from A to F. A is worth 10, B is 11, and so on up to F, which is 15. Each place is worth 16 times the one on its right: 1, 16, 256 and 4,096. Numbers of several bytes go the other way round from how we write them: **the one worth least goes first**.

## A solved case

**Fictional case.** At a takeaway food shop, a spreadsheet (`planilla`, in Spanish) was deleted. `xxd`, a program that shows the bytes of a file, gives this for its entry:

```text
00000000: e54c 414e 494c 4c41 5458 5420 0000 0048  .LANILLATXT ...H
00000010: 415e 6f5e 0000 8092 6f5e 1400 b004 0000  A^o^....o^......
```

On the left is the position, in the middle there are 16 bytes per line and on the right, the ones that are letters. Berta reads it like this:

1. **Byte 0: `e5`.** It is deleted. The first letter of the name was right there, and it was lost.
2. **Bytes 1 to 10:** `LANILLA` and `TXT`. Berta notes `_LANILLA.TXT`. Was it a P? That is the most likely, and the entry doesn't say so. On a USB stick, a long name is also stored in other entries, and the first letter may still be there.
3. **Bytes 26 and 27: `1400`.** They are the ones in positions 10 and 11 of the second line, counting from 0. Turned round, they give `0014`. In decimal, 1 × 16 + 4 = **20**.
4. **Bytes 28 to 31: `b004 0000`.** Turned round, they give `000004b0`. In decimal, 4 × 256 + 11 × 16 + 0 = **1,200**.

What can Berta claim? That on that disk there was a file `_LANILLA.TXT` of 1,200 bytes that started in cluster 20. What it said, not yet: the data still has to be looked at.

Before the check, cover the tables and say what changes on the disk when a file is deleted, and what stays the same.

> **Source:** what happens on deleting and that the system can overwrite a part or all of it, from §4.1.3 of [SP 800-86](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-86.pdf), by NIST; what an allocation unit or cluster is, from §4.1.2. Public domain in the United States. Changes: paraphrase. The place of each byte, the value `E5` and long names, from [File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table#Directory_entry); the areas and what the table says, from [Tabla de asignación de archivos](https://es.wikipedia.org/wiki/Tabla_de_asignaci%C3%B3n_de_archivos), in Spanish. Both are from Wikipedia, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: cut, translation and our own order. The food shop and the three parts in a table are our own.
