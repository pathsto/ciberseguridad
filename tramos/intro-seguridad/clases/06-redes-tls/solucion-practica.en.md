---
original: abae9c597586
---
# Reference contrast

In the printed round, the six lines are:

```text
1 51346 26 no TLSv1.3 RAMA
2 51882 4 si directo LUNA
3 53300 4 no inverso RAMA
4 52817 26 no TLSv1.3 LUNA
5 52684 4 no inverso LUNA
6 53777 4 si directo RAMA
```

Rows 1 and 4 remain with the filter. Both have 26 bytes of payload but deliver different words. In 2 and 6 the match starts at the first position. Row 3 delivers the same as row 6: reversing the four groups of row 3 is enough to get RAMA. In row 5 the same happens with LUNA. A negative literal search does not certify encryption. Port 55000 does not tell the modes apart either: it repeats in all six.

I would choose TLS for the path given the desk's requirement. The decisive data are the negotiation reported by the endpoints and the contrast with the controls, not what the dump looks like. Without the second sheet I would keep the counts and the matches; neither the negotiated mode nor the delivery would be established by those data. In a new round, compare by function and not by number.

I would ask separately for evidence of who can read the stored copies. Neither the match of the six lines nor a correct negotiation answers that. If your prediction was right, try to knock it down with the reversed control before accepting it.
