---
original: 18916a75af02
---
# The La Resma review

## Ten statements (20 min)

**Fictional case.** La Resma is a copy shop. Someone reviewed its system with STRIDE. These are the records:

- **A.** The student uploads a file through the page and leaves their name and email. They have no account. The page gives them a job number.
- **B.** The order program saves the files in the jobs folder. There is no record of who can open that folder.
- **C.** The page works with TLS.
- **D.** Each employee logs in to the printing program with their own account. The program notes in a list who printed each job and at what time. The employees can edit that list.
- **E.** To pick up a job, saying its number is enough.
- **F.** Only the owner changes the prices. On Monday it was tested with an employee's account and the program rejected it.
- **G.** Each file is deleted after 48 hours. There is no record of whether there are copies.
- **H.** Nobody ever reported that a file of theirs had been read.

The review report has **four errors**:

1. Someone picking up another person's job by saying its number corresponds to Spoofing, noted on the student.
2. An employee changing the prices corresponds to Elevation of privilege, and a tested control is on record.
3. An employee denying having printed a job is settled, because the list shows who did it.
4. Someone changing a saved file without permission before it is printed corresponds to Tampering on the jobs folder.
5. The folder filling up and the page no longer accepting jobs corresponds to Tampering, because someone added files.
6. A stranger reading a file in the folder has a control, because the page works with TLS.
7. The same folder can have one row for Information disclosure and another for Denial of service.
8. Deletion after 48 hours shortens the time in which a file in the folder can be read, and says nothing about the copies.
9. A student denying having ordered a job is still open, even though the page asks for name and email.
10. The row about files being read can be removed, because there was never a report of it happening.

Before looking at the reference, choose the four numbers. For each one write the record or rule that refutes it, the corrected sentence and which question would stop being asked by believing it. Then defend two statements you would leave as they are, with their record.
