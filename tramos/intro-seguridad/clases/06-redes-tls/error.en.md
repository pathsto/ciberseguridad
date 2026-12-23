---
original: 0d78f1e34377
---
# The archive's report · 20 min

**Fictional teaching case.** A municipal archive is testing its label printer. The table gathers the six transmissions of one complete local round, reordered: each mode was tried once with LUNA and once with RAMA. Only the first four bytes of each TCP payload are shown. To review the report, three received marks were covered. The dash marks a withdrawn piece of data, not a delivery failure.

| Row | Source port | Destination port | Payload bytes | Start of the payload | Mode according to the endpoints | Received mark |
| --- | --- | --- | ---: | --- | --- | --- |
| A | 51692 | 55000 | 26 | 17 03 03 00 | TLSv1.3 | — |
| B | 52112 | 55000 | 4 | 41 4d 41 52 | inverso | RAMA |
| C | 51571 | 55000 | 4 | 41 4e 55 4c | inverso | — |
| D | 53189 | 55000 | 4 | 52 41 4d 41 | directo | RAMA |
| E | 51504 | 55000 | 4 | 4c 55 4e 41 | directo | LUNA |
| F | 53231 | 55000 | 26 | 17 03 03 00 | TLSv1.3 | — |

The modes keep the lab's labels: `directo` (direct) and `inverso` (reversed). The shift used a display filter for payloads of at least four bytes. The source port identifies each test within this table. To document reception, the archive requires proof from the receiver in the last column.

There are **three errors** in the report. Before checking, choose the lines you would dispute. For each error, cite the evidence that refutes it, a correction and the minimal test with these rows or with your lab. Also defend two lines you would keep. You do not need to create another round.

1. To compare B with D we wrote down the same received mark and two payloads in different orders.
2. In C, searching for LUNA in direct order gives zero matches in the four bytes.
3. C's entry proves that LUNA arrived when the four groups of the transmission are reversed.
4. In B and D the destination port matches, but the two source ports are different.
5. The shift report counts two visible transmissions after applying the size filter.
6. Comparing the length and prefix of A and F, we can assign the mark LUNA to the latter.
7. Comparing C and E, we can propose LUNA for both despite their different starting order.
8. The four visible groups in A match those in F up to the limit of the sample.
9. A filter that asks for more than four bytes leaves only A and F in view, the two with 26.
