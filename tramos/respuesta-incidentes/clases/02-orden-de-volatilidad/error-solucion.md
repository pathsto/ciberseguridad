# Solución: el informe para Marta

Las equivocadas son la **2**, la **5** y la **8**.

## Las tres equivocadas

**2. La conexión era del equipo consigo mismo.** **Evidencia:** en `antes/conexiones.txt`, los dos renglones tienen `127.0.0.1` de los dos lados, y esa dirección es el propio equipo. Los puertos están cruzados: 38013 y 45866, 45866 y 38013. **Prueba mínima:** mirar las direcciones y no los puertos. Si fuera a otro equipo, `Peer Address` tendría otra. **Qué hacía falta:** saber que toda conexión tiene un puerto en cada punta. Que sean distintos no dice nada del destino.

**5. La leyó quien estaba juntando.** **Evidencia:** en `antes/recoleccion.csv`, el comando 4, `cat /tmp/totoral-nota.txt`, es de las 03:07:44. En `agregado.txt`, la última lectura de la nota es de ese mismo segundo. **Prueba mínima:** poner las dos horas una al lado de la otra. **Qué hacía falta:** separar lo que agregó la recolección. Si alguien la había leído antes, esa fecha ya se perdió, así que tampoco se puede decir que nadie lo hizo.

**8. Un hash distinto dice que el contenido es distinto, y nada más.** **Evidencia:** `antes/programa-hash.txt` y el final de `agregado.txt` tienen dos hashes diferentes. Ninguno de los archivos guardados muestra qué hace el programa. `escena.py` agrega un renglón al azar al final de la copia, y con eso alcanza para cambiar el hash. **Prueba mínima:** hacer una copia de cualquier archivo, agregarle un renglón y calcular los dos hashes. Van a ser distintos. **Qué hacía falta:** no pasar de «es otro archivo» a «hace otra cosa».

## Las que se sostienen y se les parecen

- **1** es correcta: en `recoleccion.csv` hay seis renglones y los seis tienen 0 en `salida`, que quiere decir sin error.
- **3** es correcta: `agregado.txt` muestra la ruta con `(deleted)`, y el comando 3 pudo leer `/proc/5/exe`.
- **4** se parece a la 3 y también es correcta. Aunque estuviera el programa entero, sería el archivo del que arrancó, no su memoria.
- **6** se parece a la 5, porque habla de la misma nota. Acá el archivo dice «No such file or directory»: el comando miró y no la encontró.
- **7** se parece a la 8: las dos usan un hash. La 7 compara el contenido de una copia en dos momentos y dice solo que es el mismo. Se comprueba volviendo a calcular el hash.
- **9** es correcta: `antes/registro.txt` y `despues/registro.txt` son iguales. No dice que el equipo se haya reiniciado de verdad, y no hace falta para lo que afirma.
