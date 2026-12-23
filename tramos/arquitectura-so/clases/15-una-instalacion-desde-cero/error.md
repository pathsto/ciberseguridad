# El informe de la segunda máquina

Caso ficticio. El sobrino montó un segundo servidor para la ferretería con los scripts y la hoja de la clase 14, y le dejó a Marta este informe. Está ordenado y suena seguro. **Tres de las nueve afirmaciones están equivocadas.**

Para cada afirmación, decidí si es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: qué correrías, qué esperás que dé y, si pudiste probarlo, qué dio. Para las correctas, escribí qué la sostiene.

Podés probar en `/tmp/otra`, sin `sudo` y con el imitador. Lo que necesita `/` o un nginx de verdad se prueba solo en una máquina virtual propia; si no la tenés, escribí la prueba y no la corras.

> **Informe de la instalación en `ferreteria-2`**
>
> 1. La primera vez, el 2 dijo que faltaba la carpeta `precios` y salió con 1. Podían faltar más cosas: se detiene en la primera que no encuentra.
> 2. Más tarde corrí los tres en una sola línea, separados con `;`, y el `echo $?` del final dio 0. Los tres terminaron bien.
> 3. Al correr sin `sudo` el 2 recién copiado vi `bash: ./2-sitio.sh: Permission denied` y un 126. No dice nada del sitio: el script no llegó a empezar, así que no se comprobó ni se cambió nada.
> 4. El 3 falló con un 403, y en `error.log`, el log (archivo de registro) de errores de nginx, figura la ruta de la lista con `Permission denied`. El sitio estaba cargado; faltaban permisos en el camino.
> 5. El archivo del sitio tiene el mismo hash en las dos máquinas. Eso confirma que el 2 escribió lo mismo en las dos, y no dice nada de los precios.
> 6. Puse los permisos a mano, sin tocar la hoja, corrí de nuevo el 3 y dio `listo`. La hoja y los scripts alcanzan para montar una tercera máquina.
> 7. El 3 confirma que el 8080 entrega `lista.txt`. Si contestara otro sitio en lugar del nuestro, habría salido con 1.
> 8. `/etc/hostname` y `/etc/machine-id` dan distinto al comparar las dos máquinas. Es lo esperable, y ninguno de los tres scripts depende de ellos.
> 9. Sin red, el 1 puede cortar recién en `apt-get install`, aunque el problema ya estuviera en el `apt-get update` de la línea anterior.

Marta va a guardar este informe para la próxima instalación: lo que no corrijas, lo va a creer.
