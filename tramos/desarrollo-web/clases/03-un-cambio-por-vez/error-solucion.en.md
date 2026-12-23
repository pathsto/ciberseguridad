---
original: 30c1b34c4e23
---
# Solution: the garden’s notes

The wrong ones are **2**, **6** and **7**. Each test was run on a new copy of `trabajo/huerta`.

## The three wrong ones

**2. Deleting a branch that’s already merged doesn’t take its commits out of `main`.** A branch is a name that points to a commit. After the merge, `1503cd6` is also part of `main`. **Smallest test:** `git branch -d compost` and then `git log --oneline`. Git answers `Deleted branch compost (was 1503cd6).` and “Sumar la compostera nueva” is still on the list. **What it took:** looking in the history of `main` to see whether the commit was already there.

**6. What goes in is what was staged, not what was written afterwards.** `git add` copies the file as it is at that moment. **Smallest test:** add a line, `git add herramientas.txt`, add another and run `git diff --staged`: it shows only the first. `git diff` shows the second. With `git add herramientas.txt` again, both would go in. **What it took:** asking which place each line is in.

**7. `.gitignore` doesn’t affect a file that’s already tracked.** `telefonos.txt` has been in the history since the first commit, and nobody ran `git rm --cached`. **Smallest test:** change a line in the file and run `git status --short`, the short version of `git status`. It gives ` M telefonos.txt`, with M for modified. **What it took:** finding out whether Git was already tracking it before trusting the rule.

## The correct ones

- **5** looks like 7, and it’s correct: `telefonos-2.txt` is a new file, and the rule names another one. To cover both you’d need a pattern such as `telefonos*.txt`.
- **8** and **9** are about the same places as 6, and they’re correct. In 8, everything is staged and there’s no difference left between the folder and the staging area. In 9, what’s staged changes and the folder doesn’t.
- **1** is correct: it’s the commit from reading 2, which was separated from Irene’s with `git add -p`.
- **3** is correct: Irene came in with another commit, `2741863`. The opposite change touched a single line.
- **4** is correct: a revert is a commit like any other, and it can be undone too. That leaves nine.

**7** is the one most worth remembering. Whoever believes it runs a `git add .` without worrying and saves the list of phone numbers once more, with the new data.

> **Source:** that `.gitignore` doesn’t affect files that are already tracked, from the [gitignore manual](https://git-scm.com/docs/gitignore); what `git restore --staged` does, from its [manual](https://git-scm.com/docs/git-restore); both by the Git project, GPL-2.0, link and paraphrase only. The case and the outputs are our own.
