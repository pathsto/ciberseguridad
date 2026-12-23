# Deshacer no es borrar

## Otro commit que hace lo contrario

Terminó el calor y el riego vuelve a las 18. El commit que lo había cambiado no es el último: después entraron Irene y la compostera. `git log --oneline` da su número, y `git show` con ese número muestra qué cambió. Conviene leerlo antes: el mensaje dice lo que alguien quiso hacer; las líneas, lo que hizo.

`git revert` toma un commit que ya está y aplica **el cambio contrario**. Con `--no-commit` lo deja preparado, sin guardarlo todavía, para mirarlo:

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

Irene sigue de suplente. Y la historia tiene las dos cosas: que se cambió la hora y que se volvió atrás, cada una con su motivo. Sin `--no-commit`, Git abre un editor con un mensaje ya escrito, o lo usa sin preguntar si agregás `--no-edit`. Ese mensaje dice qué commit se deshizo. No dice por qué.

Esto salió limpio porque aquel commit tenía **un solo motivo**. Si hubiera llevado también a Irene, el cambio contrario la habría sacado.

## Lo que git revert no sabe

- **No entiende el contenido.** Compara líneas. Si un commit posterior usa algo que el primero agregó, Git puede deshacer el primero sin quejarse y dejar roto al segundo. Después de deshacer, se vuelve a probar.
- **Puede frenar.** Si alguien volvió a cambiar esas mismas líneas, hay un conflicto. `git revert --abort` deja todo como antes de empezar.
- **Solo cambia archivos del repositorio.** Un correo enviado o un dato cargado en una base no vuelven.

## Lo que nunca tendría que entrar

Hay archivos que viven en la carpeta y no van a la historia. Se anotan, uno por línea, en un archivo llamado `.gitignore`. Desde entonces, `git status` no los ofrece y `git add .`, que prepara todo lo de la carpeta, los saltea.

La huerta tiene `telefonos.txt`. Alguien lo anota en `.gitignore`, lo guarda en un commit y después agrega un teléfono a la lista:

```text
$ git status
On branch main
Changes not staged for commit:
  (use "git add <file>..." to update what will be committed)
  (use "git restore <file>..." to discard changes in working directory)
	modified:   telefonos.txt

no changes added to commit (use "git add" and/or "git commit -a")
```

Git lo sigue mirando. `.gitignore` habla solo de los archivos que Git **todavía no registra**, y este estaba en el primer commit. Para que deje de registrarlo:

```text
$ git rm --cached telefonos.txt
rm 'telefonos.txt'
$ git commit -m "Dejar de registrar la lista de teléfonos"
[main b151fc7] Dejar de registrar la lista de teléfonos
 1 file changed, 3 deletions(-)
 delete mode 100644 telefonos.txt
```

Con `--cached` el archivo queda en tu carpeta. Sin eso, `git rm` también lo borra del disco. A partir de acá, `.gitignore` sí lo cubre.

¿Y la historia?

```text
$ git show 0bde706:telefonos.txt
Lista inventada
Abril: interno 11
Bruno: interno 12
```

`git show` con un commit, dos puntos y un archivo muestra ese archivo como estaba entonces. Los commits nuevos no cambian a los viejos.

## Si ya entró

Depende de qué sea y de quién tenga una copia del repositorio.

- **Una contraseña, un token o un código** se puede cambiar. Es lo primero: el viejo sigue a la vista de quien tenga la historia, pero deja de abrir algo. GitHub da ese mismo orden en su guía.
- **Un dato personal** no se cambia así: nadie renueva su nombre o su historia médica. Para eso existe reescribir la historia, que cambia los commits y obliga a ponerse de acuerdo con cada persona que tenga una copia. No se enseña acá, y no llega a las copias que ya están en otras manos.

Por eso lo barato es mirar `git diff --staged` **antes**.

## Para decidir sin ayuda

Caso ficticio. Una biblioteca guarda su página en un repositorio que usan tres personas, cada una con su copia. En un commit de hace un mes hay un archivo con la clave del correo de la biblioteca y otro con los teléfonos de 40 lectores.

Antes del chequeo escribí qué harías primero con cada archivo, qué no se arregla con un commit nuevo y qué necesitás averiguar. La lectura no lo resuelve.

## Para llevarte

- Un commit, un motivo: la prueba es si se puede deshacer solo.
- Antes de cada commit, `git diff --staged`, con lo que esperás ver ya anotado.
- `git revert` suma un commit con el cambio contrario. No borra nada de la historia.
- `.gitignore` no saca lo que ya está registrado, y nada de lo que hagas después saca lo que quedó en un commit anterior, salvo reescribir la historia.

> **Fuente:** qué hace `git revert`, de la «Description» y las opciones de su [manual](https://git-scm.com/docs/git-revert); que `.gitignore` no afecta a lo ya registrado, de las «Notes» del [manual de gitignore](https://git-scm.com/docs/gitignore); los dos, del proyecto Git, GPL-2.0, solo enlace y paráfrasis. `git rm --cached`, de «Eliminar Archivos», en [Pro Git, §2.2](https://git-scm.com/book/es/v2/Fundamentos-de-Git-Guardando-cambios-en-el-Repositorio), CC BY-NC-SA 3.0: solo enlace y paráfrasis. Qué hacer si ya entró, adaptado de [Eliminación de datos confidenciales de un repositorio](https://docs.github.com/es/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository), de GitHub, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es); cambios: resumen y ejemplos propios. Las salidas son del mismo registro.
