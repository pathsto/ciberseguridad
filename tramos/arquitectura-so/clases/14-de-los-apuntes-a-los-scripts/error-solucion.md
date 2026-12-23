# Solución: la guía de los scripts

Las equivocadas son la **2**, la **5** y la **9**. Lo que habla de nginx es una deducción: no se corrió en una máquina virtual con Debian 13. Las pruebas de la 5 y la 9 son solo para la máquina virtual de la clase 13, nunca para el ensayo; al terminar, corré el 2 y el 3 con tu puerto de siempre.

## Las tres equivocadas

**2. Salir con 0 y sin errores no prueba que sea idempotente.** Idempotente habla del estado en el que queda la máquina, y el código de salida habla de los comandos. **Evidencia:** `sitio-agrega.sh`, en la lectura 2, corrió dos veces con código 0 y dejó el archivo con el bloque repetido. **Prueba mínima:** en `/tmp/ensayo`, una foto después de cada corrida y `diff` entre las dos; con `sitio-agrega.sh` muestra una diferencia de contenido, no solo de hora. **Qué hacía falta para darse cuenta:** preguntar qué mira la prueba. Esta mira si hubo quejas.

**5. «Igual» habla del archivo, no de nginx.** `2-sitio.sh` compara lo escrito y no toca el servicio. Si una corrida anterior escribió 9090 y nadie recargó, el script dice `igual` tres veces y nginx sigue en el 8080. **Evidencia:** el script no llama a `nginx`, a `systemctl` ni a `curl`. **Prueba mínima:** en la máquina virtual, correr el 2 con 9090 dos veces, sin el 3, y pedir `curl -i http://127.0.0.1:9090/lista.txt`: se espera que no conecte. **Qué hacía falta:** separar escrito de cargado, como en la clase 13.

**9. El orden importa aunque cada uno se pueda repetir.** El 3 carga lo que está escrito **en ese momento**. Si corre antes que el 2, carga el puerto viejo; después el 2 escribe el nuevo y nadie lo carga. Además, el 3 pediría la lista en el 9090 y saldría con 1. **Evidencia:** la tabla de la lectura 3, donde el 3 necesita el 2 con el mismo puerto. **Prueba mínima:** en la máquina virtual, correr `3-servicio.sh 9090` y después `2-sitio.sh / 9090`: se espera un 1 en el primero, y que el 9090 no conteste al final. **Qué hacía falta:** ver que repetir un paso y cambiarlo de lugar son cosas distintas.

## Las correctas que se les parecen

- **1** es correcta: las tres carpetas se comprueban antes del primer cambio. La salida del caso `h` de la práctica lo muestra con otra carpeta.
- **3** es correcta y se parece a la 2, pero no se apoya en la falta de errores: dice qué pasa con el estado. La carpeta queda como estaba.
- **4** es correcta: `nginx -t` corta antes de recargar, y el proceso que atiende conserva lo que tenía. Al encender la máquina, nginx leería el archivo roto.
- **6** es correcta y es la que más se confunde con la 5. Las dos hablan del puerto 9090, pero la 6 no afirma nada sobre nginx: habla del archivo, que es lo que el script escribe.
- **7** es correcta: dice qué muestra el ensayo y qué no.
- **8** es correcta: `./2-sitio.sh "" 8080` recibe dos argumentos. Por eso el script comprueba también que el primero empiece con `/`.
