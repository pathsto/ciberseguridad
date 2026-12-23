# Qué entra en un commit

## Dos cambios en la misma carpeta

Caso ficticio. Una huerta comunitaria anota sus cosas en tres archivos de texto. Hoy alguien corrigió quién riega los miércoles y sumó una carretilla que donaron. Son dos cambios, por dos motivos distintos, y nadie los guardó todavía.

La carpeta es un **repositorio** de Git: además de los archivos, tiene una carpeta oculta, `.git`, con la historia. La historia está hecha de commits. Un **commit** guarda cómo quedaron los archivos en un momento, quién lo hizo, cuándo, un mensaje y cuál fue el commit anterior.

`git status` dice en qué estado está la carpeta. No cambia nada:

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

`git diff` muestra las líneas:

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

Se lee así: la línea con `-` sale y la línea con `+` entra. Las que empiezan con un espacio no cambiaron: están para ubicarte. `@@ -2,7 +2,7 @@` dice en qué parte del archivo estás: desde la línea 2, siete líneas, antes y después. Si dentro de una línea cambió una sola palabra, igual vas a ver la línea entera, una vez con `-` y otra con `+`.

Un archivo nuevo, que Git todavía no registra, no sale en `git diff`: lo nombra `git status`, en `Untracked files`.

## Tres lugares

Entre editar un archivo y guardarlo en la historia hay un paso en el medio:

| Lugar | Qué tiene | Cómo se mira |
| --- | --- | --- |
| Tu carpeta | Los archivos como están ahora | `git diff` muestra lo que cambiaste y **no** preparaste |
| El área de preparación (*staging area*) | Lo que va a entrar en el próximo commit | `git diff --staged` muestra lo que preparaste |
| La historia | Los commits | `git log --oneline` muestra una línea por commit |

Ese lugar del medio existe para **elegir**. La persona prepara solo la corrección con `git add`, que copia el archivo, como está en ese momento, al área de preparación:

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

Antes de esa segunda orden anotó qué esperaba ver: «una línea que sale, una que entra, solo en `turnos.txt`». Coincide. La carretilla no aparece, y está bien: sigue en la carpeta, sin preparar.

`git commit` guarda lo preparado. `-m` lleva el mensaje entre comillas:

```text
$ git commit -m "Corregir quién riega los miércoles"
[main f4f9fad] Corregir quién riega los miércoles
 1 file changed, 1 insertion(+), 1 deletion(-)
```

`f4f9fad` es el principio del número que identifica ese commit. Ahora repite las tres órdenes con el otro archivo y mira la historia:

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

El más nuevo está arriba.

## El mensaje dice lo que las líneas no pueden

Las líneas ya muestran que Carmen salió y entró Hilda. No muestran si Carmen dejó el turno o si estaba mal anotado. Eso va en el mensaje: **qué** cambia y **por qué**. «Cambios» o «arreglos varios» no ayudan a quien busque este commit dentro de un año, que podés ser vos.

## Lo que un commit no es

- **No es una copia de seguridad.** La historia está en `.git`, en el mismo disco. Si se rompe el disco, se va todo.
- **No se manda a ningún lado.** Todo esto pasa en tu computadora. Compartir un repositorio es otro paso, con otras órdenes, y acá no se usa.
- **No es anónimo.** Cada commit lleva escritos el nombre y el correo que Git tiene configurados. En la práctica son inventados.

> **Fuente:** las tres partes y qué compara cada `git diff`, de «Ver los Cambios Preparados y No Preparados» y «Confirmar tus Cambios», en [Pro Git, §2.2](https://git-scm.com/book/es/v2/Fundamentos-de-Git-Guardando-cambios-en-el-Repositorio), de Scott Chacon y Ben Straub, CC BY-NC-SA 3.0: solo enlace y paráfrasis. Que el mensaje diga qué y por qué, adaptado de [Writing good CL descriptions](https://google.github.io/eng-practices/review/developer/cl-descriptions.html), de Google, [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/deed.es); cambios: resumen, traducción y ejemplos propios. El caso es propio.
>
> Las salidas son del registro de la prueba del laboratorio, con Git 2.56.1. Si tu Git está en español, los avisos dicen lo mismo con otras palabras.
