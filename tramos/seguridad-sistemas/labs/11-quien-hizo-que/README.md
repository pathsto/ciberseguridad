# Quién hizo qué: los registros del sistema

Caso ficticio. Una fundición de campanas anota en una planilla qué fundió. El laboratorio arma el caso en una máquina virtual tuya, junta los registros de lo que hacés y compara tu línea de tiempo con ellos.

Necesitás una máquina virtual **tuya** con Debian 13, una cuenta que use `sudo`, y los paquetes `auditd`, `openssh-server`, `sudo`, `python3` y `wget`. **No lo corras en un equipo del trabajo ni en uno que use otra persona**: crea cuentas y una regla de sudo, y junta registros. Sin máquina virtual, la carpeta `muestra/` trae los de una corrida real, y alcanza con Bash y Python 3 en Linux, macOS o WSL.

## Los archivos

| Archivo | Qué hace |
| --- | --- |
| `caso.sh` | Crea y borra el caso. Leelo antes de correrlo. |
| `preparar.sh` | Crea `trabajo/`, con `linea.txt` para completar. Con `muestra`, copia además los registros guardados. |
| `recolectar.sh` | Copia en `trabajo/` los registros de este arranque y la última modificación de la planilla. |
| `check.sh` | Compara `trabajo/linea.txt` con esos registros. Solo lee. |
| `revisar.py` | El programa que usa `check.sh`. |
| `muestra/` | Los registros de una corrida en Debian 13. |

`evidencia.sh`, `maquina.sh`, `teclado.py`, `Dockerfile` y `probar.sh` son para quien mantiene la clase y tienen las respuestas: no los abras antes de terminar.

## Los pasos

| Comando | Qué cambia en tu máquina |
| --- | --- |
| `bash preparar.sh` | Crea `trabajo/`. |
| `sudo bash caso.sh crear` | Crea las cuentas `maia` y `bruno`, `/srv/fundicion`, la regla `/etc/sudoers.d/fundicion` y una nota en `/var/lib`. |
| `sudo bash recolectar.sh` | Escribe tres archivos en `trabajo/`. No cambia los registros originales. |
| `bash check.sh` | Nada. |
| `sudo bash caso.sh borrar` | Borra las dos cuentas con sus carpetas, la planilla, la regla de sudo y la de auditoría. Los registros quedan. |

`caso.sh` no toca una cuenta ni un archivo que ya existían: si encuentra un nombre repetido, se detiene.

`maia` puede entrar por SSH con una contraseña al azar mientras el caso esté armado. Si tu máquina virtual se ve desde otros equipos, borrá el caso al terminar.

## Qué dice el verificador

Cada renglón de `linea.txt` sale como `bien` o `revisar`, con algo para mirar. Si un hecho quedó en varios registros, vale cualquiera. Para saber cuál de los eventos cambió la planilla usa la hora de la última modificación. Comprueba que tus citas correspondan a los hechos; no lee tu columna de lo que no demuestran.

`trabajo/` guarda registros de tu máquina, también de tu propia cuenta: no los publiques.

## Si algo falla

- **«ya existe una cuenta»:** tu máquina tiene una con el mismo nombre. Usá otra máquina virtual: no la borres.
- **`ssh` contesta `Connection refused`:** el servidor no está andando. Mirá `systemctl status ssh` y arrancalo con `sudo systemctl start ssh`.
- **`Permission denied (publickey)` sin pedir contraseña:** tu servidor SSH no acepta contraseñas. Es una buena configuración y no conviene cambiarla: seguí con los registros guardados, o usá una máquina virtual recién instalada.
- **`auditctl` contesta `Operation not permitted`:** te faltó `sudo`, o estás en un contenedor. auditd necesita su propio kernel: usá una máquina virtual.
- **`ausearch -k aleaciones` contesta `<no matches>`:** mirá `sudo auditctl -l`. Si la regla no está, agregala y repetí los pasos de maia: lo anterior no quedó anotado. Si aparece `-a never,task`, hay una configuración que apaga la auditoría, y `auditctl(8)` lo explica en «DISABLED BY DEFAULT».
- **Reiniciaste antes de `recolectar.sh`:** la copia trae solo el arranque actual y la regla se perdió. Agregala y repetí los pasos de maia.
- **«En lo que juntaste no aparece»:** faltó ese paso, o lo hiciste después de juntar. Hacelo y corré `sudo bash recolectar.sh` otra vez.
- **«Ya existe trabajo/»:** `preparar.sh` no pisa lo que hiciste. Cambiale el nombre a esa carpeta.
- **Maia agregó más de un renglón:** el verificador acepta los eventos anteriores a la última modificación y avisa lo que no puede decidir.
- **Querés empezar de nuevo:** `sudo bash caso.sh borrar` y otra vez `crear`.

Los mensajes pueden salir en castellano si tu Debian está en ese idioma. Para verlos como en la clase, corré antes `export LC_ALL=C.UTF-8`; en los comandos con `sudo`, escribí `sudo LC_ALL=C.UTF-8` y el comando.

## Mantenimiento

`bash probar.sh` prueba el verificador con los registros de `muestra/`, con un usuario común y sin `sudo`: líneas de tiempo válidas e inválidas. El `Dockerfile` arma además una máquina virtual con Debian 13 y su propio kernel, hace ahí la práctica completa y revisa los registros recién hechos. Tarda cerca de un minuto y medio en el CI y no hace falta para estudiar.
