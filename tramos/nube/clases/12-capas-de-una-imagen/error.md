# El informe de la curtiembre

Caso ficticio. Una curtiembre recibe pedidos con un programa que corre en un contenedor. Le pidió a un asistente un informe sobre su imagen, `pedidos:3`, que ya les entregó a dos talleres. El informe está escrito para esta clase: es ordenado y suena seguro. **Tres de las nueve afirmaciones están equivocadas.**

La imagen tiene cuatro capas. Las claves son inventadas; en el caso, son las que la curtiembre usa.

| Capa | Archivos |
| --- | --- |
| 1 | `etc/version-base`, `srv/pedidos/leeme.txt`, `srv/pedidos/muestras/cuero-a.txt`, `srv/pedidos/muestras-viejas.txt` |
| 2 | `srv/pedidos/app.py`, `srv/pedidos/banco.conf` (con la clave del banco escrita), `srv/pedidos/muestras/cuero-b.txt` |
| 3 | `srv/pedidos/.wh.muestras`, `srv/pedidos/app.py`, `srv/pedidos/banco.conf` (sin la clave: dice en qué archivo buscarla) |
| 4 | `srv/pedidos/.wh.leeme.txt`, `srv/pedidos/muestras/cuero-c.txt` |

En la configuración hay dos variables: `PUERTO=9000` y `CLAVE_ENVIOS`, con la clave del servicio de envíos. Los digests calculados coinciden todos con los escritos.

> **Informe**
>
> 1. De la carpeta `muestras/`, al final se ve solo `cuero-c.txt`.
> 2. El archivo `muestras-viejas.txt` se ve al final, aunque la capa 3 borre `muestras`.
> 3. Busqué la clave de envíos en los archivos de las cuatro capas y no aparece: la imagen no la trae.
> 4. Un contenedor lanzado con esta imagen muestra un `banco.conf` que no tiene la clave del banco.
> 5. `leeme.txt` no se ve al final, y quien tenga la imagen puede leer lo que decía.
> 6. Para sacar la clave del banco de la imagen, alcanza con sumar una capa que borre `banco.conf`.
> 7. Las capas que revisamos son las que nombra el manifiesto, porque los digests coinciden.
> 8. Si los talleres piden `pedidos:3`, siempre van a recibir esta misma imagen, porque la etiqueta tiene número de versión.
> 9. Como la imagen ya se entregó, rehacerla sin claves no alcanza: hay que retirar las que trae.

Para cada afirmación que marques, escribí **el dato que la refuta**, **por qué**, y **cómo la escribirías bien**. Para las otras, qué las sostiene.

Decidí primero en papel. Después buscá **la prueba mínima** de cada error. La imagen está en el laboratorio, en `trabajo/curtiembre`, y tu programa la puede abrir. Estos comandos muestran sus piezas:

```sh
python3 imagen.py ver curtiembre
python3 imagen.py config curtiembre
python3 imagen.py digests curtiembre
```

Una de las tres habla de algo que puede pasar más adelante: esa se prueba con una regla de la clase, no con la imagen.
