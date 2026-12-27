# El informe para Iván

Caso ficticio. Iván le pide a un asistente un informe de la corrida de ejemplo. El informe está escrito para esta clase. Es ordenado y suena seguro. **Tres de las nueve afirmaciones están equivocadas:** las salidas las contradicen, o no alcanzan para decirlas.

Todos usan la corrida de ejemplo, también quienes trabajaron con su máquina virtual. Son cuatro archivos de la carpeta `ejemplo/` del laboratorio: `copia.txt`, `completar.txt`, `archivos.txt` y `diferencias.txt`.

Para cada afirmación que marques, escribí **la evidencia que la refuta**, con su archivo y su renglón, y **la prueba mínima** que lo muestra: qué mirarías y qué esperás ver. Para las otras, escribí qué las sostiene.

> **Informe sobre el disco de la grilla**
>
> 1. Se copiaron 16.777.216 bytes con el `dd` de uutils coreutils, versión 0.10.0, y eso tiene que figurar en la ficha.
> 2. El original y `copia.img` tienen el mismo contenido: sus hashes coinciden y `cmp` no mostró diferencias.
> 3. Nadie cambió nada en ese disco entre el corte de corriente y la copia, porque su hash dio siempre igual.
> 4. La copia archivo por archivo trae los siete días de la programación y la nota del equipo.
> 5. El texto con la marca `TOTORAL-BORRADA` está en la imagen, y la copia archivo por archivo no lo trae.
> 6. El texto de `ultimo-cambio.txt` lo agregó `e2fsck` al completar el journal: antes no estaba en la copia.
> 7. Entre `copia.img` y `otra.img` hay cinco bytes distintos, y el primero está en `domingo.txt`.
> 8. Para leer la programación da igual usar `otra.img`: casi todos sus bytes distintos están en espacio libre.
> 9. Estas salidas no dicen quién cambió `otra.img`, ni si fue a propósito.

Con este informe, Iván va a decidir qué copia se usa y qué se le cuenta a Marta.
