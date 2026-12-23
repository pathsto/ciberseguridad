# Un renglón lo puede escribir cualquiera (8 min)

El **journal** es el registro general de un Linux con systemd: junta lo que dicen los programas, los servicios y el kernel. Se lee con `journalctl`. Un renglón se ve así:

```text
Dec 23 21:00:17 fundicion sshd-session[501]: Accepted password for maia from 127.0.0.1 port 38784 ssh2
```

Hora, equipo, programa con su número de proceso y mensaje. `sshd-session` es la parte del servidor SSH que atiende cada conexión.

Parece que el sistema afirma todo eso. No es así: el mensaje y el nombre del programa los escribió quien lo mandó. La guía de la agencia francesa de ciberseguridad (ANSSI) lo dice del servicio de registro clásico, *syslog*: cualquier servicio o componente puede pedirle que anote un mensaje, **sin autenticarse**. El journal recibe mensajes por ese mismo camino.

## Dos clases de campos

Detrás de cada renglón hay una ficha con más campos. `journalctl -o json-pretty` la muestra entera.

| Los elige quien manda el mensaje | Los agrega el journal |
| --- | --- |
| `MESSAGE`: el texto | `_PID`: el número del proceso que lo mandó |
| `SYSLOG_IDENTIFIER`: el nombre que dice tener | `_UID`: la cuenta con la que actuaba |
| `PRIORITY`: qué tan grave dice que es | `_COMM` y `_EXE`: el nombre del proceso y el archivo del programa |
| | `_AUDIT_LOGINUID` y `_AUDIT_SESSION`: el auid y el ses |

La marca es el **guion bajo** al comienzo. El manual llama a esos campos *trusted*, de confianza: los agrega el journal y el programa que escribe no los puede cambiar.

## Un caso resuelto: dos búsquedas parecidas

- `journalctl -t sshd-session` trae lo que **dice** ser de `sshd-session`. `-t` compara con `SYSLOG_IDENTIFIER`.
- `journalctl _COMM=sshd-session` trae lo que mandó un **proceso** con ese nombre.

Si las dos dan lo mismo, los nombres coinciden. Si la primera trae un renglón de más, alguien escribió con un nombre que no es el suyo. Puede ser un engaño o un programa mal configurado: el campo muestra la diferencia, no la intención.

## De confianza no quiere decir verdadero

El journal garantiza de qué proceso vino el mensaje. No comprueba lo que el mensaje cuenta. Y quien corre un programa elige cuál corre: puede copiar uno a su carpeta y llamarlo `sudo`. Entonces `_COMM` dice `sudo` con razón, porque ese es el nombre del proceso. Por eso conviene mirar varios campos juntos:

- `_EXE`, la ruta completa. `/home/maia/sudo` no es `/usr/bin/sudo`.
- `_UID` y `_AUDIT_LOGINUID`, la cuenta y la sesión.

También puede **faltar** un campo. En nuestras pruebas, los mensajes de un programa muy corto, `logger`, llegaron siempre con `_PID` y `_UID` y sin `_EXE`; en una de las dos corridas faltó también `_AUDIT_LOGINUID`. Una explicación posible es que el proceso ya había terminado cuando el journal fue a mirar. Un campo que falta no prueba nada malo: obliga a mirar los otros.

## Completalo vos

Caso ficticio, escrito para la clase. En el servidor de un club de barriletes, dos fichas recortadas:

```text
A  SYSLOG_IDENTIFIER=respaldo  _COMM=respaldo  _EXE=/usr/local/bin/respaldo  _UID=0     MESSAGE=copia terminada
B  SYSLOG_IDENTIFIER=respaldo  _COMM=python3   _EXE=/usr/bin/python3         _UID=1004  MESSAGE=copia terminada
```

El programa del club es `/usr/local/bin/respaldo` y corre como root.

- La búsqueda `journalctl -t respaldo` trae ______.
- La búsqueda `journalctl _COMM=respaldo` trae ______.
- La que no mandó el programa del club es ______, y lo muestran los campos ______.
- De la otra ficha todavía no sé si ______.

Va al chequeo.

> **Fuente:** que cualquiera puede escribir sin autenticarse, adaptado de §7.2.3 de [Configuration Recommendations of a GNU/Linux System](https://messervices.cyber.gouv.fr/documents-guides/linux_configuration-en-v2.pdf), de ANSSI, [Licencia Abierta 2.0](https://www.etalab.gouv.fr/licence-ouverte-open-licence/); cambios: traducción y resumen. Los campos y su marca, de [systemd.journal-fields(7)](https://manpages.debian.org/trixie/systemd/systemd.journal-fields.7.en.html), y las búsquedas, de [journalctl(1)](https://manpages.debian.org/trixie/systemd/journalctl.1.en.html), que solo se enlazan. El renglón es del laboratorio y el caso del club es propio.
