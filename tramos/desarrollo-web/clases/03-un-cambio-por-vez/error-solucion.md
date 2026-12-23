# Solución: las notas de la huerta

Las equivocadas son la **2**, la **6** y la **7**. Cada prueba se corrió sobre una copia nueva de `trabajo/huerta`.

## Las tres equivocadas

**2. Borrar una rama ya unida no saca sus commits de `main`.** Una rama es un nombre que apunta a un commit. Después de la unión, `1503cd6` también es parte de `main`. **Prueba mínima:** `git branch -d compost` y después `git log --oneline`. Git contesta `Deleted branch compost (was 1503cd6).` y «Sumar la compostera nueva» sigue en la lista. **Qué hacía falta:** mirar en la historia de `main` si el commit ya estaba.

**6. Entra lo que estaba preparado, no lo que se escribió después.** `git add` copia el archivo como está en ese momento. **Prueba mínima:** agregar una línea, `git add herramientas.txt`, agregar otra y correr `git diff --staged`: muestra solo la primera. `git diff` muestra la segunda. Con `git add herramientas.txt` otra vez, entrarían las dos. **Qué hacía falta:** preguntar en qué lugar está cada línea.

**7. `.gitignore` no afecta a un archivo ya registrado.** `telefonos.txt` está en la historia desde el primer commit, y nadie corrió `git rm --cached`. **Prueba mínima:** cambiar una línea del archivo y correr `git status --short`, la versión corta de `git status`. Da ` M telefonos.txt`, con M de modificado. **Qué hacía falta:** averiguar si Git ya lo registraba antes de confiar en la regla.

## Las correctas

- **5** se parece a la 7, y es correcta: `telefonos-2.txt` es un archivo nuevo, y la regla nombra otro. Para cubrir los dos haría falta un patrón como `telefonos*.txt`.
- **8** y **9** hablan de los mismos lugares que la 6, y son correctas. En la 8, todo está preparado y no queda diferencia entre la carpeta y la preparación. En la 9, se cambia lo preparado y no la carpeta.
- **1** es correcta: es el commit de la lectura 2, que se separó del de Irene con `git add -p`.
- **3** es correcta: Irene entró en otro commit, `2741863`. El cambio contrario tocó una sola línea.
- **4** es correcta: un revert es un commit como cualquier otro, y también se puede deshacer. Quedan nueve.

La **7** es la que más conviene recordar. Quien la cree hace un `git add .` tranquilo y guarda la lista de teléfonos otra vez, con los datos nuevos.

> **Fuente:** que `.gitignore` no afecta a los archivos ya registrados, del [manual de gitignore](https://git-scm.com/docs/gitignore); qué hace `git restore --staged`, de su [manual](https://git-scm.com/docs/git-restore); los dos, del proyecto Git, GPL-2.0, solo enlace y paráfrasis. El caso y las salidas son propios.
