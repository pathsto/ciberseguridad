# Una regla dice quién, dónde, como quién y qué

## El pedido y el permiso

Caso ficticio. En Vivero Quintral, Teo carga los avisos de riego de la semana. El servicio `turnos` los muestra en una página, y lee el archivo solo al arrancar. Teo necesita dos cosas: corregir ese archivo y reiniciar ese servicio. Hoy le pide las dos a Irupé, la encargada. Alguien propone darle a Teo la contraseña de root. Con ella haría su tarea, y también cualquier otra.

`sudo` permite prestar una parte. La persona escribe `sudo` y un comando; `sudo` busca una regla que lo permita, pide la contraseña **de la persona**, no la de root, y corre el comando con otra cuenta. También deja anotado quién lo pidió. Las reglas las escribe quien administra, en `/etc/sudoers` o en archivos chicos dentro de `/etc/sudoers.d`.

## Leer una regla

Otro equipo del vivero maneja la balanza. Irupé puede reiniciar su servicio con esta regla:

```text
irupe ALL=(root) /usr/bin/systemctl restart balanza.service
```

| Parte | En el ejemplo | Qué dice |
| --- | --- | --- |
| Quién | `irupe` | La cuenta que pide. Con `%` adelante sería un grupo |
| Dónde | `ALL` | En qué equipos vale. Sirve cuando varios comparten el archivo |
| Como quién | `(root)` | Con qué cuenta corre el comando. Si falta, es root |
| Qué | `/usr/bin/systemctl restart balanza.service` | El comando, con su ruta completa, y sus argumentos |

Debian trae otra regla para el grupo `sudo`, que ya usaste para administrar tu máquina:

```text
%sudo ALL=(ALL:ALL) ALL
```

Son las mismas cuatro partes: quien esté en el grupo `sudo`, en cualquier equipo, como cualquier cuenta y cualquier grupo, cualquier comando. `ALL` no es una palabra de adorno: es el permiso entero.

## Un caso resuelto: los argumentos

¿Qué cambia si la regla de Irupé termina antes? Hay tres formas:

| La regla termina en | Qué deja pasar |
| --- | --- |
| `/usr/bin/systemctl restart balanza.service` | Ese comando con esos argumentos, y ninguno más |
| `/usr/bin/systemctl ""` | `systemctl` solo, sin ningún argumento |
| `/usr/bin/systemctl` | `systemctl` con **cualquier** argumento |

La tercera parece la más corta y prudente. Es la más ancha: permite reiniciar la balanza y también parar cualquier servicio o apagar el equipo. sudo rechaza los comandos que ninguna regla nombra. Pero si la regla nombra un comando y no dice nada de sus argumentos, los argumentos quedan abiertos.

La primera tiene un costo. `sudo` compara lo que la persona escribió con lo que dice la regla, sin saber qué significa. Para `systemctl`, `balanza` y `balanza.service` son el mismo servicio. Para esta regla no: `sudo systemctl restart balanza` se rechaza. Quien reciba el permiso tiene que saber cómo escribirlo.

La guía de la agencia francesa de ciberseguridad (ANSSI) lo pide así: los argumentos van escritos de forma estricta (R43), y la cuenta de destino es, siempre que se pueda, una sin privilegios (R40). Reiniciar un servicio del sistema pide root. Corregir un archivo de la cuenta `turnos`, no.

## Antes de instalarla

Un error de escritura en estas reglas puede dejar a alguien sin el permiso que necesita, incluso a quien administra. Por eso se revisan antes con `visudo`, que con `-c` solo comprueba y con `-f` recibe el archivo:

```text
$ sudo visudo -cf regla-balanza
regla-balanza: parsed OK
```

`parsed OK` quiere decir que está **bien escrita**. No dice si es prudente: `teo ALL=(ALL:ALL) ALL` también da `parsed OK`. Lo que la regla deja pasar se comprueba de otra manera, y es lo que sigue.

> **Fuente:** las recomendaciones R40 y R43, de §6.3.1 de [Configuration Recommendations of a GNU/Linux System](https://messervices.cyber.gouv.fr/documents-guides/linux_configuration-en-v2.pdf), de ANSSI, [Licencia Abierta 2.0](https://www.etalab.gouv.fr/licence-ouverte-open-licence/); cambios: traducción y resumen. Para qué sirve sudo y la carpeta `/etc/sudoers.d`, de §8.9.4 de [El manual del Administrador de Debian](https://debian-handbook.info/browse/es-ES/stable/sect.config-misc.html), de Raphaël Hertzog y Roland Mas, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/deed.es); cambios: resumen. Las partes de una regla y los argumentos, de [sudoers(5)](https://manpages.debian.org/trixie/sudo/sudoers.5.en.html), y `visudo`, de [visudo(8)](https://manpages.debian.org/trixie/sudo/visudo.8.en.html), que solo se enlazan. El caso es propio.
