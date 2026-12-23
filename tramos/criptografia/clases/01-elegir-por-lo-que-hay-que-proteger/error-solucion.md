# Solución: la guía para la cooperativa

Las equivocadas son la **4**, la **5** y la **8**.

## Las tres equivocadas

**4. El hash al lado no detecta a quien puede escribir en la carpeta.** **Evidencia:** calcular un hash no pide ninguna clave. Quien puede cambiar el peso puede escribir también el hash nuevo. **Prueba mínima:** `huella.py`, con `referencia = huella(cambiado)`: el último renglón da `True` con un peso falso. **Qué hacía falta:** preguntar contra quién. Contra un error de copia, ese hash alcanzaría; contra alguien de la carpeta, no: solo se nota si se olvida de cambiarlo. Hace falta un MAC, con una clave que esa gente no tenga.

**5. Quien puede comprobar un MAC puede fabricarlo.** **Evidencia:** las pantallas y la oficina tienen la misma clave, y con ella se hacen las dos cosas. «Solo para comprobar» es una intención, no un límite de la herramienta. **Prueba mínima:** la quinta línea de `marca.py`: una marca hecha con la clave de la pantalla se acepta. **Qué hacía falta:** distinguir «lo hizo alguien que tiene la clave» de «lo hizo la oficina». Que se confíe en las pantallas es una buena razón para usar un MAC, pero no es algo que el MAC demuestre. Para demostrarlo haría falta una firma.

**8. Una firma no vuelve cierto lo que se firma.** **Evidencia:** la firma dice que esos bytes los firmó quien tiene la clave privada y que no cambiaron después. Si la humedad se midió o se anotó mal, se firma el número equivocado. **Prueba mínima:** en `marca.py`, calculá la marca de un texto con una humedad inventada: `acepta` da `True`. Es un MAC y no una firma, pero el límite es el mismo: ninguno de los dos mira el lote. **Qué hacía falta:** preguntar desde qué momento protege. Lo que pasó antes de firmar queda afuera.

## Las correctas que se les parecen

- **1** es correcta: Base64 se usa para que el dato entre, y no se promete otra cosa.
- **2** es correcta. Se parece a la 4, porque promete que el cambio se nota, pero acá sin la clave no se puede armar un archivo que abra bien.
- **3** es correcta: el mismo hash que falla en la 4 sirve acá, por dos razones. El problema es la señal y no una persona, y la referencia está donde nadie más escribe.
- **6** es correcta y se parece a la 5. Habla de quien **no** tiene la clave, que es lo que un MAC sí resuelve.
- **7** es correcta: a diferencia del MAC, comprobar y fabricar usan claves distintas.
- **9** es correcta: el secreto va en la clave. Habría que cambiar algo si se supiera la clave, o si apareciera una falla en el algoritmo.
