---
original: 9c7820565b1a
---
# A hash compares, it has no opinions (7 min)

A **hash function** takes data of any length and returns a result of fixed length. That result is called a **hash**, or a fingerprint. With SHA-256 it’s 256 bits (a bit is 0 or 1), written as 64 hexadecimal digits: from 0 to 9 and from `a` to `f`.

Three things about SHA-256 are enough to start:

- **The same data always gives the same hash.** On your machine, on mine and ten years from now.
- **A tiny change gives another hash**, a very different one. Look at what happens when a single digit changes:

  ```text
  pieza roja, 41 x 18 mm   48eb32b8d289…
  pieza roja, 41 x 19 mm   8c1e3799d8af…
  ```

- **It has no key.** Whoever has the file can compute its hash. You don’t need permission, or to be the person who wrote it.

The third one is the most often forgotten, and everything else follows from it.

> **Source:** the first two paragraphs and the idea of comparing two hashes come from [SP 800-175B Rev. 1](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-175Br1.pdf), §3.1, by Elaine Barker, NIST, public domain in the United States. Changes: summary and our own examples, computed with Python.

## A worked case

**Fictional case.** A stained glass workshop publishes three cutting templates in a shared folder. In the same folder it leaves `HUELLAS.txt`, the list with the SHA-256 of each one. Another workshop downloads the folder on Wednesday and runs the check:

```text
borde.csv: OK
escalera.csv: OK
roseton.csv: OK
```

Can they cut the glass? Let’s take it step by step.

1. **What the program did.** It computed the hash of each file you downloaded and compared it with the one written in the list you downloaded. Nothing else.
2. **What is proven.** That each file matches **that list**. It doesn’t look at who wrote it or when.
3. **Who could have written the list.** It’s in the same folder. Whoever can change `roseton.csv` there can also change `HUELLAS.txt`. Running the same command the workshop used is enough.
4. **The conclusion.** If someone got into the folder on Tuesday, changed a measurement and rebuilt the list, on Wednesday you see exactly these three `OK` lines. This output can’t tell that case from the normal one.

The NIST guide puts it this way: if a hash is used alone, there’s no assurance that someone hasn’t altered the data and computed a new hash. That’s why it doesn’t recommend using it alone, unless that risk is very low. Its example is data sent by a trusted source, when all you want to notice is damage along the way.

> **Source:** adapted from [SP 800-175B Rev. 1](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-175Br1.pdf), §4.2.1, by Elaine Barker, NIST, public domain in the United States. Changes: summary and our own case.

## A failure doesn’t rebuild the list

So is the list in the same folder useless? It’s useful for something else. If the download is cut off and you end up with half of `roseton.csv`, the check gives `FAILED`. A dropped connection damages a file, but it doesn’t bother to update the list.

That’s the difference that matters. **A failure changes only one thing. A person, or a program with permission, can change both.**

And there’s something no list tells you, wherever it is: whether the measurements are right. The hash of a wrong template is as valid as the hash of a good one.
