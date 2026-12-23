---
original: fc023eabeb74
---
# One reason, not one file

## Two reasons in the same file

The garden has two new changes, both in `turnos.txt`: watering moves to 19:00 because of the heat, and Irene joins as a substitute.

```text
$ git diff
diff --git a/turnos.txt b/turnos.txt
index 7fcd46e..6d4688d 100644
--- a/turnos.txt
+++ b/turnos.txt
@@ -5,7 +5,7 @@ Martes: Bruno
 Miércoles: Hilda
 Jueves: Dante
 
-El riego empieza a las 18.
+El riego empieza a las 19.
 La llave de paso está detrás del galpón.
 Quien riega avisa si falta agua.
 Los guantes se dejan en el cajón.
@@ -13,4 +13,4 @@ Si llueve, no se riega.
 La manguera queda enrollada.
 
 Suplentes
-Elsa y Fabián
+Elsa, Fabián e Irene
```

There are two `@@`: Git split the changes into two **hunks**. With `git add turnos.txt` they would go in together. With `git add -p turnos.txt` (the `p` is for *patch*), Git shows one hunk at a time and asks whether to stage it. This person answered `y`, yes, to the first and `n`, no, to the second, with Enter after each letter:

```text
$ git add -p turnos.txt
...
-El riego empieza a las 18.
+El riego empieza a las 19.
...
(1/2) Stage this hunk [y,n,q,a,d,k,K,j,J,g,/,e,p,P,?]? y
...
-Elsa y Fabián
+Elsa, Fabián e Irene
(2/2) Stage this hunk [y,n,q,a,d,K,J,g,/,e,p,P,?]? n
```

You don’t need the other letters today. `?` explains them, and `q` finishes without staging what’s left. The list changes a little from one version of Git to another.

Now the same file is in two places at once: the time, staged; Irene, only in the folder. `git diff --staged` shows one and `git diff` shows the other. Two commits, each with its reason (“Move watering to 19:00 because of the heat” and “Add Irene as a substitute”):

```text
$ git commit -m "Pasar el riego a las 19 por el calor"
[main 0dc7ed6] Pasar el riego a las 19 por el calor
 1 file changed, 1 insertion(+), 1 deletion(-)
$ git add turnos.txt
$ git commit -m "Sumar a Irene como suplente"
[main 2741863] Sumar a Irene como suplente
 1 file changed, 1 insertion(+), 1 deletion(-)
```

If two reasons fall on neighboring lines, Git shows them in a single hunk. The simplest thing is to undo one of them by hand in the editor, save the other in a commit and write the missing one again.

## Where a change ends

The question for deciding where to cut isn’t how many files or how many lines. It’s this one: **if tomorrow I’m asked to undo only this, what would have to go back together?**

- Two changes that could be undone separately go in two commits, even if they’re in the same file.
- A change that makes no sense halfway goes in one, even if it touches several files. If the garden’s name changes and it appears in three, that’s three files and one reason.

Google’s guide for the people who write code there says something similar: a change of the right size deals with just one thing, and the system keeps working after it’s added. It also warns about the other extreme: so small that you can’t tell what it’s for.

## A branch to try things without touching main

A **branch** is a line of commits with a name. `main` is the usual one in this repository. `git switch -c compost` creates a new branch from where you are and moves you to it:

```text
$ git switch -c compost
Switched to a new branch 'compost'
```

The person edits `herramientas.txt`, stages it and saves it. That commit stays on `compost`. Back on `main`, with `git switch main`, the file in the folder **is once again without the compost bin** (`compostera`): Git arranges the files to match the branch you’re on. It isn’t lost, it’s on the other one.

It’s better to change branches with nothing half saved. If an unsaved change could be lost, Git refuses to switch.

When the change is right, you merge it from the branch that will receive it:

```text
$ git switch main
Switched to branch 'main'
$ git merge compost
Updating 2741863..1503cd6
Fast-forward
 herramientas.txt | 1 +
 1 file changed, 1 insertion(+)
```

`Fast-forward` means `main` hadn’t moved forward on its own: it was enough to move it up to the last commit of `compost`, without creating another one. If both branches had moved forward, Git would make a merge commit. And if both had changed the same lines, it would ask someone to decide. That’s a conflict, and it doesn’t appear in this class.

## Complete this one

These changes appear together in the same garden. Decide how many commits you would make and what goes in each. In order: Dante shares Thursday with Elsa; the stopcock is by the gate, not behind the shed; there are 2 watering cans, not 3; and there’s now a spare key for the gate:

```text
turnos.txt         Jueves: Dante -> Jueves: Dante y Elsa
turnos.txt         La llave de paso está detrás del galpón. -> … al lado del portón.
herramientas.txt   3 regaderas -> 2 regaderas
herramientas.txt   + 1 llave de repuesto para el portón
```

For each one write down the reason: “if I’m asked to undo only this, what goes back is…”. Also mark where you’re missing a fact to decide, and who you’d ask for it. The answer is at the end of the practice solution.

> **Source:** `git add -p`, from the `--patch` option in the [git add manual](https://git-scm.com/docs/git-add), by the Git project, GPL-2.0; branches and merging, from “Basic Branching” and “Basic Merging”, in [Pro Git, §3.2](https://git-scm.com/book/en/v2/Git-Branching-Basic-Branching-and-Merging), by Scott Chacon and Ben Straub, CC BY-NC-SA 3.0: for both, link and paraphrase only. The book uses `git checkout`, the command that came before `git switch`. The size of a change, adapted from “What is Small?”, in [Small CLs](https://google.github.io/eng-practices/review/developer/small-cls.html), by Google, [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/); changes: summary, translation and our own examples.
>
> The outputs come from the same log. In the `git add -p` one, lines were cut, marked with `...`, and the answers `y` and `n` were added.
