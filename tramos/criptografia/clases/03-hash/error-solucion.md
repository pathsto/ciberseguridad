# Solución: el instructivo de los vitrales

Las equivocadas son la **3**, la **6** y la **8**.

## Las tres equivocadas

**3. `OK` dice que coinciden, no que nadie cambió nada.** La lista está en la misma carpeta y la escribe la misma cuenta. **Evidencia:** en la parte 4, con la pieza agregada y la lista rehecha, los tres renglones dieron `OK`. **Prueba mínima:** en `trabajo/publicado`, agregar un renglón a `roseton.csv`, correr `sha256sum borde.csv escalera.csv roseton.csv > HUELLAS.txt` y después `sha256sum -c HUELLAS.txt`. Da tres `OK` con una plantilla cambiada. **Qué hacía falta:** preguntar quién pudo escribir la lista.

**6. Seis dígitos se igualan probando.** Son 16.777.216 posibilidades. **Evidencia:** tu conteo de la parte 3, o la tabla de 40 rondas: la más larga pidió 91 millones de intentos, que son segundos o minutos según la máquina. **Prueba mínima:** `python3 intentos.py dado 1 resuelto` y después `python3 huella.py trabajo/dado.txt trabajo/otro.txt`. Los 6 primeros dígitos son iguales y los archivos, no. **Qué hacía falta:** contar en lugar de confiar en que un código raro es difícil.

**8. Otra página con la misma cuenta sigue al alcance.** Quien consiga la cuenta edita las dos. **Evidencia:** en la parte 5, las situaciones donde quien cambia la plantilla también escribe en la otra página son `alcance`. En la ronda 3 son la B y la C. **Prueba mínima:** repetir la prueba de la 3 con la lista en otra carpeta tuya: `mkdir ../otra`, y las dos veces `../otra/HUELLAS.txt` en lugar de `HUELLAS.txt`. Tu usuario escribe en los dos lugares, y vuelve a dar `OK`. **Qué hacía falta:** mirar quién tiene permiso, no cuántos lugares hay.

## Las correctas que se les parecen

- **1** es correcta y se parece a la 3: las dos usan la lista de la misma carpeta. Un corte daña el archivo y no rehace la lista. Una persona puede hacer las dos cosas.
- **2** es correcta: la huella sale del contenido, sea cual sea.
- **4** es correcta y se parece a la 6: las dos hablan de archivos distintos con la misma huella. Con MD5 el problema no es el largo, sino que se conoce un camino mucho más corto que probar.
- **5** es correcta y se parece a la 8: las dos sacan la lista de la carpeta. El papel se anotó antes y nadie lo edita con la cuenta. Si una plantilla cambia de verdad, habrá que anotar la huella nueva.
- **7** es correcta: SHA-256 no lleva clave. Por eso mismo, conocer la huella no prueba quién hizo el archivo.
- **9** es correcta: es la situación en la que alguien toca la lista y deja las plantillas como estaban.
