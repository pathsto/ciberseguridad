# Una cuenta propia y un solo permiso

## Lo que hace y lo que podría hacer

La unidad de `turnos` no dice `User=`. Entonces corre como **root**. El programa lee una planilla y anota cada consulta, nada más. Pero los permisos son del proceso, no de la intención: si una falla del programa deja que alguien elija qué archivo abrir, ese alguien elige con los permisos de root.

Antes de limitarlo se escribe qué necesita, mirando el programa:

| Qué necesita `turnos` | Para qué |
| --- | --- |
| Leer `/srv/vivero-quintral/planillas` | La planilla de la semana |
| Escribir en `/var/lib/turnos` | Anotar cada consulta |
| Abrir el puerto 80 | Que la dirección no lleve un número al final |

Todo lo que no está en la tabla sobra.

## La cuenta

`User=turnos` hace que el programa corra con esa cuenta, que hay que crear antes. Es una cuenta de sistema, sin carpeta personal y sin terminal, porque nadie va a entrar con ella. Desde ahí valen los permisos de siempre: `turnos` no puede leer `/etc/shadow` ni escribir en `/etc`.

Tiene que ser **propia**. Si dos servicios comparten una cuenta, por ejemplo `nobody`, lo que uno puede leer o escribir por ser esa cuenta lo puede también el otro. ANSSI lo pide en R35: una cuenta por servicio, dedicada solo a él.

systemd también puede crearla por su cuenta. Con `DynamicUser=yes` la inventa al arrancar el servicio y la libera al pararlo. Va bien cuando el servicio guarda todo en la carpeta que systemd le da. Además activa de una vez varias de las restricciones de esta clase. Acá usás una cuenta fija, para ver qué hace cada una por separado.

## Lo que deja de andar

Con la cuenta nueva, `turnos` pierde dos cosas que sí necesita.

**La carpeta.** `/var/lib/turnos` es de root. `StateDirectory=turnos` la crea si falta y se la entrega a la cuenta del servicio, con lo que haya adentro.

**El puerto.** En Linux, abrir un puerto menor que 1024 pide un permiso especial. root lo tiene porque tiene todos. Ese poder está dividido en partes, las **capabilities**, y cada una se puede dar sola. La de los puertos bajos es `CAP_NET_BIND_SERVICE`. Hay dos directivas que la nombran y hacen cosas distintas:

| Directiva | Qué hace | Qué no hace |
| --- | --- | --- |
| `AmbientCapabilities=` | Le **da** esa capability a un proceso que no es root | No limita nada |
| `CapabilityBoundingSet=` | Pone un **techo**: fuera de la lista, el servicio no puede tener ninguna | No da nada |

El error común es escribir solo la segunda, porque nombra la capability que hace falta. Con eso, el servicio sigue sin poder abrir el puerto: un techo no es un permiso.

Si el programa usara el 8080, no haría falta ninguna.

## Que no vuelva a subir

Queda un camino. Algunos programas, como `su`, tienen el bit **setuid**: arrancan con los permisos de su dueño, que es root, los corra quien los corra. Un proceso de `turnos` puede arrancar uno. `NoNewPrivileges=yes` lo corta: ni el proceso ni los que él arranque ganan permisos nuevos al ejecutar otro programa.

## Hasta acá

```ini
[Service]
User=turnos
AmbientCapabilities=CAP_NET_BIND_SERVICE
StateDirectory=turnos
CapabilityBoundingSet=CAP_NET_BIND_SERVICE
NoNewPrivileges=yes
ExecStart=/usr/bin/python3 /opt/vivero-quintral/turnos.py
```

**Completá vos.** Caso ficticio. En un acuario, un servicio lee `/srv/acuario/sensores` y muestra la temperatura en el puerto 8443. No guarda nada. Alguien copia las líneas de arriba y cambia los nombres. Dos están de más y se pueden borrar: ______ y ______. La razón de cada una es ______. Y `CapabilityBoundingSet=` puede quedar ______.

> **Fuente:** R35, de §6.2 de [Configuration Recommendations of a GNU/Linux System](https://messervices.cyber.gouv.fr/documents-guides/linux_configuration-en-v2.pdf), de ANSSI, [Licencia Abierta 2.0](https://www.etalab.gouv.fr/licence-ouverte-open-licence/); cambios: traducción y resumen. `DynamicUser`, `StateDirectory`, `AmbientCapabilities`, `CapabilityBoundingSet` y `NoNewPrivileges`, de [systemd.exec(5)](https://manpages.debian.org/trixie/systemd/systemd.exec.5.en.html); qué permite `CAP_NET_BIND_SERVICE`, de [capabilities(7)](https://man7.org/linux/man-pages/man7/capabilities.7.html). Las páginas de manual solo se enlazan. Los casos y las tablas son propios.
