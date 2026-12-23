# Solución: el informe de la segunda máquina

Las equivocadas son la **2**, la **6** y la **7**. Lo que habla de nginx o de apt es una deducción: no se corrió en una máquina virtual con Debian 13.

## Las tres equivocadas

**2. El último `$?` es el del último comando.** Con `;`, cada script corre haya pasado lo que haya pasado con el anterior, y el `echo` muestra solo el código del 3. **Evidencia:** el caso `e` del tramo 1, donde el 2 salió con 1 y al final se leyó un 0. **Prueba mínima:** `./2-sitio.sh /tmp/nada 8080; true; echo $?` muestra un 0 después de una falla. Por ejemplo, el 1 pudo cortar por falta de red en una máquina que ya tenía nginx, y el 3 salir bien igual. **Qué hacía falta para darse cuenta:** preguntar de quién es el número. Quizás los tres hayan terminado bien; este 0 no lo muestra.

**6. Se arregló la máquina, no la hoja.** Los permisos quedaron bien en `ferreteria-2` y en ningún otro lado. **Evidencia:** el informe cuenta un arreglo hecho a mano y ninguna corrida desde cero con la hoja. La de la clase 14 pide esos permisos, pero no dice con qué comandos dejarlos, y en esta máquina no alcanzó. **Prueba mínima:** `rm -r /tmp/otra`, crear de nuevo la máquina y seguir esa hoja con el imitador, en una terminal con `umask 077`, corriendo solo los comandos que trae. Para crear la carpeta y dar los permisos hay que escribir comandos que la hoja no tiene: ahí ya se ve que no alcanza. Si creás la carpeta y la lista y no tocás los permisos, vuelve el 403. **Qué no prueba:** que una persona que sepa hacerlo no pueda completarla igual. **Qué hacía falta:** separar «esta máquina anda» de «lo escrito alcanza». Para lo segundo hay que anotarlo y empezar de cero.

**7. El 3 no sabe de quién es la lista.** Pide `/lista.txt` y sale con 0 si alguien se la entrega. **Evidencia:** el caso `g` del tramo 2: `listo`, código 0 y el contenido de `agenda`. **Prueba mínima:** ese mismo caso, y después pedir la lista y compararla con la de Marta. **Qué hacía falta:** leer qué comprueba el script. Usa `-o /dev/null`: el contenido ni se mira.

## Las correctas que se les parecen

- **1** es correcta: el 2 corta en la primera carpeta que falta. Se parece a la 2 en que habla de un código, pero no le pide más de lo que dice.
- **3** es correcta: el 126 lo pone Bash cuando encuentra el archivo y no lo puede ejecutar, y el mensaje nombra al propio 2, no a algo que el 2 haya llamado.
- **4** es correcta. Un 403 solo no alcanzaría para saberlo; la línea del log, con la ruta de la lista, muestra que contestó este sitio y que lo frenaron los permisos.
- **5** es correcta y es la que más se confunde con la 7. Las dos hablan de comparar, pero la 5 dice hasta dónde llega su prueba.
- **8** es correcta: son datos propios de cada máquina. En los tres scripts no aparece `hostname` ni ningún nombre de equipo.
- **9** es correcta: con un problema pasajero de red, `update` deja un aviso y sale con 0. El que falla después es `install`.
