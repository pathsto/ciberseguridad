---
original: f85f5640955f
---
# The Hilo Once report

## Ten statements (20 min)

**Fictional case.** Hilo Once is a knitting cooperative that sells online. Someone wrote a report on two topics: who does what in security and how the review of its threat model went. This is what is on record:

- **H1.** Delfina installs the programs, creates the accounts and tests the backups. On the payslip, the job is called “Administration”.
- **H2.** Every three months Bruno compares what the policy says with what happens, and signs a report. Bruno does not install or administer anything.
- **H3.** Two people read the model. One has worked in security for ten years; the other started this year.
- **H4.** Row 3: “Someone without an account sees the orders”. On Tuesday it was tried without an account and it did not open. The person with more years asks to remove it; the other one, to keep it with its control.
- **H5.** Row 6: “The warehouse camera stops recording and nobody notices”. There is no record of whether anyone checks it.
- **H6.** Between them, the two reviews found five flaws. All of them were fixed.
- **H7.** The report uses NICE *Components* 2.2.0 and the 2022 ECSF profiles.

The report has **four errors**:

1. Delfina does security tasks that are in the frameworks, even though the job is called “Administration”.
2. What Bruno does resembles Security Control Assessment, in NICE, because it assesses something Bruno does not administer.
3. Each ECSF profile is equivalent to a group of three or four NICE roles.
4. If Bruno starts creating accounts, someone else would have to review that part.
5. NICE has no role called Penetration Tester, but it names that task within other roles.
6. Row 3 is removed, because the more experienced person asks for it.
7. Row 6 stays open, so someone still has to ask who checks the camera.
8. With the five flaws fixed, the model has no threats left to find.
9. An old text that counts seven NICE categories may be right, because it describes another version.
10. Hilo Once needs to cover all 12 ECSF profiles to comply with the framework.

Before looking at the reference, choose the four numbers. For each one, write the record or the rule that refutes it, the corrected sentence and what wrong decision would come from believing it. Then defend two statements you would leave as they are.
