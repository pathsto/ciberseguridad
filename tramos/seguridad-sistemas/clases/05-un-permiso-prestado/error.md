# La guía de permisos del vivero

Caso ficticio. Irupé le pidió a un asistente una guía para dar permisos con sudo en los equipos del vivero, todos con Debian 13 y con la configuración de sudo que trae el sistema. El texto está escrito para esta clase. Es ordenado y suena seguro. **Tres de las nueve afirmaciones están equivocadas.**

Para cada afirmación, decidí si es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: qué correrías y qué esperás ver. Para las correctas, escribí qué las sostiene. No hace falta correr nada: alcanza con escribir la prueba.

> **Permisos con sudo**
>
> 1. Con la regla de Teo, sudo le pide su propia contraseña: no hay que darle la de root.
> 2. Una regla que nombra un programa sin argumentos deja correrlo solo así, sin argumentos.
> 3. Si la regla termina en `""`, el programa se puede correr, pero sin agregarle nada.
> 4. `visudo -c` puede contestar `parsed OK` sobre una regla que entrega el equipo entero.
> 5. Con `sudoedit`, el editor corre con la cuenta de la persona y trabaja sobre una copia.
> 6. Un script que Teo corre como root no debería estar en una carpeta donde Teo escribe.
> 7. Si Teo está en el grupo `sudo` y se le agrega una regla exacta, queda limitado a ella.
> 8. Al borrar las reglas de una persona, también deja de poder usar los programas setuid.
> 9. Que un programa setuid venga de un paquete de Debian no dice si hace falta en este equipo.

Quien administre los equipos va a seguir la guía al pie de la letra: lo que no corrijas, lo va a hacer.
