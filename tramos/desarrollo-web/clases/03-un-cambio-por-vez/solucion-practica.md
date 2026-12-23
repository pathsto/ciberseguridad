# Solución: separar, unir y deshacer

Los números de tus commits van a ser otros, salvo los de los que ya estaban: dependen de la fecha, del mensaje y de quién lo hizo. Tus mensajes también. Lo que tiene que coincidir son las líneas. Las salidas son del registro de la prueba del laboratorio, con Git 2.56.1.

## 1. Qué dice la documentación

1. No. `git diff` muestra solo los cambios que aún no están preparados: «si preparas todos tus cambios, git diff no te devolverá ninguna salida».
2. Lo preparado con el último commit: «compara tus cambios preparados con la última instantánea confirmada».
3. Antes de comenzar a trabajar: «así evitas confirmar accidentalmente archivos que en realidad no quieres incluir».
4. No lo borra. Registra commits nuevos que revierten el efecto de otros: «record some new commits to reverse the effect of some earlier commits».
5. Limpia, sin cambios respecto del último commit: «This requires your working tree to be clean».

## 2. Tres cambios mezclados

| Línea que entra | Archivo | Motivo |
| --- | --- | --- |
| `background-color: #7b2d26;` | `estilos.css` | color |
| `<meta name="theme-color" content="#7b2d26">` | `lista.html` | color |
| `<meta name="theme-color" content="#7b2d26">` | `nuevo.html` | color |
| `<label for="sector">Sector</label>` | `nuevo.html` | corrección |

`nuevo.html` tiene dos motivos. El color está en tres archivos. `contactos.csv` no sale en `git diff`, porque Git todavía no lo registra: solo `git status` lo nombra, en `Untracked files`.

**La corrección.** En `git add -p nuevo.html`, el primer bloque es el color, `n`, y el segundo la etiqueta, `y`. Queda preparado esto:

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

Un mensaje posible: «Corregir la etiqueta Sector: al tocarla se activaba Título».

**El color.** `git add estilos.css lista.html nuevo.html`. `git diff --staged` muestra tres archivos, con una línea que sale y una que entra en cada uno, y ninguna etiqueta. Si falta un archivo, deshacer ese commit dejaría la página a medio camino.

**Los contactos.** Después de crear `.gitignore`, `git status` lo muestra a él y ya no nombra `contactos.csv`. El commit agrega una línea en un archivo nuevo.

Con `git add .` en el paso 4, los contactos habrían entrado junto con el color. Sacarlos en el commit siguiente no los saca de este.

El orden de los tres commits puede ser otro.

## 3. Un cuarto cambio, en una rama

En `main`, antes de unir, Terraza no está: el commit es de la otra rama. Después de unir, sí:

```text
$ git merge sector-terraza
Updating 76ae378..2a0c01b
Fast-forward
 nuevo.html | 1 +
 1 file changed, 1 insertion(+)
```

`Fast-forward` porque `main` no recibió commits mientras trabajabas en la rama. Si te salió otra cosa, fijate si guardaste algo en `main` en el medio: también es válido.

## 4. Deshacer solo el color

`git diff --staged`, después del revert, muestra los mismos tres archivos con los colores al revés: sale `#7b2d26` y entra `#1f4e79`. La historia queda así:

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

La etiqueta y Terraza siguen porque son de otros commits. Se ve buscando `for="sector"` y `Terraza` en `nuevo.html`, o tocando «Sector» en el navegador. Que el color volvió se ve en las tres líneas; en el navegador, en la franja de arriba.

`git revert` con `--no-edit` llega a los mismos archivos. El mensaje que escribe Git dice qué deshizo y no por qué.

## 5. Un archivo que ya estaba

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

`contactos.csv` nunca estuvo en un commit, así que `.gitignore` alcanzó. `acceso-deposito.txt` ya estaba registrado, y Git lo sigue mirando. Un `git add .` en este momento habría guardado el código **nuevo**.

Después de `git rm --cached`, `deleted` quiere decir que el próximo commit ya no lo va a tener. En tu carpeta sigue: se ve con `ls`.

```text
$ git log --oneline -- acceso-deposito.txt
b6d86b8 Dejar de registrar el código del depósito
558b58d Sumar el formulario para pedir un arreglo
$ git show 558b58d:acceso-deposito.txt
Candado del depósito de herramientas (código inventado): 4071
```

El código viejo sigue porque un commit nuevo no cambia a los anteriores. El nuevo no está porque nunca entró en uno. Si el candado no se hubiera cambiado, habría que cambiarlo: sacar el archivo no hace que lo olvide quien ya tiene la historia. Reescribirla tampoco lo borra de las otras copias.

Guardar `.gitignore` y la baja en dos commits también vale: los dos son del mismo motivo.

`check.sh arreglos` termina así:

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

## 6. La ludoteca

El mensaje «Cambiar el horario del sábado» promete una cosa y el commit hace dos:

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

`git revert` de ese commit devuelve el horario, y también los 7 días. El pedido dice que lo demás está bien como está hoy, y hoy son 14. Hay más de un camino:

- **Revert y corregir antes de guardar.** `git revert --no-commit e7e0641`, volver a escribir «14 días» en el archivo, `git add cartelera.txt` y mirar. Sin ese `git add`, lo preparado sigue diciendo 7: corregir el archivo no cambia lo que ya estaba preparado.
- **A mano.** Editar solo la línea del sábado y guardarla. Para una línea, es lo más corto.
- **Dos commits:** el revert entero y otro que devuelve los 14 días. Llega al mismo lugar, y durante un commit la cartelera dice algo equivocado.

Con los dos primeros, `git diff --staged` tiene que mostrar esto y nada más:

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

Con cualquiera, `git diff 3992f52 main` compara el último commit que ya estaba con el tuyo, y muestra esa sola línea. En la ludoteca los números de los commits que ya estaban son iguales para todo el mundo, porque el programa los crea con fecha fija.

**Dos frases posibles.** «Tu commit del sábado también cambiaba el plazo de los préstamos, y el mensaje no lo decía: si lo deshacía sin leerlo, volvía a 7 días. La próxima vez, guardalos por separado, o por lo menos nombrá los dos.»

**Qué no se puede saber.** Por qué cambió el plazo, ni si alguien lo pidió. Tampoco si la cartelera de la pared dice lo mismo.

**De la lectura 2, «Para completar».** Cuatro commits: el turno del jueves, el lugar de la llave de paso, la cuenta de las regaderas y la llave de repuesto. Cada uno se podría deshacer solo. Falta un dato: si la llave de repuesto se sumó porque ahora hay que pasar por el portón para llegar a la llave de paso, esos dos son un solo motivo en dos archivos. Eso lo sabe quien hizo los cambios.
