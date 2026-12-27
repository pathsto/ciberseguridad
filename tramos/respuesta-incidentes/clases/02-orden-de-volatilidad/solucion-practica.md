# Solución: antes de apagar la computadora de la grilla

Tu orden y tus frases pueden ser otros. Las salidas de esta página son reales: salieron de la corrida de ejemplo del laboratorio, el 27 de diciembre de 2026. Fue en un espacio aislado de un Ubuntu 26.04, que se cerró y se volvió a abrir; **no es un Debian 13 ni un reinicio completo**. Cambiamos el nombre del equipo en el registro. En tu máquina van a ser otros los PID, los puertos, las horas y los hashes.

## 1. Dos guías en inglés

- **La lista de procesos en el RFC:** está en el segundo renglón, junto con la tabla de rutas, la caché ARP, las estadísticas del kernel y la memoria.
- **Por qué el NIST pone antes las conexiones:** «network connections may time out or be disconnected», y quiénes están conectados cambia de un momento a otro.
- **Del §2.2 hay que cuidar** dos de estas: no apagar antes de terminar, no confiar en los programas del equipo, no correr programas que cambien la fecha de acceso de todos los archivos, y saber que desconectar la red puede disparar algo que borre evidencia. Esta práctica no cumple la segunda, y por eso se anota.
- **Decidir rápido:** apagar o desconectar puede eliminar la oportunidad de juntar información importante. Recomienda tener documentado de antemano el criterio para decidir.

## 2 y 3. La tabla

Así queda en una instalación nueva de Debian 13:

| Rastro | Dónde vive | ¿Sobrevive? | Por qué |
| --- | --- | --- | --- |
| `conexion` | Memoria | No | La lleva el kernel mientras el equipo está encendido |
| `proceso` | Memoria | No | Un reinicio termina todos los procesos |
| `programa` | Disco, sin nombre en ninguna carpeta | No | Linux guarda el contenido mientras el proceso lo usa. Después ese espacio queda libre |
| `nota` | Memoria: `findmnt` dice `tmpfs` | No | `/tmp` empieza vacía |
| `registro` | Disco: existe `/var/log/journal` | Sí | El journal queda en un archivo |

- **La nota depende de tu equipo.** Con `/tmp` en disco y la regla `D /tmp`, tampoco sobrevive. Con `/tmp` en disco y sin esa regla, sí.
- **Para el programa también vale «memoria»** en `donde_vive`: mientras corre, Linux tiene en memoria las partes que usa. Lo que importa es que después no queda un camino para leerlo.
- **Si pusiste que el programa sobrevive** porque algo puede quedar en el disco: es cierto que puede quedar, pero la columna pregunta por comandos comunes, y con esos no se llega.

## 4. Juntar

Un orden posible, con seis comandos:

| Lugar | Comando | Motivo |
| --- | --- | --- |
| 1 | `ss -tnp` | Una conexión la puede cerrar el otro lado en cualquier momento |
| 2 | `TZ=UTC0 ps -eo …` | Un proceso puede terminar solo, y hace falta su PID |
| 3 | `cat /proc/PID/exe` | Se puede leer mientras viva el proceso |
| 4 | `cat /tmp/totoral-nota.txt` | Se pierde al reiniciar, pero no se va solo |
| 5 | `date -u +%FT%TZ` | Dice cuánto se aparta el reloj del equipo. No apura: se puede volver a mirar |
| 6 | `journalctl -t totoral …` | Está en el disco |

**Queda afuera `find … sha256sum`.** Lee todos los archivos de la carpeta: puede cambiar muchas fechas de acceso y no trae ninguno de los cinco rastros.

**`ps` no sobra aunque `ss -tnp` muestre el nombre y el PID:** de los dos, solo `ps` dice cuándo empezó el proceso, quién lo inició y con qué comando. Por eso el verificador pide una lista de procesos.

**También valen** empezar por los procesos, si tu motivo es encontrar el PID; pedir la hora primero; y dejar afuera la hora, si anotaste que no sabés cuánto se aparta el reloj. Guardar el registro antes que el programa no vale si el registro está en disco: gasta en lo que puede esperar el tiempo de lo que no puede.

Las conexiones, en `ejemplo/antes/conexiones.txt`:

```text
State Recv-Q Send-Q Local Address:Port  Peer Address:Port Process                            
ESTAB 0      0          127.0.0.1:38013    127.0.0.1:45866 users:(("copia-sleep",pid=5,fd=5))
ESTAB 0      0          127.0.0.1:45866    127.0.0.1:38013 users:(("copia-sleep",pid=5,fd=4))
```

Son dos renglones de **una sola** conexión: las dos puntas están en el mismo equipo. `Local Address` es la propia y `Peer Address`, la del otro lado.

Los procesos, en `ejemplo/antes/procesos.txt`:

```text
    PID    PPID USER                      STARTED COMMAND
      1       0 radio    Sun Dec 27 03:07:30 2026 bash /mnt/uno.sh
      5       1 radio    Sun Dec 27 03:07:30 2026 /home/radio/totoral-escena/copia-sleep 86400
     15       1 radio    Sun Dec 27 03:07:39 2026 python3 -B guardar.py antes procesos.txt TZ=UTC0 ps -eo pid,ppid,user,lstart,args
     16      15 radio    Sun Dec 27 03:07:39 2026 ps -eo pid,ppid,user,lstart,args
```

En tu máquina la lista es mucho más larga.

`python3 revisar.py antes` contesta:

```text
bien   6 comandos, de 6 como máximo
bien   la conexión: está en el comando 1
bien   el proceso: está en el comando 2
bien   el programa borrado: está en el comando 3
bien   la nota de /tmp: está en el comando 4
bien   el mensaje del registro: está en el comando 6
bien   el orden: lo que sobrevive no quedó antes que lo que se pierde
```

## 5. Qué agregaste vos

1. **Procesos:** el comando `ps` y lo que lo inició. En la corrida de ejemplo son el 15 y el 16, que empezaron a la hora del segundo comando. El 1 también es de la práctica: es el programa que fue corriendo los pasos. En tu máquina vas a ver tu `sshd-session`. **Conexiones:** la de tu SSH, al puerto 22.
2. **La nota la leíste vos.** De `ejemplo/agregado.txt`:

   ```text
   $ TZ=UTC0 stat -c '%x  %y' /tmp/totoral-nota.txt
   2026-12-27 03:07:44.787473921 +0000  2026-12-27 03:07:32.172184643 +0000
   ```

   La última lectura es de las 03:07:44, la hora del comando 4 en `recoleccion.csv`. En el `/tmp` en memoria de Debian 13, cada lectura pisa la fecha anterior: si alguien la había leído antes, ya no se ve.
3. **Depende de cómo esté montada la carpeta.** En la corrida de ejemplo no cambió, porque ese `/tmp` tiene `relatime`. En el `/tmp` en memoria de Debian 13 tiene que cambiar en cada lectura: usa la opción contraria, `strictatime`.
4. **El historial guarda lo que tipeaste en una sesión.** `python3 escena.py empezar` está, si ya cerraste esa sesión con `exit`: Bash escribe el archivo al salir. Los comandos que mandaste con `guardar.py` no están, porque no abren una sesión para tipear. Que un comando no esté en el historial no dice que no se haya corrido.
5. **Solo que no es una copia exacta de ese `sleep`.** Dos hashes distintos dicen que los contenidos son distintos. No dicen cuánto, ni si el programa hace otra cosa, ni si es dañino. Acá cambia un renglón que no hace nada.
6. Tres entradas posibles, con los datos de la corrida de ejemplo:

   ```text
   numero,hora_hecho,hora_anotado,quien,tipo,que,motivo,evidencia,corrige
   1,2026-12-27T03:07:35Z,2026-12-27T03:07:35Z,ivan,decision,Juntar lo volátil antes de apagar grilla,El programa y las conexiones se pierden al apagar,trabajo/tabla-antes-de-mirar.csv,
   2,2026-12-27T03:07:42Z,2026-12-27T03:08:30Z,ivan,accion,Calculó el hash del programa borrado del proceso 5,Se puede leer solo mientras el proceso siga,"programa-hash.txt, sha256 0efe6e92…",
   3,2026-12-27T03:09:00Z,2026-12-27T03:09:00Z,ivan,pregunta,¿Quién inició copia-sleep y cuándo se borró su archivo?,,,
   ```

   La primera entrada se anota cuando se decide, antes del primer comando. En las tuyas, la hora de anotar es la del momento en que escribís. Con máquina virtual, la segunda es «Guardó el programa».

## 6. Qué quedó

`python3 revisar.py despues`, con la tabla de arriba:

```text
bien   la conexión: no quedó. Lo habías predicho
bien   el proceso: no quedó. Lo habías predicho
bien   el programa borrado: no quedó. Lo habías predicho
bien   la nota de /tmp: no quedó. Lo habías predicho
bien   el mensaje del registro: quedó. Lo habías predicho
```

- **La nota.** `ejemplo/despues/nota.txt` dice:

  ```text
  cat: /tmp/totoral-nota.txt: No such file or directory
  ```

  Ese error sí permite escribir «no está»: el comando pudo mirar y el archivo no existe. «Permission denied» no lo permitiría.
- **El registro** es el mismo mensaje, con la misma hora y la misma marca. En la corrida de ejemplo el servicio del journal nunca se detuvo: ahí la prueba es más débil que la de tu máquina.
- **En la carpeta** quedó `inicio.json`, el cuaderno, que se guardó en el disco con su nombre. `copia-sleep` ya no tenía nombre.
- **Si el proceso terminaba solo,** se iban con él la conexión, porque la tenía abierta, y el programa borrado, porque nadie más lo usaba.
- **Tres cosas que ya no se pueden saber:** qué datos tenía el proceso en la memoria, si había cambiado algo de sí mismo después de arrancar, y qué restos había de procesos que ya habían terminado. Valen otras, si estaban solo en la memoria.

## 7. Ocho minutos

1. **G, E, F, B y C:** suman 7 minutos.
   - **G, conexiones:** el otro lado puede cerrarlas.
   - **E, procesos:** pueden terminar solos, y de ahí sale el PID para F.
   - **F, el programa borrado:** se lee mientras viva el proceso.
   - **B, el journal:** en este servidor vive en memoria. A las 15:00 se pierde.
   - **C, el archivo de `/tmp`:** está en el disco, pero el arranque lo vacía.
   - **Quedan afuera A,** que no entra en 8 minutos y se puede hacer después, y **D,** que ya está en otra computadora.

   Valen otros órdenes entre G y E, y entre B y C, con su motivo. B o C antes que G, E y F no conviene: ninguno de los dos se va antes de las 15:00, y los otros tres pueden irse. Tampoco entra D junto con los cinco: serían 10 minutos.
2. **Entra B:** en muchos equipos el journal está en el disco y puede esperar. **Puede esperar D:** sin la ficha no se sabría que hay una copia afuera. También vale decir que C entra por la ficha, porque está en el disco y aun así se pierde.
3. Valen dos como estas:
   - Que el programa ya no está: puede volver a arrancar solo, y no verlo en una lista es de un momento.
   - Quién lo puso ahí.
   - Que era dañino, porque nadie lo reconoce.
   - Que no había nada más: se miró con los programas del mismo servidor.
   - Qué tenía el programa en la memoria.

**Si en lugar de un reinicio fuera un corte de corriente** y el equipo quedara apagado, C todavía estaría en el disco, hasta el próximo arranque. Este servidor vuelve a arrancar solo.

## La fila que faltaba en la segunda lectura

El registro de ingresos va último porque **ya hay otra copia afuera**: aunque el equipo se apague, no se pierde.
