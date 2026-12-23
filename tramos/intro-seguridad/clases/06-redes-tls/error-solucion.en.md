---
original: ce7881c294ff
---
# Review of the report

- **3.** Reverse the four groups of C: you get 4c 55 4e 41, LUNA. That rebuilds the mark that was sent. Now look at the last column: C lacks the proof the archive requires to document arrival. Correct it to “LUNA sent, reception not documented”. Line 7 compares proposed marks without claiming they arrived.
- **5.** Mark the rows that meet “four or more”. All six remain, including the four that measure exactly four. In the lab, compare `tcp.len >= 4` with `tcp.len > 4`: only the second filter leaves two. Line 9 uses that strict boundary.
- **6.** A and F have 26 bytes and start with the same four groups. By design one carries LUNA and the other RAMA. Swap the two marks in your hypothesis: both assignments are consistent with every visible field. Write down “mark of F undetermined” and ask for the receiver's proof for port 53231. The error is attributing it from those data, even if you happen to be right. Line 8 only compares the prefix.

In **1**, B and D record RAMA and their four bytes are in different orders. In **2**, C starts with 41 and the direct sequence for LUNA starts with 4c. Since the payload has only four bytes, there is no other position where the complete word could start. In **4**, B and D go to port 55000 from 52112 and 53189, respectively. In **7**, reversing C gives E's direct payload. In **8**, the comparison is limited to the four published groups, not the complete payload. In **9**, “more than four” excludes the four rows that measure exactly four bytes: A and F remain.
