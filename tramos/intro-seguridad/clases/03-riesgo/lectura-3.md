# Una copia que sirve para volver a trabajar (7 min)

**Caso ficticio.** Una verdulería recupera la lista del lunes. Se abre bien. El martes había cambiado el precio del tomate con autorización. ¿Qué cobrarías si volvieras a poner esa copia en el mostrador?

Una copia puede abrir y estar atrasada. Antes de reemplazar algo, ubicá la última versión aprobada de **ese archivo**. Compará el hash de cierre, el registro posterior y el contenido que tenés ahora. Si el registro autoriza un cambio posterior, conservá esa versión. Si no podés identificar una referencia confiable, frená.

> **Fuente:** [Realiza copias de seguridad y recupérate de las pérdidas de información](https://securityinabox.org/es/files/backup/), Security-in-a-Box, Front Line Defenders, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Adaptación de la prueba de recuperación. El cotejo con el registro y la verdulería son propios.

## Una salida separada

Leé este ejemplo ficticio en papel. En la práctica vas a elegir los nombres reales de tu ronda sintética.

```sh
tar -tzf lunes.tar.gz
tar -xOzf lunes.tar.gz datos/tomate.csv > ensayo/lunes.csv
```

Un paquete reúne varios archivos. En el primer comando, `t` lista sus nombres. Copiá la ruta interna exacta. En el segundo, `x` extrae y la letra O mayúscula manda el contenido a la salida estándar, por donde normalmente verías el texto. En ambos, `z` indica compresión gzip y después de `f` va el nombre del paquete.

La terminal interpreta `>` y dirige esa salida a un archivo. Si ya existe, podés perder lo que había antes, incluso si te equivocaste al escribir la ruta interna. Por eso cada intento va a un **nombre nuevo** en una carpeta vacía de ensayo. Pedí un solo archivo por intento.

Comprobá que el comando terminó bien. Compará el hash del resultado con la referencia y abrí el archivo de prueba para ver si sirve. ¿Qué harías si el nombre coincide y el hash no?

> **Fuentes:** adaptación de la explicación de redirección de [Pipes and Filters](https://swcarpentry.github.io/shell-novice/04-pipefilter.html), © [The Carpentries](https://carpentries.org/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Traducción breve con órdenes propias. Para consultar las opciones: [tar(1)](https://man7.org/linux/man-pages/man1/tar.1.html), Free Software Foundation, aviso GPLv3+, solo enlace, sin reproducir el manual.

## Para llevarte

- Una lista de incidentes ayuda a estimar frecuencia. Para estimar daño, preguntá qué trabajo se detiene.
- Al perder una llave, buscá una vía completa antes de tachar cada acceso.
- Probá la copia aparte. Conservá el trabajo aprobado después del cierre.
- Elegí una medida y dejá escrito qué podría fallar aun si funciona.
