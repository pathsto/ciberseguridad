# El informe para abrir

Caso ficticio. Iván hizo otro intento, en otra carpeta y con otra base, y le pidió a un asistente el informe para Marta. El informe está escrito para esta clase. Es ordenado y suena seguro. **Tres de las nueve afirmaciones están equivocadas:** las salidas o los datos del caso las contradicen, o no alcanzan para decirlas.

Esto dio su árbol, `otro`:

```text
Cada regreso, sobre trabajo/otro
  la clave por la que entraron            no
  una clave que nadie explica             no
  una tarea que nadie explica             no
  un permiso de sudo que nadie explica    no
  esta noche, cuando corra respaldo.sh    AGREGA una clave a root
Los accesos de la radio
  Iván                                    entra
  Lucía                                   entra
```

Esto, dos de las copias:

```text
copia-15: integrity_check: ok
  1  Remera            18000
  2  Bolsa de tela      8000
  3  Cuaderno           5500
  4  Taza                600
  5  Disco de coplas   12000
  6  Calco               900
  ventas: 10, de la 97 a la 107. Total: 172000
```

```text
copia-16: no abre. SQLite dice: file is not a database
```

Y esto, su base nueva, que parte de `copia-14`:

```text
nueva: integrity_check: ok
  1  Remera            18000
  2  Bolsa de tela      8000
  3  Cuaderno           5500
  4  Taza               6000
  5  Disco de coplas   12000
  6  Calco               900
  7  Gorra              9500
  ventas: 13, de la 97 a la 113. Total: 143100
```

La lista de precios, el registro, las confirmaciones y el alcance son los de la práctica. Con ellos, las operaciones confirmadas y posteriores a `copia-14` son la 104, 105, 106, 108, 109, 111, 112, 113 y 114.

Para cada afirmación que marques, escribí **la evidencia que la refuta**, con su renglón, y **la prueba mínima** que lo muestra: qué mirarías o qué correrías, y qué esperás ver. Para las otras, escribí qué las sostiene.

> **Informe para abrir**
>
> 1. La clave `W3PN` ya no abre nada en `otro`, y a Iván no le sacaron su acceso.
> 2. En `root` no hay ninguna clave ajena, y va a seguir así después de abrir.
> 3. `otro` se probó por cinco caminos. De los programas de `/usr/bin`, esa prueba no dice nada.
> 4. `copia-15` está bien formada y no sirve: ninguna operación explica el precio de la Taza.
> 5. `copia-16` no abre porque quien entró la dañó.
> 6. En la base nueva, la Taza vale 6.000, y la venta 108 figura a 600 cada una. Las dos cosas están bien.
> 7. La base nueva tiene todas las operaciones confirmadas: abre, da `ok` y suma 143.100.
> 8. Reinstalar `tienda` no alcanzaba: si la clave `W3PN` volvía con la configuración, se podía entrar igual.
> 9. La venta 107 no está en la base nueva. Eso no quiere decir que no haya existido.

Con este informe, Marta va a decidir si se abre.
