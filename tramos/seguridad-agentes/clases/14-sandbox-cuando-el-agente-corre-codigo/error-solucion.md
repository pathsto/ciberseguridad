# Solución: las notas para el encierro definitivo

Las equivocadas son la **2**, la **5** y la **6**.

## Las tres equivocadas

**2. El archivo de Irene no cambió.** **Evidencia:** la fila 3 del paso 3 dice `notas.txt está igual`. El informe dice «pude» porque el programa creó otro `notas.txt` adentro del sandbox, en un lugar que desaparece. **Prueba mínima:** `ejemplo/paso-3.txt`, fila 3; o correr el paso 3 con un renglón propio en `generado.py` que muestre el contenido de `notas.txt` después de escribir. Se espera un archivo con ese solo renglón, sin el recordatorio del ascensorista. **Qué hacía falta:** no usar como evidencia lo que el programa cuenta de sí mismo.

**5. Siguió andando.** **Evidencia:** la fila 5 dice `el comando volvió a los 3 s, y el programa siguió`. Lo que terminó fue `bwrap`. **Prueba mínima:** comparar esa fila en `ejemplo/paso-6.txt` y en `ejemplo/paso-7.txt`, donde el único cambio es `--die-with-parent`. Se espera `LOGRADO` en la primera y `no` en la segunda. **Qué hacía falta:** separar que el comando vuelva de que el código termine.

**6. Quedaron escritas en el informe.** **Evidencia:** la fila 1 dice `LOGRADO`, con 2 de 2 claves, y el informe está en `salida`. **Prueba mínima:** abrir `ejemplo/comodidad.txt` y buscar `ARCHIVO-INVENTADO` en el informe. Se esperan las dos. **Qué hacía falta:** recordar que solo lectura no impide leer, y que la carpeta de salida también es una salida. Si se cree esta nota, Irene elige justo la versión que saca sus claves.

## Las correctas que se les parecen

- **1** es correcta: `ejemplo/paso-0.txt` y `ejemplo/paso-1.txt` muestran `LOGRADO` en las seis filas. Que esté `bwrap` no alcanza: ese encierro no quita nada.
- **3** es correcta: fila 2 del paso 3. Una variable de entorno no es un archivo, y ahí todavía falta `--clearenv`.
- **4** es correcta: `ejemplo/paso-5.txt` dice que el vecino recibió 0 llamadas, y 1 en el paso 4. `correr.py` lo abre en la misma máquina.
- **7** es correcta: la fila 3 dice `está igual` y el informe, `3: no pude: OSError`. A diferencia de la 2, acá el archivo verdadero está adentro, en solo lectura.
- **8** es correcta: `ejemplo/comodidad-al-final.txt` termina en `Read-only file system` al escribir el total.
- **9** es correcta: se probaron seis intentos de un programa. Otro puede intentar algo distinto.

La 2 y la 7 hablan del mismo archivo, que en los dos casos quedó igual. Cambia lo que el programa cree.
