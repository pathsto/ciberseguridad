# Solución: el informe para Iván

Las equivocadas son la **3**, la **6** y la **8**.

## Las tres equivocadas

**3. El hash no llega hasta antes de calcularlo.** **Evidencia:** en `copia.txt`, el primer hash del original se calcula recién después de anotar las 04:12:49. No hay ninguno del momento del corte. **Prueba mínima:** buscar un hash de antes con el cual comparar. No aparece en ninguna salida. **Qué hacía falta:** leer «siempre» como «entre el primer cálculo y el último». Si alguien cambió algo antes, el cambio ya estaba en el primer hash.

**6. El texto ya estaba.** **Evidencia:** en `archivos.txt`, la búsqueda en `copia.img`, que nadie completó, encuentra `TOTORAL-PENDIENTE` una vez. En `completar.txt`, ese es el primer renglón de `ultimo-cambio.txt`. **Prueba mínima:** buscar esa marca en una copia sin completar. Tiene que aparecer. **Qué hacía falta:** separar el texto de su nombre en la carpeta. `e2fsck` completó un cambio que ya estaba anotado en el disco: hizo visible el archivo, y no inventó lo que dice.

**8. Uno de esos bytes está en la programación.** **Evidencia:** en `diferencias.txt`, la posición 5435437 es de `/programacion/domingo.txt`: una copia dice `20:00` y la otra, `21:00`. **Prueba mínima:** leer ese renglón en las dos. **Qué hacía falta:** mirar dónde caen los bytes, y no cuántos son. Con cuatro de cinco en espacio libre, el que queda cambia la hora de un programa.

## Las que se sostienen y se les parecen

- **1** es correcta: `copia.txt` muestra los bytes copiados y el nombre del programa. Es raro, y es lo que contestó.
- **2** se parece a la 3: las dos usan hashes. La 2 compara dos contenidos y no dice nada de lo que pasó antes.
- **4** es correcta: están en la lista de `archivos.txt`. No dice que la copia esté completa.
- **5** se parece a la 6: las dos hablan de algo que no se ve en la carpeta. La 5 dice solo dónde está el texto, y las dos búsquedas de `archivos.txt` lo muestran.
- **7** es correcta: `cmp -l` muestra cinco renglones, y `disco.py donde` dice de quién es el primero.
- **9** es correcta: `cmp` muestra posiciones y valores. No guarda autores ni horas.
