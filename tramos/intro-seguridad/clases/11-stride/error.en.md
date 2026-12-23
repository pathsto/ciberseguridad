---
original: f5366c2f0723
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

1. Picking up another person's job by saying its number corresponds to Spoofing, noted on the student.
2. An employee's account allowing price changes, the owner's job, corresponds to Elevation of privilege, and a tested control is on record.
3. An employee denying having printed a job is settled, because the program's list shows who did it and at what time.
4. Someone changing a saved file without permission before it is printed corresponds to Tampering on the jobs folder, because it is no longer the one that was uploaded.
5. The folder filling up and the page no longer accepting jobs corresponds to Tampering on the jobs folder: someone added files.
6. A stranger reading a file in the folder has a control, because the page works with TLS.
7. The same folder can have two rows: Information disclosure and Denial of service.
8. Deletion after 48 hours is a partial control: it shortens the time for reading a file and says nothing about the copies.
9. A student denying having ordered a job is still open, because anyone can type any name and email.
10. The row about files being read can be removed: there was never a report of it happening.

Before looking at the reference, choose the four numbers. For each one write the record or rule that refutes it, the corrected sentence and which question would stop being asked by believing it. Then defend two statements you would leave as they are, with their record.
