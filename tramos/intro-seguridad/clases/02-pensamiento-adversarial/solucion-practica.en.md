---
original: b47621b09fa5
---
# How to review your shift report

**Fictional print shop.** The names are drawn at random. Compare the reasoning with your outputs.

## Two hypotheses open to correction

- Someone inside could have wanted to discredit the new person in charge to regain influence. D1 gives context for that suspicion, but D2 asks for money, not a change of duties. Independent evidence that the note came from outside with no inside involvement would weaken that explanation.
- Someone outside could have heard about the confusion and wanted to get paid without knowing the lists. D2 fits with profit. We do not know how they found out; a reliable record that the note came exclusively from mesa would rule out that outside version.

D3 also allows that mesa entered a batch twice by mistake. Neither hypothesis explains the other action by itself. You would need to link the edit to whoever wrote the note.

## The four rows

| Compared with the closing | Compared with the later record | Decision |
|---|---|---|
| Matches in two files | Not listed | Keep both |
| Differs in one | Listed and matches | Write that name in aprobado |
| Differs in another | Not listed | Write it in pendiente and check before dispatching |

D4 lets you say that the last change has no recorded approval. Do not revert the first one. You can corroborate two differences in content, not that the quantities increased: the previous rows are missing. There is no author's signature in the hash either.

## The unnecessary permission in each case

According to D5, mesa needs `rw-`, despacho `r--` and feria `---`. Use the names from your round:

- Where you saw `-rw-r--r--`, apply `chmod o-r nombre.csv`.
- Where you saw `-rw-rw----`, apply `chmod g-w nombre.csv`.
- The other two lists already have `-rw-r-----`.

When you repeat the listing, all four end up with that last mode. Compare the four complete SHA-256 hashes in `antes.txt` with those in `despues.txt`, by name. Each pair must match. From `trabajo/copias`, `sha256sum -c ../antes.txt` (or `shasum -a 256 -c ../antes.txt`) must give four `OK` results.

The checks against the closing and the later record answer another question. If you edited the pending list again, it would still give `FAILED` against the closing and would still be outside the later record. Only by comparing with the hash from before the adjustment would you detect that second edit. Feria's possible read access before the adjustment does not prove that it read either.

If the checker accepts, you still need to justify the shift report. For example: “Keep the update that matches the later record. Set aside the other modified list and ask the office for confirmation. There is no evidence that allows attributing the note to the previous shift”. Replace the descriptions with your file names.
