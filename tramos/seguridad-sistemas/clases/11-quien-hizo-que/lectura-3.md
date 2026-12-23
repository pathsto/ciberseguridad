# Qué no demuestra un registro (9 min)

Un registro sirve cuando se dice hasta dónde llega. Para cada renglón conviene escribir dos frases: qué muestra y qué no.

## Abrir no es cambiar

La regla de la fundición pide que se anoten las escrituras (`perm=wa`: *write*, escribir, y *attribute*, cambiar permisos o dueño). El manual aclara cómo lo hace: anotar cada escritura llenaría el registro, así que mira **con qué permiso se abrió** el archivo.

En la corrida de prueba, maia corrió dos veces `sudo tee -a` sobre la planilla. La primera le mandó un renglón. La segunda, nada:

```text
...:47) : syscall=openat success=yes a2=O_WRONLY|O_CREAT|O_APPEND auid=maia uid=root ses=1 comm=tee
...:60) : syscall=openat success=yes a2=O_WRONLY|O_CREAT|O_APPEND auid=maia uid=root ses=1 comm=tee
```

Los dos eventos dicen lo mismo, y uno solo cambió el contenido. Para distinguirlos hace falta otra fuente. `stat` muestra la última modificación del archivo: coincidía con el 47 y era anterior al 60. Tampoco es una prueba perfecta: guarda solo la última, y root puede ponerle otra fecha.

La hora del evento es la de la apertura. Un programa puede dejar el archivo abierto y escribir más tarde: acá `tee` terminó enseguida.

El evento tampoco dice **qué** se escribió. Para eso hacen falta el archivo de antes y el de después.

## El silencio

Que una búsqueda no traiga nada puede querer decir cuatro cosas: no pasó, nadie lo vigilaba, el registro ya no lo guarda o se buscó mal. Para poder decir «no pasó» hay que mostrar que la regla estaba puesta en ese momento y que el registro llega hasta ahí. Una regla agregada con `auditctl` se pierde al reiniciar.

## Las horas

Dentro de un equipo, el orden sale de un solo reloj. Entre dos equipos, no. La guía del NIST sobre registros da un ejemplo: las marcas dicen que A pasó 45 segundos antes que B, cuando en realidad pasó dos minutos después. Sin saber cuánto difieren los relojes, el orden entre equipos no está probado.

## Si quien actuó tenía root

Con root se pueden borrar los registros de esa máquina, cambiarlos o parar el programa que los escribe. Una **copia en otro equipo**, mandada en el momento, cambia una parte:

- **Lo que ya salió** queda fuera del alcance de quien tiene root acá, si ese permiso no le sirve también para entrar allá.
- **Lo que sale después** lo manda una máquina que esa persona controla. Puede dejar de salir, o salir inventado.

La copia protege lo que ya recibió. No vuelve verdadero lo que recibe.

Hay un límite más. Una regla de `sudo` que solo permite agregar renglones a una planilla no da un root completo. Antes de descartar un registro, mirá qué permitía la regla.

## Los registros también exponen

El NIST y OWASP, una organización que publica guías de seguridad, avisan que un registro puede juntar datos personales y hasta contraseñas. Cuando alguien escribe su contraseña en el lugar del nombre, por ejemplo, el intento fallido puede guardarla. Por eso se limita quién los lee, y se publica lo mínimo.

## Las mismas preguntas, en Windows

Windows guarda los ingresos en su registro de seguridad: el evento **4624** es un ingreso correcto y el **4625**, uno fallido. Cambian los nombres, no las preguntas:

| Pregunta | En el laboratorio | En Windows |
| --- | --- | --- |
| ¿Qué cuenta entró? | `auid` | *New Logon* |
| ¿Qué cuenta se intentó? | `acct` | *Account For Which Logon Failed* |
| ¿Qué une los hechos de una sesión? | `ses` | *Logon ID* |
| ¿Quién anotó el aviso? | `exe` | *Subject* |

El error más común es leer *Subject* como la persona que entró. Es la cuenta que informó el ingreso, muchas veces el propio sistema.

## Decidilo vos

En un equipo, `ausearch -k contratos` no trae nada de ayer. La regla se agregó hoy a las 9. Alguien concluye: «ayer nadie abrió los contratos». En papel: ¿qué se puede afirmar, y qué otra fuente mirarías?

## Para llevarte

- El auid dice con qué cuenta empezó la sesión y sigue ahí después de `sudo`. Dice la cuenta, no la persona.
- En el journal, los campos con guion bajo los agrega el sistema. El mensaje y el nombre los elige quien escribe.
- Un evento de escritura muestra que se abrió el archivo para escribir. No muestra qué cambió, ni si cambió.
- Una copia afuera conserva lo que ya llegó, no la verdad de lo que llega después.

> **Fuente:** los relojes y las contraseñas en los registros, adaptados de §§2.3.1 y 2.3.2 de [SP 800-92](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-92.pdf), del NIST, dominio público; qué no guardar y cómo protegerlo, de [Logging Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html), de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: traducción y resumen. Solo se enlazan [auditctl(8)](https://manpages.debian.org/trixie/auditd/auditctl.8.en.html), para `perm`, y las páginas de Microsoft sobre los eventos [4624](https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-4624) y [4625](https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-4625). El razonamiento sobre la copia es propio.
