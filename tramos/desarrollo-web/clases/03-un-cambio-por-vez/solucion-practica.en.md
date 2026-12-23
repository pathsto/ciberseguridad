---
original: 891413b69a9f
---
# Solution: separate, merge and undo

The numbers of your commits will be different, except those of the ones that were already there: they depend on the date, the message and who made them. So will your messages. What has to match is the lines. The outputs come from the log of the lab’s test, with Git 2.56.1.

## 1. What the documentation says

1. No. `git diff` shows only the changes that aren’t staged yet: “If you’ve staged all of your changes, git diff will give you no output”.
2. What’s staged with the last commit: “compares your staged changes to your last commit”.
3. Before you get going: “so you don’t accidentally commit files that you really don’t want”.
4. It doesn’t delete it. It records new commits that reverse the effect of others: “record some new commits to reverse the effect of some earlier commits”.
5. Clean, with no changes from the last commit: “This requires your working tree to be clean”.

## 2. Three mixed changes

| Line that comes in | File | Reason |
| --- | --- | --- |
| `background-color: #7b2d26;` | `estilos.css` | color |
| `<meta name="theme-color" content="#7b2d26">` | `lista.html` | color |
| `<meta name="theme-color" content="#7b2d26">` | `nuevo.html` | color |
| `<label for="sector">Sector</label>` | `nuevo.html` | correction |

`nuevo.html` has two reasons. The color is in three files. `contactos.csv` doesn’t show up in `git diff`, because Git doesn’t track it yet: only `git status` names it, under `Untracked files`.

**The correction.** In `git add -p nuevo.html`, the first hunk is the color, `n`, and the second the label, `y`. This is what’s staged:

```text
$ git diff --staged
diff --git a/nuevo.html b/nuevo.html
index 5245e59..46dd90c 100644
--- a/nuevo.html
+++ b/nuevo.html
@@ -16,7 +16,7 @@
       <label for="titulo">Título</label>
       <input id="titulo" name="titulo">
 
-      <label for="titulo">Sector</label>
+      <label for="sector">Sector</label>
       <select id="sector" name="sector">
         <option>Escalera</option>
         <option>Lavadero</option>
```

A possible message: “Correct the Sector label: tapping it activated Título”.

**The color.** `git add estilos.css lista.html nuevo.html`. `git diff --staged` shows three files, with one line out and one line in for each, and no label. If a file is missing, undoing that commit would leave the page halfway.

**The contacts.** After you create `.gitignore`, `git status` shows it and no longer names `contactos.csv`. The commit adds one line in a new file.

With `git add .` in step 4, the contacts would have gone in together with the color. Taking them out in the next commit doesn’t take them out of this one.

The three commits can be in another order.

## 3. A fourth change, on a branch

On `main`, before merging, Terraza isn’t there: the commit belongs to the other branch. After merging, it is:

```text
$ git merge sector-terraza
Updating 76ae378..2a0c01b
Fast-forward
 nuevo.html | 1 +
 1 file changed, 1 insertion(+)
```

`Fast-forward` because `main` received no commits while you worked on the branch. If you got something else, check whether you saved something on `main` in between: that’s valid too.

## 4. Undo only the color

`git diff --staged`, after the revert, shows the same three files with the colors the other way round: `#7b2d26` goes out and `#1f4e79` comes in. The history ends up like this. From the bottom up, the messages say: show the list of repairs; add the form; correct the label; change the color to maroon; ignore the contacts; add the Terraza sector; go back to blue.

```text
$ git log --oneline
8d33c2f Volver al azul: el bordó se usa en los avisos urgentes
2a0c01b Sumar el sector Terraza: tiene dos arreglos sin cargar
76ae378 Ignorar los contactos: son para uso de la oficina
606d250 Cambiar el color a bordó, como el cartel de la entrada
26915e6 Corregir la etiqueta Sector: al tocarla se activaba Título
558b58d Sumar el formulario para pedir un arreglo
0d64c2c Mostrar la lista de arreglos
```

The label and Terraza are still there because they belong to other commits. You can see it by looking for `for="sector"` and `Terraza` in `nuevo.html`, or by tapping “Sector” in the browser. That the color went back you can see in the three lines; in the browser, in the strip at the top.

`git revert` with `--no-edit` gets to the same files. The message Git writes says what it undid and not why.

## 5. A file that was already there

```text
$ git status
On branch main
Changes not staged for commit:
  (use "git add <file>..." to update what will be committed)
  (use "git restore <file>..." to discard changes in working directory)
	modified:   .gitignore
	modified:   acceso-deposito.txt

no changes added to commit (use "git add" and/or "git commit -a")
```

`contactos.csv` was never in a commit, so `.gitignore` was enough. `acceso-deposito.txt` was already tracked, and Git is still watching it. A `git add .` at this point would have saved the **new** code.

After `git rm --cached`, `deleted` means the next commit won’t have it any more. It’s still in your folder: you can see it with `ls`.

```text
$ git log --oneline -- acceso-deposito.txt
b6d86b8 Dejar de registrar el código del depósito
558b58d Sumar el formulario para pedir un arreglo
$ git show 558b58d:acceso-deposito.txt
Candado del depósito de herramientas (código inventado): 4071
```

The old code is still there because a new commit doesn’t change the earlier ones. The new one isn’t there because it never went into one. If the padlock hadn’t been changed, it would have to be: taking the file out doesn’t make whoever already has the history forget it. Rewriting it doesn’t erase it from the other copies either.

Saving `.gitignore` and the removal in two commits is also valid: both belong to the same reason.

`check.sh arreglos` ends like this. Each `bien` line is something that’s right:

```text
bien   los commits que ya estaban siguen en la historia
bien   no quedan cambios sin guardar
bien   commits tuyos en main, sin contar uniones: 6
bien   la etiqueta «Sector» lleva a su campo
bien   contactos.csv no está en ningún commit
bien   contactos.csv sigue en tu carpeta y lo ignora el .gitignore guardado
bien   el color cambió entero en un solo commit
bien   otro commit lo deshizo, y la historia muestra los dos
bien   el formulario ofrece el sector Terraza
bien   llegó desde una rama unida a main
bien   main ya no registra acceso-deposito.txt
bien   acceso-deposito.txt sigue en tu carpeta y lo ignora el .gitignore guardado
bien   lo que nadie pidió cambiar está como al principio
arreglos: cumple todo lo que este programa mira. Si cada mensaje dice bien su motivo, eso lo leés vos.
```

## 6. The toy library

The message “Cambiar el horario del sábado” (change the Saturday hours) promises one thing and the commit does two. It also changes how long loans last, from 7 to 14 days (`días`):

```text
$ git show e7e0641
commit e7e06416234acf12cd59201d5481235227c64621
Author: Persona de práctica <practica@example.org>
Date:   Thu Mar 5 10:00:00 2026 +0000

    Cambiar el horario del sábado

diff --git a/cartelera.txt b/cartelera.txt
index 1ca3c97..0486c42 100644
--- a/cartelera.txt
+++ b/cartelera.txt
@@ -2,7 +2,7 @@ Ludoteca del barrio
 
 Horarios
 Martes a viernes, de 16 a 20
-Sábados, de 10 a 13
+Sábados, de 10 a 18
 
 Dónde estamos
 Al fondo del pasillo, timbre 2
@@ -10,7 +10,7 @@ Hay rampa por el patio
 
 Préstamos
 Hasta dos juegos por familia
-Se devuelven en 7 días
+Se devuelven en 14 días
 Si falta una pieza, avisanos
 
 Talleres
```

`git revert` of that commit brings back the hours, and also the 7 days. The request says everything else is fine as it is today, and today it’s 14. There’s more than one way:

- **Revert and correct before saving.** `git revert --no-commit e7e0641`, write “14 días” in the file again, `git add cartelera.txt` and look. Without that `git add`, what’s staged still says 7: correcting the file doesn’t change what was already staged.
- **By hand.** Edit only the Saturday line and save it. For one line, it’s the shortest way.
- **Two commits:** the whole revert and another one that brings back the 14 days. It gets to the same place, and for one commit the notice board says something wrong.

With the first two, `git diff --staged` has to show this and nothing else:

```text
$ git diff --staged
diff --git a/cartelera.txt b/cartelera.txt
index 748a699..022ddd4 100644
--- a/cartelera.txt
+++ b/cartelera.txt
@@ -2,7 +2,7 @@ Ludoteca del barrio
 
 Horarios
 Martes a viernes, de 16 a 20
-Sábados, de 10 a 18
+Sábados, de 10 a 13
 
 Dónde estamos
 Al fondo del pasillo, timbre 3
```

With any of them, `git diff 3992f52 main` compares the last commit that was already there with yours, and shows that single line. In the toy library the numbers of the commits that were already there are the same for everyone, because the program creates them with a fixed date.

**Two possible sentences.** “Your Saturday commit also changed how long loans last, and the message didn’t say so: if I had undone it without reading it, it would have gone back to 7 days. Next time, save them separately, or at least name both.”

**What can’t be known.** Why the loan period changed, or whether anyone asked for it. Nor whether the notice board on the wall says the same.

**From reading 2, “Complete this one”.** Four commits: the Thursday shift, the place of the stopcock, the count of watering cans and the spare key. Each could be undone on its own. One fact is missing: if the spare key was added because you now have to go through the gate to reach the stopcock, those two are a single reason in two files. Whoever made the changes knows that.
