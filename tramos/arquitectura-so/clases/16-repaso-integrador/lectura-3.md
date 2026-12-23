# Lo que mostrás y lo que sacás antes

## Qué se publica

El proyecto del tramo es tu servidor: los scripts que lo montan, la hoja con el orden y un **informe de verificación** que dice qué evidencia hay de cada resultado. Va a un repositorio, una carpeta con historia que otras personas pueden leer. Lo validás vos, con el prompt o la lista corta de [`validar-proyecto.md`](https://github.com/pathsto/ciberseguridad/blob/main/tramos/arquitectura-so/evaluacion/validar-proyecto.md): nadie más tiene que aprobarlo.

Quien lo lea no estuvo en tu máquina. Tampoco tu asistente, si validás con él. Solo puede creer lo que puede comprobar. Por eso, cada fila del informe tiene cuatro datos:

| Resultado | Evidencia | Cómo se obtuvo | Qué no muestra |
| --- | --- | --- | --- |
| El 2 se puede correr dos veces | La segunda dice `igual` tres veces; las dos fotos coinciden | En una carpeta, Bash 5.2 | Que nginx entienda el archivo |
| El servidor entrega la lista | — | **Falta correrlo** en Debian 13 | — |

(Filas de ejemplo.) La segunda fila no baja el valor del informe: lo sube. Dice dónde termina lo que sabés.

## Qué no se publica

Montar un servidor deja datos tuyos en lugares que no esperás:

| Qué | Dónde aparece | Qué va en su lugar |
| --- | --- | --- |
| Claves, contraseñas, tokens | Archivos de configuración, notas, historial de la terminal | Nada. Un texto como `CLAVE_AQUI` |
| Direcciones de red | Salidas de `ip` y `ss`, configuración | `192.0.2.10`: ese bloque está reservado para documentación |
| Nombre del equipo, tu cuenta, `/home/…` | El principio de cada línea de la terminal, los logs, los scripts | `servidor`, `usuaria` |
| Nombres y correos de personas | Listas de prueba, `ls -l`, la firma de cada versión en git | Nombres inventados, `persona@example.org` |
| Las cinco fotos completas | `/etc`, paquetes con su versión, cuentas | Solo las líneas que prueban algo |
| Capturas de pantalla | La barra de tareas, otras ventanas | El texto de la salida, copiado y recortado |

`127.0.0.1` y `0.0.0.0` se pueden dejar: no son la dirección de nadie en particular. Al recortar una salida, avisá que está recortada. Al reemplazar un dato, también: si no, quien lee ve una salida que no existe.

## Borrar no es sacar

Un repositorio de git guarda **todas las versiones**. Si subiste una clave el lunes y la borraste el martes, el archivo de hoy está limpio y el del lunes sigue a la vista de quien mire la historia. También puede estar en las copias que hicieron otras personas.

Por eso el orden, si una clave llegó a publicarse, es:

1. **Anularla o cambiarla.** Desde ese momento, la que se ve no abre nada.
2. Después, decidir si vale la pena limpiar la historia.

Para el proyecto hay una salida más simple: no publiques la carpeta en la que trabajaste. **Creá una nueva, vacía, y copiá solo los archivos que elegiste**, uno por uno. Es más fácil revisar una lista corta de lo que entra que acordarse de todo lo que tendría que salir.

Antes de publicarla, buscá tus datos con un script como el de la práctica. Con un límite: encuentra los patrones que le diste. «No encontré nada» no es «no hay nada». La última revisión la hacés vos, leyendo cada archivo.

## Para decidir sin ayuda

Caso ficticio. Ramiro va a publicar su servidor. Preparó tres versiones de la misma evidencia:

1. Una captura de pantalla completa de la terminal, con la fecha y su nombre de usuario, «para que se vea que es de verdad».
2. El comando y su salida como texto, con la dirección cambiada por `192.0.2.10`, una nota que dice qué cambió y qué recortó, y «corrido en Debian 13».
3. La frase «Probado, anda perfecto en mi máquina».

Antes del chequeo, decidí cuál le sirve a quien quiera comprobarlo y qué le falta a cada una de las otras dos.

## Para llevarte

- Un síntoma puede ser de varias unidades. Primero quién lo dice y qué quiso hacer; después, la prueba que separa dos causas.
- Se cambia una cosa por vez, con una predicción escrita que se pueda equivocar. Reiniciar no explica nada.
- Una observación vale para el momento en que se hizo.
- Se publica una lista corta de archivos elegidos, en una carpeta nueva. Una clave publicada se anula primero.

> **Fuente:** que una clave publicada se anula o se cambia antes de limpiar la historia, y dónde puede seguir, de [Removing sensitive data from a repository](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository), de la documentación de GitHub; `192.0.2.0/24`, reservado para documentación, de [RFC 5737](https://www.rfc-editor.org/rfc/rfc5737.html), y `example.org`, de [RFC 2606](https://www.rfc-editor.org/rfc/rfc2606.html). Se enlazan. Qué lleva el proyecto, del plan del tramo. Las tablas y el caso son propios.
