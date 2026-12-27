---
original: 1bab7013cdec
---
# Solution: the studio's floppy disk

Your sentences can be different. The image is the same for everyone, so the numbers and the hashes have to match. The output is from `leer.py`, run on 27 December 2026 with Python 3.14.

## 1. Two texts

- **What is marked:** the information in the directory that points to where the file is. NIST says that the file “is typically not erased from the media”. The system can overwrite a part or all of it “at any time”.
- **The other 25 KB:** they are unused space inside the last unit (*slack space*) and “may hold residual data such as portions of deleted files”.
- **`0xE5`:** that the entry was deleted or is available. Whoever recovers has to replace that byte with an ordinary character: the original letter isn't there.
- **A free cluster** has the number zero.

## 2. Receive the image

All three hashes are the one in `disquete.sha256`. That they match says that your copy is the same as the image you were given. It doesn't say what happened to the floppy disk before.

## 3. Thirty-two bytes by hand

```text
$ python3 leer.py xxd trabajo/copia.img 9728 160
00002600: 4755 4941 2020 2020 5458 5420 0000 0050  GUIA    TXT ...P
00002610: e55e 265f 0000 8052 e55e 0200 1405 0000  .^&_...R.^......
00002620: e54f 4349 4f53 2020 5458 5420 0000 c04b  .OCIOS  TXT ...K
00002630: ec5e 1e5f 0000 8090 fa5e 0500 640b 0000  .^._.....^..d...
00002640: e549 5354 4120 2020 5458 5420 0000 4089  .ISTA   TXT ..@.
00002650: 135f 155f 0000 405d 145f 0b00 5e07 0000  ._._..@]._..^...
00002660: e54f 4e56 454e 494f 5458 5420 0000 0080  .ONVENIOTXT ....
00002670: 175f 175f 0000 8084 175f 0f00 4005 0000  ._._....._..@...
00002680: 4752 494c 4c41 2020 5458 5420 0000 0048  GRILLA  TXT ...H
00002690: 265f 265f 0000 c04b 265f 0900 5a09 0000  &_&_...K&_..Z...
```

| Entry | Name | First cluster | Size |
| --- | --- | --- | --- |
| 4 | `_OCIOS.TXT` | `0500` → `0x0005` = 5 | `640b` → `0x0b64` = 2,916 |
| 5 | `_ISTA.TXT` | `0b00` → `0x000b` = 11 | `5e07` → `0x075e` = 1,886 |
| 6 | `_ONVENIO.TXT` | `0f00` → `0x000f` = 15 | `4005` → `0x0540` = 1,344 |

The first entry, `GUIA.TXT`, has an `e5` in the second line, and it isn't deleted: only the **first** byte of the entry counts. There it is part of a date.

**Entry 5** can be `LISTA` (list), `PISTA` (track) or `VISTA` (view), among others. With the entry alone you can't choose.

## 4. Predict

Entry 3 uses sectors 33 to 35, which are clusters 2 to 4. Entry 7 is split:

```text
$ python3 leer.py istat trabajo/copia.img 7
Directory Entry: 7
Allocated
File Attributes: File, Archive
Size: 2394
Name: GRILLA.TXT

Directory Entry Times:
Written:	2027-09-06 09:30:00 (UTC)
Accessed:	2027-09-06 00:00:00 (UTC)
Created:	2027-09-06 09:00:00 (UTC)

Sectors:
40 41 46 47 48 
```

They are clusters 9, 10, 15, 16 and 17. They aren't in a row: so “the deleted ones were in a row” is an assumption, and it can fail.

```csv
entrada,nombre,tamano,primer_cluster,clusters,ocupados,prediccion,coincide
4,_OCIOS.TXT,2916,5,5-10,9-10,in part,no
5,_ISTA.TXT,1886,11,11-14,none,complete,yes
6,_ONVENIO.TXT,1344,15,15-17,15-17,nothing,no
```

The sum for 4: 2,916 ÷ 512 = 5.7, which is six clusters. If you predicted something else, don't change it: it is worth more to know what you didn't see.

## 5. Take out, compare and open

```text
$ python3 revisar.py recuperados
fine   recuperado-4.txt: its hash is NOT the one from before it was deleted
fine   recuperado-5.txt: its hash is the one from before it was deleted
fine   recuperado-6.txt: its hash is NOT the one from before it was deleted

This part is done.
```

- **4 is 2,916 bytes, the same as its entry, and it isn't complete.** The cut falls at byte 2,048, in the middle of a line:

  ```text
  $ grep -a -n "^056" trabajo/recuperado-4.txt
  57:056  Irma C.  cuota pendiente   Sabado 21 de agosto de 2027                  
  ```

  What follows is the beginning of entry 5. It reads straight on, and that is the danger.
- **5** is the same as the original.
- **6** is 512 bytes, and its entry says 1,344. It is a piece of `GRILLA.TXT` (the programme schedule), from Thursday morning on. There isn't a single letter of the agreement (`CONVENIO`). Nor was a remnant left in the part of its last cluster that `GRILLA.TXT` didn't fill: `xxd -s 24922 -l 166 trabajo/copia.img` shows only zeros. None could be left: the agreement had 320 bytes in that cluster, if it was in clusters in a row, and `GRILLA.TXT` takes up 346.
- **`istat` for 4** shows sectors 36 to 39, 42 and 43: clusters 5 to 8, 11 and 12. It isn't where the file was. It is what `icat` reads today: it skips 9 and 10, which are in use, and makes up the size with 11 and 12, which belonged to entry 5.

Clusters 5 to 8 have the first 2,048 bytes of the list: 55 whole members and one cut off.

## 6. What Marta is told

```text
archivo_4: There was a file _OCIOS.TXT of 2,916 bytes on the floppy disk. Part of it was recovered: what can be read goes up to member 055, and 056 is cut off. What follows belongs to another file. If _OCIOS.TXT was in clusters in a row, GRILLA.TXT uses two of the six today.
archivo_5: There was a file _ISTA.TXT of 1,886 bytes on the floppy disk. What was recovered is the same as the original, because it matches the hash saved before it was deleted. It is a list of 40 tracks.
archivo_6: There was a file _ONVENIO.TXT of 1,344 bytes on the floppy disk. Nothing of its content was recovered: what icat returns is a piece of GRILLA.TXT.
quien_los_borro: This floppy disk doesn't say. The entry doesn't keep which account or which person did it, or when. Someone would have to ask who used the disk and see whether the machine in the studio keeps any log.
leyeron_la_lista: It isn't known. The entry has 30 August as its access date: it may be someone who read it, or a program that went through the disk. It doesn't say which of the two happened, or whether anyone copied it.
```

- **“If `_OCIOS.TXT` was in clusters in a row”** is an assumption. What can be read supports it for the first four, which have the list in order. For the other two there is no proof in the image: you only see it in `armar.py`.
- **With that same assumption, when `_OCIOS.TXT` was deleted can be narrowed down:** before `GRILLA.TXT` took clusters 9 and 10. `GRILLA.TXT` was last written on 6 September at 9:30, if the machine's clock was right. The same can't be said about `_ISTA.TXT`: nobody took its clusters.
- **Marta** isn't told “I got the list back”. Marta is told that there are 55 members, that the rest is missing and that it is a good idea to look for another copy.

The reference log:

```csv
numero,hora_hecho,hora_anotado,quien,tipo,que,motivo,evidencia,corrige
1,2027-09-09T14:05:00Z,2027-09-09T14:07:00Z,ivan,accion,Copy original.img to copia.img and compare the hashes: they match,Work without touching the original,"SHA-256 1338bb84…5e7d, in disquete.sha256",
2,2027-09-09T15:20:00Z,2027-09-09T15:22:00Z,ivan,hecho,"Of the three deleted files, only the one in entry 5 matches the hash from before",,revisar.py recuperados and hashes-antes.csv,
3,2027-09-09T15:30:00Z,2027-09-09T15:31:00Z,ivan,pregunta,Is there another copy of the list of members?,"On the floppy disk, the list is cut off at member 056",recuperado-4.txt,
```

**The name of entry 5** was `LISTA.TXT`. The text talks about tracks (`Pista`), and that suggested `PISTA`. The content helps you imagine the name and doesn't prove it.

## 7. The watchmaker's workshop

| Entry | Name | Size | First cluster | If they were in a row |
| --- | --- | --- | --- | --- |
| 4 | `_RECIOS.TXT` | `6c07` → 1,900 | 8 | 8 to 11 |
| 5 | `_EDIDOS.TXT` | `a406` → 1,700 | 10 | 10 to 13 |
| 6 | `_LIENTES.TXT` | `d007` → 2,000 | 20 | 20 to 23 |

2. **4 can't be taken as complete, and most likely it isn't.** Clusters 10 and 11 belonged to both 4 and 5. 5 was created 17 days after 4 was last written, so it wrote over it. That they are free today only says that both were deleted. `icat` will return 1,900 bytes: half prices and half orders. All this assumes that both files were in a row and that the dates are true. Opening it shows whether that is so.
3. **About 5:** there was a file `_EDIDOS.TXT` of 1,700 bytes, and it may be complete. No entry that can be seen wrote there afterwards. To claim it you need something from outside: a copy, a hash or someone who has the orders on paper.
4. **The 512 bytes of 6 belong to `TURNOS.TXT`,** which uses cluster 20 today. There are 512, and `TURNOS.TXT` may have less text than that. It doesn't mean that nothing is left: clusters 21 to 23 are free and may have the rest of the list. `icat` doesn't show them, because it stops at the first one. You look at them directly, with `xxd` and the position: cluster 21 is sector 52, byte 26,624.
5. **To Ramiro:** “The floppy disk shows that there was a file `_LIENTES.TXT`, last written on 22 March. It doesn't say who deleted it or whether anyone copied it. I can look for whether a part is left. For the rest you have to ask or look at the machines where it was used”.

If for 4 you wrote “it isn't known whether it is complete” and explained the clash with 5, that is right too.

## The line that was missing in the second reading

| Entry | Size | First cluster | Used | In use today | What to expect |
| --- | --- | --- | --- | --- | --- |
| `_ORARIOS.TXT` | 1,800 | 19 | 19 to 22 | 21 | At most, a part |

`icat` will read 19, 20, 22 and 23. 23 didn't belong to that file, and the content of 21 is missing in the middle.
