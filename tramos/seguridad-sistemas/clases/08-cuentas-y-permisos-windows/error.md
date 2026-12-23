# La hoja del taller

Caso ficticio. Alguien escribió esta hoja para quien llegue nuevo al taller de bandoneones. Habla de cuentas y archivos de una máquina con Windows y UAC en su modo clásico. Suena segura. **Tres de las nueve afirmaciones están equivocadas.**

Para cada una que marques, escribí **qué la refuta** y **la prueba mínima** que lo muestra: un token, una lista corta y un pedido, con el resultado que esperás. Para las correctas, qué regla las sostiene. Podés usar tu función.

> **Permisos en nuestra máquina**
>
> 1. Si dos grupos habilitados en tu token aparecen en la lista, uno con lectura y otro con escritura, y ninguna entrada te niega nada, un programa puede pedir las dos cosas y abrir el archivo.
> 2. Si la lista le niega algo a uno de tus grupos, ese archivo queda cerrado para vos.
> 3. Cuando ninguna entrada te da lo que pedís, no entrás, aunque nadie haya escrito una negación.
> 4. Al cambiarle el nombre a una cuenta, sus accesos siguen: la lista guarda el SID.
> 5. Un permiso puesto en el archivo puede valer más que una negación que viene de la carpeta, porque se lee antes.
> 6. Nélida, sin elevar, es como cualquiera que no está en `Administrators`: esas entradas no la afectan.
> 7. Abrir el editor como administrador no alcanza para guardar en un archivo cuya primera entrada le niega escribir a `Administrators`.
> 8. Un archivo sin lista de permisos lo puede abrir cualquiera de la máquina.
> 9. Con la lista vacía pasa lo mismo: si nada niega, se puede entrar.

La hoja se va a pegar en la pared: lo que no corrijas, alguien lo va a usar para decidir.
