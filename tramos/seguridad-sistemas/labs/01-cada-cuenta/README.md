# Cada cuenta, con dueño y motivo

Caso ficticio. Vivero Quintral tiene una lista de quién usa su equipo, y el equipo tiene sus cuentas. Sirve para comparar las dos, cerrar una cuenta probando cada entrada y ver qué pasa con los archivos de una cuenta borrada.

Necesitás una máquina virtual **tuya** con Debian 13, una cuenta que use `sudo`, y los paquetes `openssh-server`, `openssh-client` y `python3`. **No lo corras en un equipo del trabajo ni en uno que use otra persona**: crea cuentas y las borra. Sin máquina virtual, la carpeta `ejemplo` y las salidas de la práctica alcanzan para hacerla leyendo.

## Los archivos

| Archivo | Qué hace |
| --- | --- |
| `lista.csv` | La lista del vivero: cuenta, responsable, motivo y último día. |
| `vivero.sh` | Crea y borra las cuentas. Leelo antes de correrlo. |
| `check.sh` | Compara tu tabla con el estado de las cuentas. No cambia nada. |
| `revisar.py` | El programa que usa `check.sh`. |
| `ejemplo/` | Las cuentas de una corrida real en Debian 13, para quien no tiene máquina virtual. |

`evidencia.sh`, `Dockerfile` y `probar.sh` son para quien mantiene la clase y hacen la práctica entera: no los abras antes de terminar.

## Los pasos

| Comando | Qué cambia en tu máquina |
| --- | --- |
| `sudo bash vivero.sh crear` | Crea cinco cuentas y las carpetas `/srv/vivero-quintral` y `/var/lib/vivero-quintral`. |
| `sudo bash vivero.sh prueba` | Crea la cuenta `prueba`, su contraseña y su clave, y enciende un servidor de SSH en `127.0.0.1:2222`, solo para ella. |
| `sudo bash vivero.sh servidor` | Vuelve a encender ese servidor, por ejemplo después de reiniciar. |
| `sudo bash check.sh` | Nada: solo lee. Con `bash check.sh ejemplo` usa la carpeta `ejemplo`. |
| `sudo bash vivero.sh borrar` | Apaga el servidor y borra las cuentas y las carpetas que creó. |

El script no toca `/etc/ssh` ni una cuenta que ya existía: si encuentra un nombre repetido, se detiene.

## Tu tabla

Va en `trabajo/tabla.csv`, con siete columnas separadas por punto y coma:

```text
cuenta;responsable;motivo;situacion;contrasena;vencimiento;prueba
```

- `situacion`: `bien`, `sobra`, `falta` o `sin responsable`.
- `contrasena`: `usable`, `bloqueada` o `vacía`.
- `vencimiento`: `no vence`, `vence` o `vencida`.
- Lo que no corresponde se completa con `-`.

El verificador saca la respuesta de la lista y de las cuentas en ese momento: si cambiás una cuenta, cambia lo que tiene que decir la tabla. No mira si el responsable, el motivo y la prueba son ciertos, solo si están. No compara `prueba` ni las cuentas que no son del caso.

## Si algo falla

- **«ya existe una cuenta»:** tu máquina tiene una con el mismo nombre. Usá otra máquina virtual: no la borres.
- **«falta el servidor de SSH»:** instalá `openssh-server`.
- **`Connection refused` al entrar por SSH:** el servidor de práctica está apagado. Corré `sudo bash vivero.sh servidor`.
- **La puerta con contraseña no abre en la primera fila:** copiá la contraseña de `trabajo/contrasena.txt` sin espacios. Si sigue, mirá `sudo passwd -S prueba`: tiene que mostrar `P`.
- **`userdel` dice que un proceso usa la cuenta:** `sudo pkill -KILL -u prueba` y probá de nuevo.
- **Querés empezar de nuevo:** `sudo bash vivero.sh borrar`, `sudo userdel -r teo` si la creaste, y otra vez `crear`.

Los mensajes de los programas pueden salir en castellano si tu Debian está en ese idioma. Para verlos como en la clase, corré antes `export LC_ALL=C`; en los comandos con `sudo`, escribí `sudo LC_ALL=C` y el comando.
