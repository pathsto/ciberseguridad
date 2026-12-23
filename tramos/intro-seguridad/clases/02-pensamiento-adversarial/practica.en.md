---
original: 89a15bf140c6
---
**Help allowed:** no help on the first attempt of each task or anywhere in the report. Use only the class and the lab. When repeating a command, you may consult the local documentation (`man`) to review the syntax. Work without the web or assistants.

# The print shop's shift report (177 minutes)

**Fictional case.** Go back to the note from the opening question. The outgoing shift says there are extra boxes, but it has not yet checked the lists against the approved changes. Your task is to leave instructions so the next shift knows which list to look at before loading the truck. Do not contact anyone or try any access. You will only work with your own synthetic files.

Before each output, before the checker and before opening the solution, write down what you expect to find. Afterwards, record what matched and what you had to correct. Do not use personal data or paste paths, user names or screenshots.

## 1. Separate two stories (30 min)

Read the file. The numbers are for citing each fact in the shift report.

| Fact | What is on record |
|---|---|
| D1 | Yesterday the person in charge of dispatch changed. The previous one is still at the print shop. |
| D2 | Today there is an anonymous note asking for a payment to identify the correct list. |
| D3 | The outgoing shift counts two lists with more boxes than at closing. There is no record of who edited them. |
| D4 | The office keeps the closing hashes and a complete record of versions approved afterwards. For the exercise, both records are reliable. |
| D5 | The owner account, mesa, reads and edits the four lists. The despacho group must only read them. An account from another section, feria, is outside that group and needs no access. |

On a sheet, try two explanations for the note: one involving someone at the print shop and another involving someone outside. For each one write down the relationship with the asset, goal, possible motive, a fact in favor, a limit and the evidence that would make you discard it. Consider that the change and the note could have different authors. Also write an accidental explanation for the difference in boxes.

> **Source:** [Your Security Plan](https://ssd.eff.org/module/your-security-plan), Electronic Frontier Foundation, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Adaptation of the questions about possible adversaries to a fictional case.

## 2. Rebuild the closing (35 min)

On Linux or macOS, open a terminal in `tramos/intro-seguridad/labs/02-pensamiento-adversarial` in your local copy of the path. Use a new folder, with no previous work. Before running, estimate how many differences there will be compared with the closing and how many will remain unexplained.

```sh
bash preparar.sh
cd trabajo/copias
cat ../cierre.txt
cat ../cambios.txt
sha256sum -c ../cierre.txt
sha256sum -c ../cambios.txt
sha256sum *.csv > ../antes.txt
cat ../antes.txt
```

If you need to review the syntax after your attempt, use `man sha256sum` or `man shasum` if they are available. If you do not have `sha256sum`, replace it in the three lines with `shasum -a 256`. Run them one at a time: a difference may produce a warning and an error status. If a file is missing or cannot be read, stop and check the folder.

Here `cierre.txt` and `cambios.txt` are manifests. The second one contains only the versions approved after the closing; it does not include rejected requests. For each list, build a row with the name, match with the closing, presence in cambios, match with the approved version and decision. Use “not listed” where appropriate. Check that `antes.txt` has four complete hashes, one per file. Keep it unchanged: it is your reference from before adjusting permissions.

Identify the approved change and the pending one. Which part of D3 could you verify? Distinguish a difference in content from a difference in the number of boxes. If you want to count, read the current rows with `cat *.csv`: you did not receive the closing rows.

> **Reference for after the practice:** [sha256sum(1)](https://man7.org/linux/man-pages/man1/sha256sum.1.html), Ulrich Drepper, Scott Miller and David Madore, GNU Coreutils, option `-c`. The print shop's files and comparisons are fictional.

## 3. Keep dispatch's work going (47 min)

You are still in `trabajo/copias`. First draw the three triplets that D5 calls for. Run `ls -l *.csv` and keep from each row only the mode and the name. Use the fictional owners and groups from D5, not the ones on your machine. Assume the accounts can reach the folder and only the basic permissions apply.

For each file, write down what mesa, a despacho account that is not the owner, and feria can do. Mark the unnecessary permissions. In the affected copies, use `chmod` with the pattern `chmod clase-permiso archivo.csv`: replace clase with `g` or `o`, permiso with the unnecessary letter and archivo with the exact name. Do not touch the other copies. For a second attempt you may consult `man chmod` locally.

Predict the new mode and whether the hashes will change. After adjusting the permissions, repeat `ls -l *.csv` and the two `-c` checks from step 2, without generating `antes.txt` again. From `trabajo/copias`, record the four current hashes. If you used `shasum -a 256`, keep that replacement.

```sh
sha256sum *.csv > ../despues.txt
cat ../antes.txt ../despues.txt
sha256sum -c ../antes.txt
```

Compare, by name, the two complete hashes of each file. Write down in each row whether they match and verify your reading with the last check. What would happen if someone edited again the list that already differed from the closing? Leave the shift one piece of evidence that dispatch keeps read access and another that you kept the contents. Make clear what the listing does not prove about the note.

> **Reference for after the practice:** [chmod(1)](https://man7.org/linux/man-pages/man1/chmod.1.html), David MacKenzie and Jim Meyering, GNU Coreutils, symbolic modes. Our own instructions.

## 4. Verify your decisions (30 min)

Go back to the lab folder with `cd ../..`. In the following command replace both names with your results, with extension and without path. The command writes two lines in the form.

```sh
printf 'aprobado=%s\npendiente=%s\n' NOMBRE1.csv NOMBRE2.csv > trabajo/respuestas.txt
```

Before running `bash check.sh`, write down what it should accept and why. If it fails, compare labels and outputs with your sheet. Correct within the same round. The checker verifies the form, the content and the permissions; it does not evaluate your hypotheses.

## 5. Rewrite the shift report (35 min)

In the practice field, leave your two hypotheses with references D1 to D5, the comparison table, the modes before and after and the prediction compared with the actual result. Add a short instruction for the shift: which version to keep, which one to check with the office before using and which statement about authorship you avoided. For each finding include the evidence and what it does not prove.

Anticipate where the solution might differ. Save your attempt, compare and write down a correction or a reason to stand by your decision.
