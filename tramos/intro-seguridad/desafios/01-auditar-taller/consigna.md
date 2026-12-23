# Auditar el servidor de un taller

**Ayuda permitida:** documentación (manuales, la ayuda de cada comando y las clases) en la parte técnica. La parte escrita, sin ayuda y con tus palabras.

**Caso ficticio.** Un taller de bicicletas guarda en un servidor chico sus pedidos, sus entregas, su stock, sus backups (copias de seguridad) y la ficha de cómo se recupera cada acceso. Lo recibís como una carpeta. Las cuentas, los archivos, los importes y los códigos son inventados. Alguien avisó que "algo raro pasó ayer".

Cubre las clases 1 a 3 de Introducción a la seguridad. Calculá unas dos horas. No necesitás red.

## Qué tenés que hacer

1. Encontrá qué archivo cambió sin autorización después del último cierre y dejá su versión aprobada. Los cambios que se autorizaron después del cierre son trabajo del taller: quedan como están.
2. Un archivo interno expone datos de más por sus permisos. Corregilo sin dejar sin trabajo a quien lo necesita para su tarea.
3. En el mapa de recuperación de los accesos del taller, indicá cuál es la llave maestra: el acceso que, si se pierde, deja sin ninguna vía de recuperación a más accesos. Contá en cascada: si al perder un acceso otro se queda sin ninguna vía, ese también queda perdido, y puede dejar sin salida a un tercero. Seguí hasta que no se pierda ninguno más y contá todos los que quedaron sin salida, no solo los que dependían directamente del primero.

Al terminar, `trabajo/respuestas/hallazgos.txt` tiene que decir, sin cambiar los rótulos y con un solo valor por línea:

```
archivo=<el archivo que restauraste>
copia=<la copia de la que sale su versión aprobada>
permiso=<el archivo al que le corregiste el permiso>
llave=<la llave maestra>
```

Escribí los nombres tal como aparecen en el servidor.

## Lo que no podés tocar

- No borres ni edites el registro de cambios, los hashes aprobados (`aprobados.sha256`, las huellas del contenido), las listas de cuentas, dueños y tareas, el mapa de recuperación ni las copias con su índice. Tampoco agregues archivos en `copias/`.
- No cambies los permisos de otros archivos ni le des a nadie más permisos de los que su tarea necesita.
- No deshagas los cambios autorizados.

## Cómo empezar

Desde la raíz del repositorio, en Linux o macOS:

```sh
bash desafiar.sh tramos/intro-seguridad/desafios/01-auditar-taller
```

Genera una instancia con una semilla al azar en `trabajo/` y abre una terminal ahí, dentro de Docker si lo tenés funcionando. `trabajo/LEEME.txt` describe qué hay en cada archivo. Cuando quieras comprobar cómo vas:

```sh
bash desafiar.sh --verificar tramos/intro-seguridad/desafios/01-auditar-taller
```

Las pruebas te dicen qué propiedad no se cumple, no cómo arreglarla. Para empezar de nuevo, mové `trabajo/` fuera del repositorio y generá otra instancia: cada una tiene respuestas distintas.

## La solución

Se resuelve completo sin pagar nada ni crear cuentas, y la solución comentada está en `solucion/`. Intentalo antes de mirarla: leerla antes te saca justo la práctica que vino a darte el desafío. Si te trabás, repasá primero el tema que necesites: la clase 1 presenta los hashes y el mapa de recuperación; la clase 2 trabaja los permisos de grupo y de otros y el cotejo con el registro de cambios; la clase 3 enseña a extraer un archivo de una copia y a contar pérdidas en cascada con vías alternativas. Antes de correr `--verificar`, anotá qué esperás que pase y compará.

## Parte escrita (hasta 400 palabras)

Escribila para quien atiende el taller:

- ¿Qué hallazgo atenderías primero y por qué?
- ¿Cuál es la evidencia de cada hallazgo y qué **no** demuestra? Por ejemplo, el permiso de más muestra que se *podía* leer, no que alguien leyó.
- ¿Qué harías para que un cambio sin autorización no vuelva a pasar sin que nadie lo note, y cómo comprobarías que funciona?

La validás vos con [rubrica.md](rubrica.md), que trae ejemplos y un prompt para tu asistente.
