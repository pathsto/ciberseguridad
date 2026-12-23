# Solución: la guía para la próxima actualización

Las equivocadas son la **3**, la **6** y la **8**.

## Las tres equivocadas

**3. El número del proyecto original no decide.** Debian suele poner el arreglo en la versión que ya tenía. **Evidencia y prueba mínima:** la página de CVE-2025-32463 en el rastreador. La descripción dice «antes de la 1.9.17p1», y la tabla de arreglos dice `1.9.16p2-3`: una 1.9.16 que ya lo tiene. Con la 1.9 de la guía puede pasar lo mismo, o puede faltar de verdad: no se sabe hasta mirar la fila que corresponde. **Qué hacía falta:** comparar la versión del paquete fuente, entera, con esa fila.

**6. `apt` cambia los archivos, y un proceso que ya corría puede seguir con los anteriores.** Algunos paquetes reinician su servicio al actualizarse. La guía lo da por hecho para todos. **Evidencia y prueba mínima:** las salidas E de la práctica, donde `apt` termina bien y `/proc/PID/exe` queda con `(deleted)`. En el servidor: `sudo ls -l /proc/PID/exe` y `sudo grep '(deleted)' /proc/PID/maps` para cada servicio. **Qué hacía falta:** separar «está instalado» de «está corriendo».

**8. `(deleted)` habla de archivos reemplazados, no de arreglos.** Un servidor que no se actualiza hace un año no muestra ninguno. **Evidencia y prueba mínima:** en la parte 5, al arrancar la primera `balanza`, `exe` no dice `(deleted)`, y es la versión vieja: la nueva todavía no existía. **Qué hacía falta:** contestar aparte la segunda pregunta, con el rastreador.

## Las correctas que se les parecen

- **1** es correcta: lo mostraste con `alterado`. Lo que protege es la firma, no el espejo.
- **2** es correcta: la firma dice quién publicó la lista. El fallo que ya estaba viaja con ella.
- **4** es correcta: `dpkg --compare-versions` compara 9 y 10 como números. Se parece a la 3 porque habla de comparar; la diferencia es que acá se comparan dos números de Debian.
- **5** es correcta: el rastreador no conoce tu servidor.
- **7** es correcta y es la otra cara de la 6: uno arrancó antes de la actualización y el otro, después. Cada uno se quedó con el archivo que abrió.
- **9** es correcta: al arrancar, el proceso abre los archivos de ahora. El kernel es otra cosa: para ese sí se reinicia la máquina.

Los atajos no sirven acá: las equivocadas no son las más largas, y hay frases tajantes de los dos lados.
