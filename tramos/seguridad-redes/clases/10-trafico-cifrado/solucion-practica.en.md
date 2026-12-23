---
original: 45476ad81dde
---
# A reference solution

Your sentences can be different. What has to match is the category, that the line is enough and that the missing data could change the answer.

## 1. What ECH hides and what is in the records

- **The data that stayed visible.** The site’s name in the first message: “perhaps the most sensitive information left unencrypted in TLS 1.3”.
- **What is still known.** Which provider it connects to: “reveals that a client is connecting to a particular service provider, but does not reveal which server from the anonymity set terminates the connection”.
- **The two other ways.** “plaintext client DNS queries or visible server IP addresses”: an unencrypted DNS query or the address, if there is a single site there.

The four connections:

| Connection | Lines |
| --- | --- |
| `planos` | `D01` `F01` `F02` `T01` |
| `mostrador` | `F03` `F04` `T02` |
| `taller` | `F05` `F06` `X01` and, from the proxy, `D02` `F07` `F08` `T03` |
| `oficina` | `D03` `E01` `F09` `F10` `T04` `E02` |

**What is odd.** `mostrador` is missing the DNS query. It may have asked another server over encrypted DNS, have had the answer cached since before 14:00 or have the address written in. `taller` has four flows because there is a proxy: two between the computer and the proxy and two between the proxy and the site.

**What this doesn’t show:** that `F07` carries exactly what `taller` sent through `F05`. The name, the time and the sizes make it very reasonable, and no record says so.

## 2. The twelve claims

Five end up proven, four compatible and three without evidence.

| No. | Category | Lines | Missing data |
| --- | --- | --- | --- |
| 1 | proven | `T02` | |
| 2 | compatible | `F01` | What it sent: the log of the program on `planos` or the server’s |
| 3 | compatible | `X01` | Who was at the computer at that time |
| 4 | proven | `E02` | |
| 5 | without evidence | | What the data sent contained |
| 6 | proven | `X01` | |
| 7 | compatible | `T02` | The name in the encrypted part, or the one the program asked for |
| 8 | without evidence | | The site that was requested |
| 9 | proven | `F01` | |
| 10 | without evidence | | The path: that computer’s history or the site’s log |
| 11 | proven | `D03` | |
| 12 | compatible | `F09` `E02` | What else `oficina` sent over that connection |

Why, and which other reading they allow:

- **1.** `T02` says the encrypted connection was established. `F03` and `F04` are also enough: thousands of packets in both directions.
- **2.** More than 4 MB went out to an address that `T01` ties to `moldes.example`. It could also have been a form with photos, a sync of many small changes or a video call. `T01` alone isn’t enough: it speaks about the name, not about an upload.
- **3.** `X01` has the account `eusebio`. Someone else could have used it, if it was left open or if another person knows the password, or a program with nobody there.
- **4.** `E02` names the file, the destination and the server’s 201 response, which means “created”. `E01` isn’t enough: it says it started. Neither is `F09`: it has the right size and doesn’t have the name.
- **5.** “Customer data” doesn’t come from any line. That nothing denies it doesn’t make it compatible.
- **6.** `X01` joins computer, name and port. `T03` has the name, but its source is the proxy.
- **7.** `T02` shows `portada.example` and ECH. It may be a provider’s public name, with another site inside. It may also be the site, if the extension was GREASE.
- **8.** No line speaks about betting. That the name is covered is a reason for not knowing, not a clue about what is underneath.
- **9.** `F01`: 4,262,310 bytes. `F02` is the return direction.
- **10.** What reaches the proxy is `repuestos.example:443`. The path travels encrypted.
- **11.** `D03`, exactly as written.
- **12.** `F09` carries 2,345,500 bytes of data, once you subtract the IP and TCP headers, and the file weighs 2,340,112. The difference, 5,388 bytes, is explained by what TLS and the request add. A small file also fits in there.

The second one in the case to complete, the price list on `gases.example`, is without evidence for the same reason as 10.

## 3. Check and correct

The ones most often corrected:

- **5 or 8 as compatible.** The question answered was “could it be?” instead of “which line points to it?”.
- **3 as proven.** The line says `eusebio`, and the sentence speaks about a person.
- **7 as proven.** The name is in view, and the sentence says “used” and “no other”.

The word that asks for too much is usually a verb, such as “uploaded”, “used” or “opened”, or a “no other”.

## 4. A round with other records

Round 3:

| No. | Category | Lines | Missing data |
| --- | --- | --- | --- |
| R1 | proven | `T103` | |
| R2 | compatible | `F107` | What it sent: the log of the program used on `deposito` |
| R3 | compatible | `F101` `X101` | What it sent: the log of the program used on `barniz` |
| R4 | without evidence | | The path: the `barniz` history or the site’s log |
| R5 | proven | `E102` | |
| R6 | proven | `T102` | |

- `embalaje` has its own log, and `deposito` and `barniz` don’t. That’s why “uploaded a file” is proven for the first and compatible for the other two.
- On `embalaje`, TLS shows `entrada.example` and the backup program logged `envios.example`. They don’t contradict each other: the first is the outer name, and the second, the one the program asked for.
- A line that would make R2 proven: `E103 … deposito copiador copias subida-terminada archivo=pedido-31.pdf bytes=2310000 destino=botoneras.example respuesta=201`. It is made up to show which fields are needed; it isn’t added to the records.

If you got another round, `check.sh` reviews all of it, except the missing data.

## 5. Choose which record to add

| | Answered by | Collects the least |
| --- | --- | --- |
| **P1** | a and d | **a**: one program, one computer. I would leave out the full folder if it contains customers’ names |
| **P2** | b, c and d | **b**: the destination name, without the page or the account. Not collecting anything is also valid: see below |
| **P3** | e | **e**: a test with that file |

- `f` answers none: it keeps more of the same, encrypted.
- `c` doesn’t answer P1: a history says which pages were opened, not which files a program sent.
- The period and who reads it are up to you. An example: 30 days, because complaints about patterns arrive within the week, and whoever runs the workshop reads it when there is a complaint.

The comparison for P1:

| | a. Upload log | d. Decrypting in the middle |
| --- | --- | --- |
| What it answers | Which file, when, where to and whether the server accepted it | The same, if someone rebuilds the file from the content |
| What extra it collects | Almost nothing | Everyone’s passwords, messages and pages |
| What changes on the computers | One program’s configuration | They all start trusting an authority of your own |
| What stays unanswered | What is sent with another program | Who was at the keyboard |

**P3 isn’t answered by decrypting.** Watching the copy go by doesn’t say whether it can be opened later. **P2 can stay unanswered**, and that’s fine: if nobody has a problem to solve, knowing which sites `mostrador` goes to is curiosity. If you decide to look, the people who use that computer have to know beforehand.

## 6. The puppet workshop

1. **Proven**, with T1.
2. **Refuted**, with E2: the program logged that the upload failed, and there is no other connection in that time.
3. **Compatible**, with E1. What’s missing is who was at the computer: Inés’s account was opened 22 seconds earlier, and someone else may have carried on.
4. **Proven**, with E2, which names the file and the destination.
5. **Without evidence.** No line speaks about why the site was opened. What’s missing is asking whoever was using it.
6. **Refuted**, with F1: `hilos` sent 9,800 bytes in the whole half hour.
7. **Compatible**, with F3 and E2. It is the simplest explanation, and what’s missing is for the program to say how many bytes of that file it sent: others could also have gone out over the same connection.

**T2 and E2 don’t contradict each other.** With ECH, the sensor reads the outer name, `acceso.example`. The program logs the site it asked for, `archivo-obras.example`.

**The question that matters** is whether the play is safe. You answer it by checking on `archivo-obras.example` whether the file is complete, and uploading it again if it isn’t. Decrypting would have shown pieces of a video, not whether it was stored.

**Instead of point 5:** “At 20:10, from `hilos`, `bocetos.example` was requested and 61,200 bytes were received. We don’t know what was looked at or why.”

## What was left pending in the third reading

The claim to decide is “the customer received the sketch”, or at least “the service delivered it”. It is answered by the record of that delivery at the delivery service, which says whether it was delivered and when. The flow only shows that 2 MB went out. To the manager: decrypting everything would show the sketch going out, which is already taken as true, and not whether it arrived. It would also collect everyone’s private data. For next time, asking the service for a delivery notice is enough.
