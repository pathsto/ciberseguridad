---
original: 63dea797114b
---
# Separate, merge and undo

**Help allowed: documentation** in parts 1 to 5: the readings, the lab’s `README.en.md` and the pages named here. It’s for looking up how a command is written, not for being handed the split already done. In part 6, **no help**. Everything is free, with no account and no internet once you’ve downloaded the path.

It’s 115 minutes in six parts. You can stop at the end of any of them: each one ends with everything saved in a commit. The best place to stop is after part 2.

**Before each commit** write down what you expect to see in `git diff --staged`: which files, which lines go out and which come in. **Then** run it and compare. If it doesn’t match, don’t save. Those notes are part of the result.

**What you need.** Git 2.28 or newer, Python 3.10 or newer, a terminal with Bash and a text editor. If you don’t have the path, `git clone https://github.com/pathsto/ciberseguridad.git` downloads it. Then, from where you cloned it:

```sh
cd ciberseguridad/tramos/desarrollo-web/labs/03-un-cambio-por-vez
git --version
bash preparar.sh
cd trabajo/arreglos
git rev-parse --show-toplevel
```

The last command says which repository you’re in. It has to end in `trabajo/arreglos`. **Check it every time you open the terminal:** the path you downloaded is also a repository, and from another folder the commands would land there.

**If something fails, don’t go on to the next step.** Write down the command and the message.

- You staged too much: `git restore --staged` and the file name takes it out of the staging area. Your lines are still in the folder.
- An editor you don’t know opened: if it’s Vim, Esc, then `:q!` and Enter. With an ordinary `git commit` that cancels the commit; write it again with `-m`. After a `git revert` it doesn’t cancel it, because Git had already written a message: check with `git log --oneline`. If the commit is there, `git reset --soft HEAD~1` takes it out and leaves the changes staged; save them with `git commit -m` and your reason.
- A long output ends in `:`. It’s a viewer: the space bar moves forward and `q` quits.
- You saved **your last** commit wrong: `git reset --soft HEAD~1` takes it out of the history and leaves its changes staged. `HEAD~1` is the commit before the current one. Then `git restore --staged .` unstages them. Use it only with a commit of yours that nobody else has, and never with the two that were already there.
- `git revert` reports a conflict, or you undid the wrong commit and haven’t saved yet: `git revert --abort` and check the number. If it answers `not uptodate`, you edited a file after the revert: run `git add` with its name and try again. That discards what you edited too.
- It’s all tangled up: go back to the lab folder, rename `trabajo` and run `bash preparar.sh` again.

## 1. What the documentation says (15 min)

- [Pro Git, §2.2](https://git-scm.com/book/en/v2/Git-Basics-Recording-Changes-to-the-Repository): “Ignoring Files” and “Viewing Your Staged and Unstaged Changes”.
- [git revert](https://git-scm.com/docs/git-revert): only “Description”, the text before “Options”.

Answer in your own words and copy the few words that support it:

1. You staged all your changes and `git diff` shows nothing. Is it an error?
2. Which two things does `git diff --staged` compare?
3. When does the book advise creating `.gitignore`, and to avoid what?
4. Does `git revert` delete the commit it undoes? What does it do instead?
5. How does your folder have to be before a `git revert`?

If a page doesn’t open, answer from the readings and note what was left unchecked.

## 2. Three mixed changes (35 min)

Fictional case. A housing cooperative uses a page for the repairs its residents ask for: `lista.html` shows them and `nuevo.html` has the form. `estilos.css` sets how they look. You don’t need to know how to write those pages: reading the lines that change is enough.

Whoever maintains them left the whole week’s work unsaved. This is their note:

> - In the form, tapping “Sector” (the area of the building) activated the “Título” (title) field. It’s already corrected: each label names in `for` the field it leads to.
> - I changed both pages to the maroon of the sign at the entrance. There’s one line in `estilos.css` and another in each page, `theme-color`, which suggests a color to the browser for its own window.
> - I downloaded `contactos.csv` to call people. It’s for the office’s use: **it must not go into the history**.

Open `nuevo.html` in the browser, from the file explorer, to see what this is about. “Enviar” (send) saves nothing: there’s no server yet.

1. Look at what’s there, without changing anything: `git log --oneline`, `git status` and `git diff`.
2. On paper, list **each line that comes in** and put its reason next to it. Which file has two reasons? Which reason is in more than one file?
3. **First commit: the correction.** With `git add -p nuevo.html` you choose hunk by hunk. Before answering each one, say which reason it belongs to. Write down what you expect, run `git diff --staged` and, if it matches, `git commit -m "…"` with your message.
4. **Second commit: the color,** all of it. Stage the files that belong with `git add` and their names. Look before saving.
5. **Third commit: keeping the contacts out.** First, write down what `git status` will stop showing. Then create the file and look:

   ```sh
   echo 'contactos.csv' > .gitignore
   git status
   ```

   `>` writes that text into a file and replaces whatever was there. Now there’s a new file to stage, and it isn’t `contactos.csv`. Follow the same cycle.
6. `git status` has to say `nothing to commit, working tree clean`. Write down what would have happened in step 4 with `git add .`, which stages everything in the folder.

**To pick it up later:** the three commits are there. Keep your list of lines and reasons.

## 3. A fourth change, on a branch (15 min)

They ask for the form to offer the Terraza (terrace) sector too: there are two repairs from there that nobody could enter.

1. `git switch -c sector-terraza` creates the branch and moves you to it.
2. In `nuevo.html`, add `<option>Terraza</option>` after the Patio line. Stage it, look at it and save it.
3. Predict: if you go back to `main` and open `nuevo.html`, will you see Terraza? Check it with `git switch main`.
4. Merge the branch with `git merge sector-terraza`. Does it say `Fast-forward`? Explain why. Open the file again.
5. Don’t delete the branch: the checker looks for it.

## 4. Undo only the color (15 min)

The cooperative goes back to blue: maroon is already used in urgent notices.

1. Find the color commit in `git log --oneline` and read it with `git show` and its number. Does it have a single reason?
2. Write down which lines will go out and which will come in, and which two things in `nuevo.html` have to stay as they are.
3. `git revert --no-commit` and its number. Look with `git diff --staged`, compare and save it with **your** reason.
4. Check, and note what you saw it with: the label is still corrected, Terraza is still there, the blue is back and the history shows the color change and its way back.

## 5. A file that was already there (15 min)

`acceso-deposito.txt` has the code for the storeroom padlock, a made-up one. It went in with the second commit, before you arrived.

1. Add it to `.gitignore`: `echo 'acceso-deposito.txt' >> .gitignore`. With `>>` it’s added at the end, without replacing what was there.
2. The cooperative changed the padlock. Write the new code, `5530`, in `acceso-deposito.txt` and save the file.
3. Predict what `git status` will show, and run it. Explain the difference from what happened with `contactos.csv`.
4. `git rm --cached acceso-deposito.txt` makes Git stop tracking it and leaves it in your folder. Run `git status` and read carefully what `deleted` means there. Stage `.gitignore` too and save both things together.
5. Find which commits it appears in, with `git log --oneline -- acceso-deposito.txt`. What comes after `--` is a file name: it shows only the commits that touched it. Take the oldest and show the file as it was: `git show NUMBER:acceso-deposito.txt`.
6. Write down why the old code is still there, why the new one isn’t, and what would have to be done if the padlock hadn’t been changed.

Write down how many things you expect to have wrong. From the lab folder (`cd ../..`), run:

```sh
bash check.sh arreglos
```

It says what’s missing (`FALTA`) in Spanish, not how to fix it; the `README.en.md` explains its lines. It doesn’t judge your messages. Read `git log --oneline` as if you hadn’t been there: does each line say what changed and why?

## 6. The toy library (20 min)

**No help.** You can look at the readings and your notes; nothing else. Fictional case. `trabajo/ludoteca` has the history of a toy library’s notice board, `cartelera.txt`. Someone else saved it. This request comes in:

> On Saturday (`Sábados`) we go back to the earlier hours. Everything else on the notice board is fine as it is today.

1. Decide which commit interests you and write down what you expect to find in it **before** opening it.
2. Carry out the request with at least one new commit. Don’t rewrite the ones that were already there.
3. Show that you changed nothing else. You choose what with.
4. From the lab folder, run `bash check.sh ludoteca`.
5. Write two sentences to the person who saved that history: what made your work harder and what you’d ask them next time. And note what can’t be known by looking only at the repository.

> **Source:** “Ignoring Files”, “Viewing Your Staged and Unstaged Changes” and “Removing Files”, from [Pro Git, §2.2](https://git-scm.com/book/en/v2/Git-Basics-Recording-Changes-to-the-Repository), by Scott Chacon and Ben Straub, CC BY-NC-SA 3.0, and the [git revert](https://git-scm.com/docs/git-revert) manual, by the Git project, GPL-2.0: link and paraphrase only. What tapping a label does, from [label](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/label), and what `theme-color` is, from [theme-color](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/meta/name/theme-color), both by MDN contributors, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/); changes: summary and translation. The cases, the pages and the programs are our own.
