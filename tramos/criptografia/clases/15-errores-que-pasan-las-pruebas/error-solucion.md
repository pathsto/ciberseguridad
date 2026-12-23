# Solución: la guía para revisar el próximo programa

Las equivocadas son la **3**, la **6** y la **8**.

## Las tres equivocadas

**3. Que no se repitan no dice de dónde salen.** `random` también da diez mil códigos distintos. **Evidencia:** la documentación de Python dice que ese módulo no es para seguridad, y con la misma semilla da los mismos valores. **Prueba mínima:** con el programa sin corregir, pedir diez mil códigos y ver que son distintos; después fijar la semilla dos veces, como en `prueba_codigo_sin_semilla`, y ver que se repite. La primera prueba pasa y el generador es el malo. **Qué hacía falta:** separar «no se repite» de «no se puede calcular».

**6. La clave ya la vieron.** Estuvo un año en una carpeta con más gente. **Evidencia:** esa carpeta, y el §5.5 de la SP 800-57 del NIST, que pide dejar de usar para cifrar una clave comprometida. **Prueba mínima:** mudar la clave vieja a `clave.txt`, hacer una copia nueva y abrirla con la clave que figura en el programa viejo: abre. **Qué hacía falta:** preguntarse quién la tiene, no dónde está. La razón que da la guía apunta a algo real, porque con una clave nueva las copias viejas no abren. Se resuelve abriéndolas con la anterior y cifrándolas de nuevo.

**8. Que la frase sola no abra no dice cuánto cuesta probar otra.** **Evidencia:** SHA-256 es rápido. Donde se probó la clase, hizo unos 3.400.000 cálculos por segundo; Argon2id, unos 70. El salt no es secreto: va en la copia. Obliga a repetir la cuenta para cada copia y no la hace más lenta. **Prueba mínima:** medir cuánto tarda cada función en convertir mil frases. **Qué hacía falta:** mirar qué función convierte la frase, porque la prueba de la frase completada pasa con las dos.

## Las correctas que se les parecen

- **1** es correcta: dice qué muestra la ida y vuelta y dónde termina.
- **2** es correcta: una prueba que pasa con el programa malo no lo separa del bueno.
- **4** es correcta: es el control. Sin él, un programa que rechaza todo también pasaría.
- **5** es correcta y se parece a la 3. En las dos, un resultado bueno se queda corto. La 5 lo reconoce y la 3 no.
- **7** es correcta: el nonce es nuevo en cada cifrado, y con otro nonce sale otro texto cifrado. Cada resultado lleva el suyo, así que los dos abren. Se ve llamando dos veces a `cifrar`. El comando `guardar` no sirve para mostrarlo: con la misma fecha, la segunda copia pisa a la primera.
- **9** es correcta y se parece a la 6: las dos hablan de sacar la clave del código. La 9 dice cómo encontrarla, y no qué hacer si ya la vieron. Sacar el archivo sirve en un solo sentido: si el programa deja de cifrar, la clave vieja todavía puede estar escrita, por ejemplo en un comentario. Por eso hay que leer.

Los atajos no sirven acá: el largo de la frase no separa las equivocadas de las correctas, y no hay una por cada par.
