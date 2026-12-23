# Separar, unir y deshacer

**Ayuda permitida: documentación** en las partes 1 a 5: las lecturas, el `README.md` del laboratorio y las páginas que se nombran. Sirve para buscar cómo se escribe una orden, no para que te den la separación hecha. En la parte 6, **sin ayuda**. Todo es gratis, sin cuenta y sin internet después de descargar el camino.

Son 115 minutos en seis partes. Podés cortar al terminar cualquiera: cada una termina con todo guardado en un commit. El mejor corte es después de la parte 2.

**Antes de cada commit** escribí qué esperás ver en `git diff --staged`: qué archivos, qué líneas salen y cuáles entran. **Después** correlo y compará. Si no coincide, no guardes. Esas notas son parte del resultado.

**Qué necesitás.** Git 2.28 o más nuevo, Python 3.10 o más nuevo, una terminal con Bash y un editor de texto. Si no tenés el camino, `git clone https://github.com/pathsto/ciberseguridad.git` lo descarga. Después, desde donde lo clonaste:

```sh
cd ciberseguridad/tramos/desarrollo-web/labs/03-un-cambio-por-vez
git --version
bash preparar.sh
cd trabajo/arreglos
git rev-parse --show-toplevel
```

La última orden dice en qué repositorio estás. Tiene que terminar en `trabajo/arreglos`. **Fijate cada vez que abras la terminal:** el camino que descargaste también es un repositorio, y desde otra carpeta las órdenes caerían ahí.

**Si algo falla, no sigas con el paso siguiente.** Anotá la orden y el mensaje.

- Preparaste de más: `git restore --staged` y el nombre del archivo lo saca de la preparación. Tus líneas siguen en la carpeta.
- Se abrió un editor que no conocés: si es Vim, Esc, después `:q!` y Enter. Con un `git commit` común eso cancela el commit; volvé a escribirlo con `-m`. Después de un `git revert` no lo cancela, porque Git ya había escrito un mensaje: fijate con `git log --oneline`. Si el commit está, `git reset --soft HEAD~1` lo saca y deja los cambios preparados; guardalos con `git commit -m` y tu motivo.
- Una salida larga termina en `:`. Es un visor: la barra espaciadora avanza y `q` sale.
- Guardaste mal **tu último** commit: `git reset --soft HEAD~1` lo saca de la historia y deja sus cambios preparados. `HEAD~1` es el commit anterior al actual. Después, `git restore --staged .` los deja sin preparar. Usalo solo con un commit tuyo que nadie más tenga, y nunca con los dos que ya estaban.
- `git revert` avisa un conflicto, o deshiciste el commit que no era y todavía no guardaste: `git revert --abort` y revisá el número. Si contesta `not uptodate`, editaste un archivo después del revert: corré `git add` con su nombre y repetí. Eso descarta también lo que editaste.
- Se enredó todo: volvé a la carpeta del laboratorio, cambiale el nombre a `trabajo` y corré `bash preparar.sh` otra vez.

## 1. Qué dice la documentación (15 min)

- [Pro Git, §2.2](https://git-scm.com/book/es/v2/Fundamentos-de-Git-Guardando-cambios-en-el-Repositorio): «Ignorar Archivos» y «Ver los Cambios Preparados y No Preparados». El libro dice «confirmar» por hacer un commit.
- [git revert](https://git-scm.com/docs/git-revert), en inglés: solo «Description», el texto que está antes de «Options».

Contestá con tus palabras y copiá las pocas palabras que lo sostienen:

1. Preparaste todos tus cambios y `git diff` no muestra nada. ¿Es un error?
2. ¿Qué dos cosas compara `git diff --staged`?
3. ¿Cuándo aconseja el libro crear `.gitignore`, y para evitar qué?
4. `git revert`, ¿borra el commit que deshace? ¿Qué hace en su lugar?
5. ¿Cómo tiene que estar tu carpeta antes de un `git revert`?

Si una página no abre, contestá con las lecturas y anotá qué quedó sin cotejar.

## 2. Tres cambios mezclados (35 min)

Caso ficticio. Una cooperativa de vivienda usa una página para los arreglos que piden sus habitantes: `lista.html` los muestra y `nuevo.html` tiene el formulario. `estilos.css` les da el aspecto. No hace falta que sepas escribir esas páginas: alcanza con leer las líneas que cambian.

Quien las mantiene dejó, sin guardar, todo lo de la semana. Esta es su nota:

> - En el formulario, tocar «Sector» activaba el campo Título. Ya está corregido: cada etiqueta nombra en `for` el campo al que lleva.
> - Pasé las dos páginas al color bordó del cartel de la entrada. Hay una línea en `estilos.css` y otra en cada página, `theme-color`, que le sugiere al navegador un color para su propia ventana.
> - Bajé `contactos.csv` para llamar a la gente. Es para uso de la oficina: **no tiene que entrar en la historia**.

Abrí `nuevo.html` con el navegador, desde el explorador de archivos, para ver de qué se habla. «Enviar» no guarda nada: todavía no hay un servidor.

1. Mirá qué hay, sin cambiar nada: `git log --oneline`, `git status` y `git diff`.
2. En papel, hacé la lista de **cada línea que entra** y ponele al lado su motivo. ¿Qué archivo tiene dos motivos? ¿Qué motivo está en más de un archivo?
3. **Primer commit: la corrección.** Con `git add -p nuevo.html` elegís bloque por bloque. Antes de contestar cada uno, decí a qué motivo pertenece. Anotá qué esperás, corré `git diff --staged` y, si coincide, `git commit -m "…"` con tu mensaje.
4. **Segundo commit: el color,** entero. Prepará los archivos que correspondan con `git add` y sus nombres. Mirá antes de guardar.
5. **Tercer commit: que los contactos no entren.** Antes, anotá qué va a dejar de mostrar `git status`. Después creá el archivo y mirá:

   ```sh
   echo 'contactos.csv' > .gitignore
   git status
   ```

   `>` escribe ese texto en un archivo y reemplaza lo que hubiera. Ahora hay un archivo nuevo para preparar, y no es `contactos.csv`. Seguí el mismo ciclo.
6. `git status` tiene que decir `nothing to commit, working tree clean`. Escribí qué habría pasado en el paso 4 con `git add .`, que prepara todo lo de la carpeta.

**Para retomar:** los tres commits ya están. Guardá tu lista de líneas y motivos.

## 3. Un cuarto cambio, en una rama (15 min)

Piden que el formulario ofrezca también el sector Terraza: hay dos arreglos de ahí que nadie pudo cargar.

1. `git switch -c sector-terraza` crea la rama y te pasa a ella.
2. En `nuevo.html`, sumá `<option>Terraza</option>` después de la línea de Patio. Preparalo, miralo y guardalo.
3. Predecí: si volvés a `main` y abrís `nuevo.html`, ¿vas a ver Terraza? Comprobalo con `git switch main`.
4. Uní la rama con `git merge sector-terraza`. ¿Dice `Fast-forward`? Explicá por qué. Abrí el archivo otra vez.
5. No borres la rama: el verificador la busca.

## 4. Deshacer solo el color (15 min)

La cooperativa vuelve al azul: el bordó ya se usa en los avisos urgentes.

1. Buscá el commit del color en `git log --oneline` y leelo con `git show` y su número. ¿Tiene un solo motivo?
2. Anotá qué líneas van a salir y cuáles van a entrar, y qué dos cosas de `nuevo.html` tienen que seguir como están.
3. `git revert --no-commit` y su número. Mirá con `git diff --staged`, compará y guardá con **tu** motivo.
4. Comprobá, y anotá con qué lo viste: la etiqueta sigue corregida, Terraza sigue, el azul volvió y la historia muestra el cambio de color y su vuelta atrás.

## 5. Un archivo que ya estaba (15 min)

`acceso-deposito.txt` tiene el código del candado del depósito, inventado. Entró en el segundo commit, antes de que llegaras.

1. Sumalo a `.gitignore`: `echo 'acceso-deposito.txt' >> .gitignore`. Con `>>` se agrega al final, sin reemplazar lo que había.
2. La cooperativa cambió el candado. Escribí el código nuevo, `5530`, en `acceso-deposito.txt` y guardá el archivo.
3. Predecí qué va a mostrar `git status`, y correlo. Explicá la diferencia con lo que pasó con `contactos.csv`.
4. `git rm --cached acceso-deposito.txt` hace que Git deje de registrarlo y lo deja en tu carpeta. Corré `git status` y leé bien qué quiere decir ahí `deleted`. Prepará también `.gitignore` y guardá las dos cosas juntas.
5. Buscá en qué commits aparece, con `git log --oneline -- acceso-deposito.txt`. Lo que va después de `--` es el nombre de un archivo: muestra solo los commits que lo tocaron. Tomá el más viejo y mostrá el archivo como estaba: `git show NÚMERO:acceso-deposito.txt`.
6. Escribí por qué el código viejo sigue ahí, por qué el nuevo no, y qué habría que hacer si el candado no se hubiera cambiado.

Anotá cuántas cosas esperás tener mal. Desde la carpeta del laboratorio (`cd ../..`), corré:

```sh
bash check.sh arreglos
```

Dice qué falta, no cómo se arregla. No juzga tus mensajes. Leé `git log --oneline` como si no hubieras estado: ¿cada línea dice qué cambió y por qué?

## 6. La ludoteca (20 min)

**Sin ayuda.** Podés mirar las lecturas y tus notas; nada más. Caso ficticio. `trabajo/ludoteca` tiene la historia de la cartelera de una ludoteca, `cartelera.txt`. La guardó otra persona. Llega este pedido:

> El sábado volvemos al horario de antes. Todo lo demás de la cartelera está bien como está hoy.

1. Decidí qué commit te interesa y escribí qué esperás encontrar en él **antes** de abrirlo.
2. Cumplí el pedido con al menos un commit nuevo. No reescribas los que ya estaban.
3. Demostrá que no cambiaste nada más. Elegí vos con qué.
4. Desde la carpeta del laboratorio, corré `bash check.sh ludoteca`.
5. Escribile dos frases a la persona que guardó esa historia: qué te complicó el trabajo y qué le pedirías la próxima vez. Y anotá qué no se puede saber mirando solo el repositorio.

> **Fuente:** «Ignorar Archivos», «Ver los Cambios Preparados y No Preparados» y «Eliminar Archivos», de [Pro Git, §2.2](https://git-scm.com/book/es/v2/Fundamentos-de-Git-Guardando-cambios-en-el-Repositorio), de Scott Chacon y Ben Straub, CC BY-NC-SA 3.0, y el manual de [git revert](https://git-scm.com/docs/git-revert), del proyecto Git, GPL-2.0: solo enlace y paráfrasis. Qué hace tocar una etiqueta, de [label](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/label), y qué es `theme-color`, de [theme-color](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/meta/name/theme-color), las dos en inglés, de los colaboradores de MDN, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/deed.es); cambios: resumen y traducción. Los casos, las páginas y los programas son propios.
