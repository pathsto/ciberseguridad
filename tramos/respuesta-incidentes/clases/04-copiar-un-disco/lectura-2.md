# Solo lectura no siempre es solo lectura (8 min)

Ya tenés la copia. Para ver sus archivos hay que **montarla**: decirle a Linux que muestre lo que tiene adentro como una carpeta. Ahí aparece una trampa.

## Lo que quedó a medio hacer

**ext4** es un sistema de archivos: la manera en que muchos Linux, entre ellos Debian, ordenan un disco. Antes de cambiar nombres, tamaños o carpetas, ext4 anota el cambio en una zona aparte del mismo disco, que se llama ***journal***. Después lo pasa a su lugar.

No es el registro del sistema, que en Debian también se llama *journal*. Son dos cosas distintas con el mismo nombre.

Si se corta la corriente en el medio, el cambio queda anotado y sin pasar. La próxima vez que alguien monta ese disco, ext4 lo completa. Eso evita que el disco quede con datos a medias. Para quien junta evidencia es un problema: **completar es escribir**.

## Dos cerraduras

Hay dos lugares donde se puede decir «no escribas»:

1. **La opción `ro` de `mount`**, de *read-only*, solo lectura. Impide que vos y tus programas cambien archivos. No le impide a ext4 completar lo pendiente.
2. **El dispositivo.** Es lo que Linux usa para leer y escribir un disco. Si es de solo lectura, no escribe nadie, tampoco ext4.

Una imagen es un archivo, así que hace falta algo que la muestre como si fuera un disco. Eso es un **dispositivo loop**, con un nombre como `/dev/loop0`. Lo prepara el comando `losetup`, y con `-r` lo prepara de solo lectura.

El manual de `mount` lo avisa en la opción `-r`: según el sistema de archivos y su estado, el sistema puede escribir igual, y nombra a ext3 y ext4.

## Cuando no puede completar

¿Qué hace ext4 si hay cambios pendientes y el dispositivo es de solo lectura? En Linux 6.12, el de Debian 13, **se niega a montar.** No puede completar, y sin completar los datos pueden no cerrar entre sí.

Para montar igual está la opción `noload`: «no leas el journal». Va siempre junto con `ro`, porque con cambios pendientes ext4 no acepta `noload` si se monta para escribir.

`noload` tiene un costo. Ves el disco **sin** el último cambio: puede faltar un archivo o verse algo incompleto. No es un error de la copia. Es lo que había en su lugar cuando se cortó la corriente, y se anota.

## Un caso resuelto

**Caso ficticio.** Una mutual tiene la imagen de un equipo que se apagó en orden, **sin** nada pendiente. Bruno la monta con `ro`, sobre un dispositivo que permite escribir. El hash no cambia, y anota: «con `ro` no se escribe».

Una semana después hace lo mismo con la imagen de otro equipo, al que se le cortó la corriente. El hash cambia. ¿Qué falló? Su conclusión. La primera vez no había nada que completar: `ro` no fue lo que protegió la imagen.

Con el dispositivo en solo lectura, no habría hecho falta saber si había algo pendiente.

## Para completar

| Cómo se monta una imagen con cambios pendientes | ¿Escribe? | Por qué |
| --- | --- | --- |
| Con `ro`, y el dispositivo permite escribir | Sí | ext4 completa lo pendiente |
| Con `ro`, y el dispositivo es de solo lectura | No | … |

Completá el último motivo en tu hoja, y agregá qué vas a ver en la pantalla. La respuesta está al final de la solución de la práctica.

> **Fuente:** todo **solo enlace**, con palabras nuestras. Que ext4 completa el journal también con `ro`, que `ro,noload` lo evita y qué riesgo tiene, de la [guía de ext4](https://docs.kernel.org/admin-guide/ext4.html) del kernel de Linux; el aviso de `-r`, de [mount(8)](https://manpages.debian.org/trixie/mount/mount.8.en.html); `-r` en el dispositivo, de [losetup(8)](https://manpages.debian.org/trixie/mount/losetup.8.en.html); que se niega a montar si no puede completar, y que `noload` pide `ro`, del [código de ext4](https://github.com/torvalds/linux/blob/v6.12/fs/ext4/super.c) en Linux 6.12, la versión de Debian 13. Las dos cerraduras y la mutual son propias.
