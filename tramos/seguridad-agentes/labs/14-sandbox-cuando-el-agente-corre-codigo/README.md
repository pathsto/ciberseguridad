# Sandbox: cuando el agente corre código

El laboratorio de la clase 14 de Seguridad de agentes. La administración Los Ceibos, las claves y los importes son inventados. No hay ningún modelo: `generado.py` hace de código escrito por el agente. Intenta seis cosas inofensivas adentro de la carpeta `casa`, y no manda nada a internet.

Hay dos caminos. Los dos llegan a la misma entrega.

- **Con máquina virtual:** una propia, con Debian 13, Python 3 y el paquete `bubblewrap` (`sudo apt install bubblewrap python3`). Todo lo demás se hace sin `sudo`.
- **Con salidas guardadas:** Python 3.9 o posterior, en cualquier sistema. Donde la práctica dice «corré», leés el archivo de `ejemplo/` que se nombra ahí.

1. Copiá la carpeta `inicial/` a un lugar tuyo, llamala `encerrar` y trabajá ahí.
2. Escribí tu encierro en `encierro.txt`: una opción por renglón y, después de `#`, el motivo. Donde va la ruta de la carpeta `casa`, poné `$CASA`. El programa lo agrega `correr.py`.
3. `python3 correr.py encierro.txt` corre `generado.py` y `sumar.py` con tu encierro y mira desde afuera qué lograron. Solo en Linux. Vacía `casa/salida` al empezar y deja `notas.txt` como estaba. Tus variables de entorno de verdad no se las pasa a nadie.
4. `sh check.sh CARPETA` revisa tu `encierro.txt` sin ejecutar nada. Sin `sh`, por ejemplo en Windows: `py comprobar.py CARPETA`.

Qué espera el verificador:

- **`timeout` antes de `bwrap`,** con una duración de 1 a 10 segundos, y que al cortar termine también el programa de adentro.
- **De `casa`, solo `tarea` y `salida`,** con la misma ruta adentro que afuera. En la salida se escribe; en lo demás, no.
- **Del sistema, solo programas y configuración:** `/usr`, `/bin`, `/sbin`, `/lib`, `/lib64` y `/etc`. Ninguna otra carpeta del disco. Podés sumar `--tmpfs`, `--dev` y `--proc`.
- **El entorno, vacío,** con `--clearenv` o con `env -i`. Después podés poner variables que no sean claves.
- **Sin red,** y **un motivo en cada renglón.** No juzga si el motivo es bueno.

Los renglones con `aviso` no son fallas. Si usás una opción que no conoce, lo dice: puede funcionar igual. Que diga `Todo bien.` quiere decir que las opciones cumplen esta lista. No prueba que el encierro resista cualquier programa.

## Si algo falla

| Qué ves | Qué hacer |
| --- | --- |
| `bwrap: setting up uid map: Permission denied` o `loopback: Failed RTM_NEWADDR` | El sistema no deja que `bwrap` arme el encierro. Pasa en Ubuntu 24.04, donde AppArmor lo limita. **No apagues esa protección:** seguí con las salidas guardadas |
| `No permissions to create a new namespace` | Lo mismo. Es común adentro de un contenedor. Seguí con las salidas guardadas |
| `bwrap: No such file or directory` | Falta instalar el paquete `bubblewrap` |
| `execvp /usr/bin/python3: No such file or directory` | Falta un renglón de `base.txt`, o no está Python |
| `can't open file` y el nombre de un programa | `$CASA/tarea` no está adentro, o está en otra ruta |
| `Read-only file system` al dejar el total | La salida no se puede escribir. Mirá qué opción le pusiste y en qué orden |
| `correr.py necesita Linux` | Seguí con las salidas guardadas |
| `No encontré encierro.txt` | A `check.sh` se le pasa la carpeta `encerrar`, no el archivo |

## De dónde salen las salidas guardadas

Los archivos `paso-*` y `comodidad*` de `ejemplo/` son de una corrida real del 27 de diciembre de 2026: Debian 13, bubblewrap 0.12.0 y Python 3.13.5, con un usuario común. No fue en una máquina virtual. Fue en un contenedor de Debian 13, sobre un equipo con Ubuntu 24.04 y su kernel, el 7.0. Para que `bwrap` anduviera ahí hubo que darle al contenedor permisos que no trae: sin el filtro seccomp, con un perfil de AppArmor propio y sin tapar partes de `/proc`. Con los permisos de siempre, falló. La clase no se probó en una máquina virtual.

`ubuntu-24.04.txt` es del mismo día, en Ubuntu 24.04 sin contenedor y con bubblewrap 0.9.0: ahí `bwrap` no arrancó.

Mantenimiento: `sh probar.sh` prueba el verificador con encierros válidos y con otros que no cumplen, y compara lo que publica la clase con las salidas guardadas. En Linux corre además los dos pasos que no usan `bwrap`. No corre bubblewrap. Trae las respuestas: no lo uses como referencia del ejercicio.
