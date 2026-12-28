# El informe sobre el disquete

Caso ficticio. Iván le pide a un asistente un informe sobre el disquete de la sala. El informe está escrito para esta clase. Es ordenado y suena seguro. **Tres de las nueve afirmaciones están equivocadas:** la imagen las contradice, o no alcanza para decirlas.

Usá lo que sacaste: las entradas, las salidas de `istat`, los tres recuperados y `hashes-antes.csv`. Si no lo tenés a mano, está todo en `ejemplo/salidas.txt`, en el laboratorio.

Para cada afirmación que marques, escribí **la evidencia que la refuta**, con el lugar donde se ve, y **la prueba mínima** que lo muestra: qué mirarías y qué esperás ver. Para las otras, escribí qué las sostiene.

> **Informe sobre el disquete de la sala**
>
> 1. De las cinco primeras entradas del directorio, tres están borradas: empiezan con el byte `e5`.
> 2. La entrada 5 se llamaba `PISTA.TXT`: su contenido es una lista de pistas.
> 3. Lo recuperado de la entrada 5 es igual al archivo original: coincide con el hash que se guardó antes de borrarlo.
> 4. Lo recuperado de la entrada 4 está completo: mide 2.916 bytes, como dice su entrada.
> 5. Hay renglones de pistas que aparecen en los dos recuperados, el de la entrada 4 y el de la entrada 5.
> 6. Los 512 bytes que devolvió `icat` para la entrada 6 son de `GRILLA.TXT`, un archivo que sigue a la vista.
> 7. Si la entrada 4 estaba en clusters seguidos, se borró antes de que `GRILLA.TXT` ocupara el 9 y el 10.
> 8. La entrada 6 se borró el 23 de agosto a las 16:36: es la última fecha y hora que tiene.
> 9. Con esta imagen no se puede decir qué persona borró los tres archivos.

Con este informe, Marta va a decidir si hay que volver a pedirles los datos a los socios.
