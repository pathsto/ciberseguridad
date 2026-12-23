---
original: 676f4b2918ba
---
# Undoing isn’t erasing

## Another commit that does the opposite

The heat is over and watering goes back to 18:00. The commit that changed it isn’t the last one: Irene and the compost bin came in after it. `git log --oneline` gives its number, and `git show` with that number shows what it changed. It’s worth reading it first: the message says what someone meant to do; the lines, what they did.

`git revert` takes a commit that’s already there and applies **the opposite change**. With `--no-commit` it leaves it staged, not saved yet, so you can look at it:

```text
$ git revert --no-commit 0dc7ed6
Auto-merging turnos.txt
$ git diff --staged
diff --git a/turnos.txt b/turnos.txt
index 6d4688d..9584e9e 100644
--- a/turnos.txt
+++ b/turnos.txt
@@ -5,7 +5,7 @@ Martes: Bruno
 Miércoles: Hilda
 Jueves: Dante
 
-El riego empieza a las 19.
+El riego empieza a las 18.
 La llave de paso está detrás del galpón.
 Quien riega avisa si falta agua.
 Los guantes se dejan en el cajón.
$ git commit -m "Volver el riego a las 18: terminó el calor"
[main b69a00d] Volver el riego a las 18: terminó el calor
 1 file changed, 1 insertion(+), 1 deletion(-)
$ git log --oneline
b69a00d Volver el riego a las 18: terminó el calor
1503cd6 Sumar la compostera nueva
2741863 Sumar a Irene como suplente
0dc7ed6 Pasar el riego a las 19 por el calor
7cec0f2 Sumar la carretilla donada
f4f9fad Corregir quién riega los miércoles
0bde706 Anotar turnos, herramientas y teléfonos
```

The new message says “Put watering back at 18:00: the heat is over”. Irene is still a substitute. And the history has both things: that the time was changed and that it went back, each with its reason. Without `--no-commit`, Git opens an editor with a message already written, or uses it without asking if you add `--no-edit`. That message says which commit was undone. It doesn’t say why.

This came out clean because that commit had **a single reason**. If it had also carried Irene, the opposite change would have taken her out.

## What git revert doesn’t know

- **It doesn’t understand the content.** It compares lines. If a later commit uses something the first one added, Git may undo the first without complaining and leave the second broken. After undoing, you test again.
- **It may stop.** If someone changed those same lines again, there’s a conflict. `git revert --abort` leaves everything as it was before starting.
- **It only changes files in the repository.** An email that was sent or a record stored in a database doesn’t come back.

## What should never go in

Some files live in the folder and don’t go into the history. You list them, one per line, in a file called `.gitignore`. From then on, `git status` doesn’t offer them and `git add .`, which stages everything in the folder, skips them.

The garden has `telefonos.txt`, its list of phone numbers. Someone lists it in `.gitignore`, saves that in a commit and then adds a number to the list:

```text
$ git status
On branch main
Changes not staged for commit:
  (use "git add <file>..." to update what will be committed)
  (use "git restore <file>..." to discard changes in working directory)
	modified:   telefonos.txt

no changes added to commit (use "git add" and/or "git commit -a")
```

Git is still watching it. `.gitignore` is only about files Git **doesn’t track yet**, and this one was in the first commit. To make it stop tracking the file:

```text
$ git rm --cached telefonos.txt
rm 'telefonos.txt'
$ git commit -m "Dejar de registrar la lista de teléfonos"
[main b151fc7] Dejar de registrar la lista de teléfonos
 1 file changed, 3 deletions(-)
 delete mode 100644 telefonos.txt
```

With `--cached` the file stays in your folder. Without it, `git rm` also deletes it from the disk. From here on, `.gitignore` does cover it.

And the history?

```text
$ git show 0bde706:telefonos.txt
Lista inventada
Abril: interno 11
Bruno: interno 12
```

`git show` with a commit, a colon and a file shows that file as it was then. New commits don’t change the old ones.

## If it already went in

It depends on what it is and on who has a copy of the repository.

- **A password, a token or a code** can be changed. That comes first: the old one is still in plain sight for whoever has the history, but it no longer opens anything. GitHub gives that same order in its guide.
- **Personal data** can’t be changed that way: nobody renews their name or their medical history. For that there’s rewriting the history, which changes the commits and forces you to coordinate with every person who has a copy. It isn’t taught here, and it doesn’t reach copies that are already in other hands.

That’s why the cheap thing is to look at `git diff --staged` **before**.

## To decide without help

Fictional case. A library keeps its page in a repository used by three people, each with their own copy. In a commit from a month ago there’s a file with the password of the library’s email and another with the phone numbers of 40 readers.

Before the check, write down what you would do first with each file, what a new commit doesn’t fix and what you need to find out. The reading doesn’t solve it.

## To take with you

- One commit, one reason: the test is whether it can be undone on its own.
- Before each commit, `git diff --staged`, with what you expect to see already written down.
- `git revert` adds a commit with the opposite change. It erases nothing from the history.
- `.gitignore` doesn’t take out what’s already tracked, and nothing you do later takes out what stayed in an earlier commit, except rewriting the history.

> **Source:** what `git revert` does, from the “Description” and the options in its [manual](https://git-scm.com/docs/git-revert); that `.gitignore` doesn’t affect what’s already tracked, from the “Notes” in the [gitignore manual](https://git-scm.com/docs/gitignore); both by the Git project, GPL-2.0, link and paraphrase only. `git rm --cached`, from “Removing Files”, in [Pro Git, §2.2](https://git-scm.com/book/en/v2/Git-Basics-Recording-Changes-to-the-Repository), CC BY-NC-SA 3.0: link and paraphrase only. What to do if it already went in, adapted from [Removing sensitive data from a repository](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository), by GitHub, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); changes: summary and our own examples. The outputs come from the same log.
