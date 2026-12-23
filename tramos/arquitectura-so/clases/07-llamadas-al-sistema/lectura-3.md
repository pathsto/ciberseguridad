# Una traza para encontrar la falla

En la práctica vas a usar `strace` para entender qué hace un programa. Este bloque te da cuatro opciones que vas a necesitar, lo que `strace` no puede ver y un caso para decidir vos.

## Cuatro opciones de `strace`

| Opción | Qué hace |
| --- | --- |
| `-e trace=openat,read,write,close` | Muestra solo esas llamadas. Sin la opción, las muestra todas |
| `-o traza.txt` | Guarda la traza en un archivo en lugar de mezclarla con la salida del programa |
| `-f` | Sigue también a los procesos hijos; cada línea de un hijo empieza con `[pid N]` |
| `-T` | Muestra entre `< >` cuánto tiempo estuvo el proceso dentro de cada llamada |

## Lo que `strace` no ve

`strace` mira un solo borde: el de las llamadas al sistema. Lo que pasa adentro del programa, como sus funciones, sus variables o sus decisiones, no aparece en la traza. Tampoco aparecen algunas llamadas que Linux deja hacer sin entrar al kernel, a través de un pedazo de código que el kernel pone en cada proceso, el **vDSO**: por ejemplo, las que consultan la hora. Una traza dice qué le pidió el programa al kernel y qué le contestó; para saber qué hizo el programa con esa respuesta hay que mirar lo que hizo después.

## Un caso para decidir

Caso ficticio. Sofía atiende un consultorio que usa `agenda`, un programa para dar turnos. Escribió su configuración en su carpeta personal: el consultorio abre a las 9 y cada turno dura 20 minutos. Pero `agenda` sigue arrancando a las 8, con turnos de 30. Quien mantiene la computadora corre el programa con `strace`:

```text
$ strace -e trace=openat,read,write,close ./agenda
openat(AT_FDCWD, "/etc/ld.so.cache", O_RDONLY|O_CLOEXEC) = 3
close(3)                                = 0
openat(AT_FDCWD, "/lib/x86_64-linux-gnu/libc.so.6", O_RDONLY|O_CLOEXEC) = 3
read(3, "\177ELF\2\1\1\3\0\0\0\0\0\0\0\0\3\0>\0\1\0\0\0"..., 832) = 832
close(3)                                = 0
openat(AT_FDCWD, "/home/sofia/.agenda.conf", O_RDONLY) = -1 ENOENT (No such file or directory)
openat(AT_FDCWD, "/etc/agenda.conf", O_RDONLY) = 3
read(3, "inicio=08:00\nturno=30\n", 4096) = 22
read(3, "", 4096)                       = 0
close(3)                                = 0
openat(AT_FDCWD, "/var/log/agenda.log", O_WRONLY|O_CREAT|O_APPEND, 0644) = -1 EACCES (Permission denied)
openat(AT_FDCWD, "turnos.txt", O_RDONLY) = 3
read(3, "lunes 08:00 Perez\nlunes 08:30 Gomez\n", 4096) = 36
read(3, "", 4096)                       = 0
close(3)                                = 0
```

En papel, sin seguir leyendo, anotá:

- qué línea explica que `agenda` arranque a las 8 con turnos de 30, y de qué archivo salen esos valores;
- qué dice la línea con `EACCES`, qué no pudo hacer `agenda` y si eso tiene que ver con la queja de Sofía;
- qué arreglarías y qué tendrías que mirar antes de tocar nada;
- qué no puede probar esta traza, aunque la leas entera.

Decidilo solo, sin ayuda: el chequeo pregunta por estos puntos.

## Para llevarte

- Un programa en modo usuario no puede hacer entrada y salida por su cuenta: se la pide al kernel con una llamada al sistema, que pasa la CPU a modo kernel y salta a un lugar que el kernel fijó al arrancar. Windows separa los mismos dos modos.
- Casi siempre la llamada pasa por una función de la biblioteca de C, que puede tener otro nombre (`open` termina en `openat`) o hacer mucho trabajo antes (`printf` termina en `write`).
- En una traza, cada línea dice qué se pidió y qué devolvió el kernel: un descriptor (el libre más bajo), una cantidad de bytes (0 al final del archivo) o -1 con el nombre del error.
- `strace` muestra el borde entre el programa y el kernel, no lo que el programa hace adentro ni las llamadas que resuelve el vDSO.

> **Fuente:** las opciones `-e trace`, `-o`, `-f` y `-T` se resumieron de [strace(1)](https://man7.org/linux/man-pages/man1/strace.1.html), sección «Options», y que las llamadas del vDSO no aparecen en una traza, de [vdso(7)](https://man7.org/linux/man-pages/man7/vdso.7.html), secciones «Description» y «strace(1), seccomp(2), and the vDSO»; las dos solo se enlazan y se resumen con palabras propias. El caso de Sofía y su traza son propios.
