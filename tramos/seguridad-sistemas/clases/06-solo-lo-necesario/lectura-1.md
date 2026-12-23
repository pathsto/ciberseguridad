# ¿Hace falta este servicio?

## Lo que nadie apagó

Caso ficticio. Vivero Quintral tiene un equipo con Debian 13. Irupé, la encargada, abre ahí una página con los turnos de riego. En el mismo equipo corre un programa que mandaba etiquetas a una impresora. La impresora se devolvió en agosto. El programa sigue encendido, porque nadie se acordaba de que estaba.

Un **servicio** es un programa que corre de fondo, sin terminal. En Debian los arranca y los para systemd, que lee en un archivo de texto, la **unidad** (*unit file*), qué programa correr y cómo. Un servicio encendido es código en marcha, con los permisos de alguna cuenta y a veces con un puerto que acepta conexiones. Si ese código tiene una falla, sirve igual para entrar aunque el servicio ya no le sirva a nadie.

Por eso la primera pregunta no es cómo protegerlo, sino si hace falta. La guía de la agencia francesa de ciberseguridad (ANSSI) lo pide así en R62: desinstalar los servicios que nadie puede justificar o, si no se puede, desactivarlos.

## Tres miradas

Cada comando contesta una pregunta y calla las otras:

| Pregunta | Comando | Qué no dice |
| --- | --- | --- |
| Qué corre ahora | `systemctl list-units --type=service --state=running` | Si va a volver después de reiniciar |
| Qué arranca con el equipo | `systemctl list-unit-files --type=service --state=enabled` | Si está corriendo, y lo que arranca porque lo pide otra unidad |
| Quién acepta conexiones TCP | `sudo ss -ltnp` | Si alguien las usa |

En `ss`, `-l` deja los puertos que esperan conexiones, `-t` los TCP, `-n` muestra números y `-p`, el programa. Con un nombre a la vista, `systemctl cat nombre` muestra su unidad:

```ini
[Unit]
Description=Etiquetas de Vivero Quintral

[Service]
User=nobody
ExecStart=/usr/bin/python3 /opt/vivero-quintral/etiquetas.py

[Install]
WantedBy=multi-user.target
```

`Description` es una frase para las personas. `User` dice con qué cuenta corre. `ExecStart`, qué programa. `WantedBy=multi-user.target` quiere decir que, si está habilitado, arranca con el equipo.

## Un caso resuelto: el tablero

Caso ficticio. En otro equipo del vivero, el de la balanza, aparece `tablero.service`. Nadie de los presentes sabe qué es. Se resuelve en orden:

1. **Qué es.** `systemctl cat tablero` muestra un programa propio que publica las ventas del día en el puerto 8088.
2. **Quién responde.** Rocío, que lleva las ventas, contesta que lo reemplazó una planilla en marzo.
3. **Qué lo usa.** `journalctl -u tablero` muestra el registro del servicio: el último pedido es de marzo. `systemctl list-dependencies --reverse tablero` muestra qué otras unidades lo piden: ninguna, salvo el arranque del equipo.
4. **Apagarlo.** `sudo systemctl disable --now tablero`.
5. **Comprobarlo.** `systemctl is-active tablero` dice `inactive`, `systemctl is-enabled tablero` dice `disabled`, y el 8088 ya no figura en `ss`.
6. **Anotarlo**, con la vuelta atrás: `sudo systemctl enable --now tablero`. Si en unas semanas nadie lo reclama, se desinstala.

El paso 3 no alcanza solo. Un registro sin pedidos muestra que el programa no anotó ninguno: puede que no los anote, o que alguien lo use una vez por año. Por eso va junto al paso 2.

## Dos cosas distintas: parar y desactivar

- `stop` lo para ahora. Si estaba habilitado, vuelve en el próximo encendido.
- `disable` lo saca del arranque. Si está corriendo, sigue.
- `disable --now` hace las dos.

Un servicio desactivado todavía puede arrancar si se lo pide una persona u otra unidad, como un temporizador (*timer*), que arranca un servicio a una hora fija o cada cierto tiempo. `systemctl mask` lo impide también en esos casos, hasta que se deshace con `unmask`. Sirve sobre todo con unidades que trae un paquete.

`turnos`, en cambio, hace falta todos los días. Ahí empieza la segunda pregunta: cuánto le dejamos hacer.

> **Fuente:** R62, del capítulo 7 de [Configuration Recommendations of a GNU/Linux System](https://messervices.cyber.gouv.fr/documents-guides/linux_configuration-en-v2.pdf), de ANSSI, [Licencia Abierta 2.0](https://www.etalab.gouv.fr/licence-ouverte-open-licence/); cambios: traducción y resumen. Qué es una unidad y cómo se maneja, de §9.1.1 de [El manual del Administrador de Debian](https://debian-handbook.info/browse/es-ES/stable/unix-services.html), de Raphaël Hertzog y Roland Mas, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/deed.es); cambios: resumen y ejemplos propios. `stop`, `disable`, `mask` y `list-dependencies`, de [systemctl(1)](https://manpages.debian.org/trixie/systemd/systemctl.1.en.html), que solo se enlaza. Los casos son propios.
