# La guía de los scripts

Caso ficticio. El sobrino le dejó a Marta esta guía para usar los tres scripts de la clase en el servidor de la ferretería, que ya está andando. Está ordenada y suena segura. **Tres de las nueve afirmaciones están equivocadas.**

Para cada afirmación, decidí si es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: qué correrías, qué esperás que dé y, si pudiste probarlo, qué dio. Para las correctas, escribí qué la sostiene.

Podés probar en `/tmp/ensayo`, sin `sudo`. Lo que necesita `/` o un nginx de verdad se prueba solo en la máquina virtual de la clase 13; si no la tenés, escribí la prueba y no la corras.

> **Guía para usar los scripts**
>
> 1. Si falta la carpeta `sites-available`, `2-sitio.sh` sale con 1 y no escribe nada: comprueba lo que necesita antes de hacer el primer cambio.
> 2. Para saber si un script es idempotente alcanza con correrlo dos veces seguidas: si la segunda vez sale con 0 y no muestra errores, lo es.
> 3. `mkdir -p` se puede dejar en un script que se corre muchas veces: si la carpeta ya está, no da error ni toca lo que tiene adentro.
> 4. Si `3-servicio.sh` corta en `nginx -t`, el sitio que ya estaba andando se sigue viendo, pero no conviene reiniciar la máquina hasta arreglarlo.
> 5. Si `2-sitio.sh / 9090` dice `igual` en las tres líneas, nginx ya está contestando en el 9090: no quedaba nada por cambiar.
> 6. Pasar del 8080 al 9090 con `2-sitio.sh` no deja los dos puertos en el archivo: lo escribe entero, no le agrega líneas.
> 7. Ensayar `2-sitio.sh` en `/tmp/ensayo` muestra qué archivo y qué enlaces deja, pero no que nginx entienda ese archivo.
> 8. Un argumento vacío cuenta como argumento: comprobar que `$#` sea 2 no alcanza para saber que la raíz llegó bien.
> 9. Como los tres scripts se pueden repetir, para cambiar de puerto da lo mismo correr el 3 antes o después del 2: importa que al final hayan corrido los dos.

Marta va a darle esta guía a quien contrate: lo que no corrijas, lo va a creer.
