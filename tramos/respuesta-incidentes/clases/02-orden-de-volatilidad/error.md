# El informe para Marta

Caso ficticio. Marta le pide a un asistente un informe de la corrida de ejemplo. El informe está escrito para esta clase. Es ordenado y suena seguro. **Tres de las nueve afirmaciones están equivocadas:** los archivos las contradicen, o no alcanzan para decirlas.

Todos usan la corrida de ejemplo, también quienes trabajaron con su máquina virtual. Está en la carpeta `ejemplo/` del laboratorio: `antes/`, `despues/` y `agregado.txt`. Las horas están en UTC.

Para cada afirmación que marques, escribí **la evidencia que la refuta**, con su archivo y su renglón, y **la prueba mínima** que lo muestra: qué mirarías y qué esperás ver. Para las otras, escribí qué las sostiene.

> **Informe sobre la computadora de prueba**
>
> 1. Antes de cerrar el equipo se usaron seis comandos, y los seis terminaron sin error.
> 2. La conexión de `copia-sleep` iba a otro equipo: se ven dos puertos distintos.
> 3. El programa se pudo leer aunque su archivo ya estaba borrado, porque el proceso 5 lo seguía usando.
> 4. Lo que ese proceso tenía en la memoria no está entre lo guardado: del programa solo tenemos el hash de su archivo.
> 5. El intruso leyó la nota de `/tmp` a las 03:07:44, como muestra su fecha de acceso.
> 6. Después de volver a abrir el equipo, la nota no estaba, y el comando que la buscó pudo mirar.
> 7. El hash de `nota.txt` coincide con el de `recoleccion.csv`: esa copia tiene el mismo contenido que cuando se anotó.
> 8. El programa no hace lo mismo que `sleep`, porque su hash no es el de `/usr/bin/sleep`.
> 9. El mensaje del registro se siguió viendo al final, con la misma hora y la misma marca que al principio.

Con este informe, Marta va a decidir si la computadora vuelve a usarse.
