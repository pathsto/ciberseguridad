---
original: 1fad168d6b06
---
# What goes into a commit

## Two changes in the same folder

Fictional case. A community garden keeps its notes in three text files. Today someone corrected who waters on Wednesdays (`Miércoles`) and added a donated wheelbarrow (`carretilla`). They are two changes, for two different reasons, and nobody has saved them yet.

The folder is a Git **repository**: besides the files, it has a hidden folder, `.git`, with the history. The history is made of commits. A **commit** saves how the files were at one moment, who did it, when, a message and which commit came before.

`git status` says what state the folder is in. It changes nothing:

```text
$ git status
On branch main
Changes not staged for commit:
  (use "git add <file>..." to update what will be committed)
  (use "git restore <file>..." to discard changes in working directory)
	modified:   herramientas.txt
	modified:   turnos.txt

no changes added to commit (use "git add" and/or "git commit -a")
```

`git diff` shows the lines:

```text
$ git diff turnos.txt
diff --git a/turnos.txt b/turnos.txt
index 2e963fa..7fcd46e 100644
--- a/turnos.txt
+++ b/turnos.txt
@@ -2,7 +2,7 @@ Turnos de riego
 
 Lunes: Abril
 Martes: Bruno
-Miércoles: Carmen
+Miércoles: Hilda
 Jueves: Dante
 
 El riego empieza a las 18.
```

You read it like this: the line with `-` goes out and the line with `+` comes in. The ones that start with a space didn’t change: they’re there so you know where you are. `@@ -2,7 +2,7 @@` says which part of the file this is: from line 2, seven lines, before and after. If a single word changed inside a line, you’ll still see the whole line, once with `-` and once with `+`.

A new file, one Git doesn’t track yet, doesn’t show up in `git diff`: `git status` names it, under `Untracked files`.

## Three places

Between editing a file and saving it in the history there’s a step in the middle:

| Place | What it holds | How to look at it |
| --- | --- | --- |
| Your folder | The files as they are now | `git diff` shows what you changed and did **not** stage |
| The staging area | What will go into the next commit | `git diff --staged` shows what you staged |
| The history | The commits | `git log --oneline` shows one line per commit |

That middle place exists so you can **choose**. The person stages only the correction with `git add`, which copies the file, as it is at that moment, into the staging area:

```text
$ git add turnos.txt
$ git diff --staged
diff --git a/turnos.txt b/turnos.txt
index 2e963fa..7fcd46e 100644
--- a/turnos.txt
+++ b/turnos.txt
@@ -2,7 +2,7 @@ Turnos de riego
 
 Lunes: Abril
 Martes: Bruno
-Miércoles: Carmen
+Miércoles: Hilda
 Jueves: Dante
 
 El riego empieza a las 18.
```

Before that second command they wrote down what they expected to see: “one line out, one line in, only in `turnos.txt`”. It matches. The wheelbarrow doesn’t appear, and that’s right: it’s still in the folder, not staged.

`git commit` saves what is staged. `-m` takes the message in quotes, here “Correct who waters on Wednesdays”:

```text
$ git commit -m "Corregir quién riega los miércoles"
[main f4f9fad] Corregir quién riega los miércoles
 1 file changed, 1 insertion(+), 1 deletion(-)
```

`f4f9fad` is the beginning of the number that identifies that commit. Now they repeat the three commands with the other file and look at the history:

```text
$ git add herramientas.txt
$ git diff --staged
diff --git a/herramientas.txt b/herramientas.txt
index 5844f89..72c7855 100644
--- a/herramientas.txt
+++ b/herramientas.txt
@@ -1,3 +1,4 @@
 2 palas
 1 rastrillo
 3 regaderas
+1 carretilla
$ git commit -m "Sumar la carretilla donada"
[main 7cec0f2] Sumar la carretilla donada
 1 file changed, 1 insertion(+)
$ git log --oneline
7cec0f2 Sumar la carretilla donada
f4f9fad Corregir quién riega los miércoles
0bde706 Anotar turnos, herramientas y teléfonos
```

The newest one is at the top. From the bottom up: “Write down shifts, tools and phone numbers”, “Correct who waters on Wednesdays” and “Add the donated wheelbarrow”.

## The message says what the lines can’t

The lines already show that Carmen went out and Hilda came in. They don’t show whether Carmen gave up the shift or it had been written down wrong. That goes in the message: **what** changes and **why**. “Changes” or “several fixes” don’t help whoever looks for this commit a year from now, and that may be you.

## What a commit is not

- **It isn’t a backup.** The history is in `.git`, on the same disk. If the disk breaks, all of it goes.
- **It isn’t sent anywhere.** All this happens on your computer. Sharing a repository is another step, with other commands, and it isn’t used here.
- **It isn’t anonymous.** Each commit carries the name and email Git has configured. In the practice they’re made up.

> **Source:** the three parts and what each `git diff` compares, from “Viewing Your Staged and Unstaged Changes” and “Committing Your Changes”, in [Pro Git, §2.2](https://git-scm.com/book/en/v2/Git-Basics-Recording-Changes-to-the-Repository), by Scott Chacon and Ben Straub, CC BY-NC-SA 3.0: link and paraphrase only. That the message should say what and why, adapted from [Writing good CL descriptions](https://google.github.io/eng-practices/review/developer/cl-descriptions.html), by Google, [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/); changes: summary, translation and our own examples. The case is our own.
>
> The outputs come from the log of the lab’s test, with Git 2.56.1. If your Git is set to another language, its notices say the same in other words.
