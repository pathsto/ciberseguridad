# Un motivo, no un archivo

## Dos motivos en el mismo archivo

En la huerta hay dos cambios nuevos, los dos en `turnos.txt`: el riego pasa a las 19 por el calor e Irene se suma como suplente.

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

Hay dos `@@`: Git separó los cambios en dos **bloques** (*hunks*). Con `git add turnos.txt` entrarían juntos. Con `git add -p turnos.txt` (la `p` es de *patch*, parche), Git muestra un bloque por vez y pregunta si lo prepara. Esta persona contestó `y`, sí, al primero y `n`, no, al segundo, con Enter después de cada letra:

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

Las otras letras no hacen falta hoy. `?` las explica, y `q` termina sin preparar lo que falta. La lista cambia un poco de una versión de Git a otra.

Ahora el mismo archivo está en dos lugares a la vez: la hora, preparada; Irene, solo en la carpeta. `git diff --staged` muestra una y `git diff` muestra la otra. Dos commits, y cada uno con su motivo:

```text
$ git commit -m "Pasar el riego a las 19 por el calor"
[main 0dc7ed6] Pasar el riego a las 19 por el calor
 1 file changed, 1 insertion(+), 1 deletion(-)
$ git add turnos.txt
$ git commit -m "Sumar a Irene como suplente"
[main 2741863] Sumar a Irene como suplente
 1 file changed, 1 insertion(+), 1 deletion(-)
```

Si dos motivos caen en líneas pegadas, Git los muestra en un solo bloque. Lo más simple es deshacer a mano uno de los dos en el editor, guardar el otro en un commit y volver a escribir el que falta.

## Dónde termina un cambio

La pregunta para cortar no es cuántos archivos ni cuántas líneas. Es esta: **si mañana me piden deshacer solo esto, ¿qué tendría que volver atrás junto?**

- Dos cambios que se podrían deshacer por separado van en dos commits, aunque estén en el mismo archivo.
- Un cambio que no tiene sentido a medias va en uno, aunque toque varios archivos. Si el nombre de la huerta cambia y figura en tres, son tres archivos y un motivo.

La guía de Google para quienes programan ahí dice algo parecido: un cambio del tamaño justo se ocupa de una sola cosa, y el sistema sigue funcionando después de sumarlo. También advierte sobre el otro extremo: tan chico que no se entienda para qué es.

## Una rama para probar sin tocar main

Una **rama** es una línea de commits con nombre. `main` es la de siempre en este repositorio. `git switch -c compost` crea una rama nueva desde donde estás y te pasa a ella:

```text
$ git switch -c compost
Switched to a new branch 'compost'
```

La persona edita `herramientas.txt`, lo prepara y lo guarda. Ese commit queda en `compost`. Al volver a `main`, con `git switch main`, el archivo de la carpeta **vuelve a estar sin la compostera**: Git acomoda los archivos a la rama en la que estás. No se perdió, está en la otra.

Conviene cambiar de rama sin nada a medio guardar. Si un cambio sin guardar se pudiera perder, Git se niega a cambiar.

Cuando el cambio está bien, se une desde la rama que lo va a recibir:

```text
$ git switch main
Switched to branch 'main'
$ git merge compost
Updating 2741863..1503cd6
Fast-forward
 herramientas.txt | 1 +
 1 file changed, 1 insertion(+)
```

`Fast-forward` quiere decir que `main` no había avanzado por su lado: alcanzó con moverla hasta el último commit de `compost`, sin crear otro. Si las dos ramas hubieran avanzado, Git haría un commit de unión. Y si las dos hubieran cambiado las mismas líneas, pediría que alguien decida. Eso es un conflicto, y no aparece en esta clase.

## Para completar

En la misma huerta aparecen estos cambios juntos. Decidí cuántos commits harías y qué va en cada uno:

```text
turnos.txt         Jueves: Dante -> Jueves: Dante y Elsa
turnos.txt         La llave de paso está detrás del galpón. -> … al lado del portón.
herramientas.txt   3 regaderas -> 2 regaderas
herramientas.txt   + 1 llave de repuesto para el portón
```

Para cada uno escribí la razón: «si me piden deshacer solo esto, vuelve atrás…». Marcá también dónde te falta un dato para decidir, y a quién se lo pedirías. La respuesta está al final de la solución de la práctica.

> **Fuente:** `git add -p`, de la opción `--patch` en el [manual de git add](https://git-scm.com/docs/git-add), del proyecto Git, GPL-2.0; las ramas y la unión, de «Procedimientos Básicos de Ramificación» y «Procedimientos Básicos de Fusión», en [Pro Git, §3.2](https://git-scm.com/book/es/v2/Ramificaciones-en-Git-Procedimientos-B%C3%A1sicos-para-Ramificar-y-Fusionar), de Scott Chacon y Ben Straub, CC BY-NC-SA 3.0: en los dos, solo enlace y paráfrasis. El libro usa `git checkout`, la orden anterior a `git switch`. El tamaño de un cambio, adaptado de «What is Small?», en [Small CLs](https://google.github.io/eng-practices/review/developer/small-cls.html), de Google, [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/deed.es); cambios: resumen, traducción y ejemplos propios.
>
> Las salidas son del mismo registro. En la de `git add -p` se recortaron líneas, marcadas con `...`, y se agregaron las respuestas `y` y `n`.
