# Solución: reconstruir un cambio

Los números de esta solución son los de los registros guardados. En tu máquina son otros; lo que tiene que coincidir es de dónde sale cada uno.

## Parte 1

- **Campos de confianza:** los agrega el journal, no el programa que escribe, y empiezan con guion bajo. `_UID` es la cuenta del proceso que mandó el mensaje; `_EXE`, la ruta de su programa; `_AUDIT_LOGINUID`, la cuenta con la que se inició la sesión.
- **`auid`** es la cuenta original del ingreso. **`perm`** mira con qué permiso se abrió el archivo, no cada escritura. **`--loginuid-immutable`** impide cambiar un auid ya puesto. Sin esa opción, hace falta un permiso especial del kernel, que una cuenta común no tiene.

## Parte 2

- **Tu auid:** los tres primeros números son iguales, el de tu cuenta. `sudo` cambió el uid y dejó el auid. Si entraste de otra manera y el segundo ya era 4294967295, el tercero también. El del proceso 1 es 4294967295: no nació de un ingreso.
- **Dónde queda cada hecho:**

| Nombre | ¿Dónde? | auid |
| --- | --- | --- |
| `fallido` | En los dos | Ninguno: no se abrió una sesión |
| `ingreso` | En los dos | Aparece acá: pasa de `unset` a maia |
| `sudo` | En los dos | maia |
| `cambio` | Solo en audit, por la regla | maia, con uid root |
| `abrio` | Solo en audit, por la regla | maia, con uid root |
| `falso` | Solo en el journal | maia, si el campo llegó |

## Parte 3

```text
fallido = journal 490
ingreso = journal 490
sudo    = journal 519
cambio  = audit 42
abrio   = audit 49
falso   = journal 529
sesion  = 1
auid    = maia
uid     = root
```

También valen: para `fallido`, `audit 22` y `audit 23`; para `ingreso`, `audit 27` y `audit 36`; para `sudo`, `audit 39`; para `falso`, `journal 531`. El ingreso fallido y el correcto tienen el mismo proceso porque fueron en la misma conexión.

- **Cuál cambió la planilla (paso 3).** Audit solo no alcanza: los eventos 42 y 49 dicen lo mismo, salvo la hora y los números de proceso. La última modificación es de las 21:04:44.253. El 42 es de las .249 y el 49, de las .673. El 49 abrió el archivo cuando ya estaba como quedó.
- **El otro `LOGIN` (paso 6)** lo pidió `(systemd)`, que arranca los servicios de la cuenta cuando alguien entra. Es la sesión 2. El cambio dice `ses=1`, la del `LOGIN` que pidió `sshd-session`.

**La línea de tiempo**

| Hora | Qué pasó | Fuente | auid / uid | Qué no demuestra |
| --- | --- | --- | --- | --- |
| 21:04:36 | Contraseña equivocada para maia | journal 490, audit 23 | ninguno / root (`sshd`) | Quién la escribió ni cuál era |
| 21:04:40 | Se abre la sesión 1 | journal 490, audit 27 | maia / root (`sshd`) | Que fue Maia: muestra que alguien tenía la contraseña |
| 21:04:44.23 | Pide `tee -a` con `sudo` | journal 519, audit 39 | maia / maia | Qué renglón iba a agregar |
| 21:04:44.25 | `tee` abre la planilla y cambia | audit 42 y `stat` | maia / root | Qué decía antes: hace falta otra copia |
| 21:04:44.67 | Otro `tee` la abre | audit 49 | maia / root | Que haya cambiado algo: `stat` dice que no |
| 21:04:45 | Mensaje que nombra a Bruno | journal 529 | falta / maia (`_UID`) | Que Bruno haya hecho algo |

## Parte 4

La búsqueda `_COMM=sudo` no trae los dos mensajes que nombran a Bruno.

| Campo | Verdadero | Falso con `-t` | Falso con `--journald` | ¿Lo eligió maia? |
| --- | --- | --- | --- | --- |
| `MESSAGE` | el de `sudo` | el texto de maia | el texto de maia | Sí, en los falsos |
| `SYSLOG_IDENTIFIER` | `sudo` | `sudo` | `sudo` | Sí, en los falsos |
| `_COMM` | `sudo` | `logger` | `logger` | No como campo. Eligió qué programa correr |
| `_EXE` | `/usr/bin/sudo` | falta | falta | No |
| `_UID` | 1000 | 1000 | 1000 | No |
| `_AUDIT_LOGINUID` | 1000 | falta, o 1000 | falta, o 1000 | No |

- **Los tres campos con guion bajo del archivo** no llegaron: el journal puso los suyos. `_UID=0` quedó en 1000 y `_COMM=sudo`, en `logger`.
- **Por qué `_UID` no los distingue:** los mensajes de `sudo` llegan con la cuenta de quien lo corrió, también maia.
- **Qué campo usar:** `_COMM` alcanza en este caso, y `_EXE` es más estricto. A `_COMM` lo engaña un programa propio que se llame `sudo`; su `_EXE` mostraría otra ruta. Para la acción en sí, sirve más audit: el `USER_CMD` y el `SYSCALL` no salen de un texto que maia pueda mandar.
- **La copia, si maia consigue root completo después de `ingreso`:**

| Hechos | Registro local | Copia en otro equipo |
| --- | --- | --- |
| `fallido`, `ingreso` | Se pudieron cambiar o borrar | Ya habían salido: valen lo mismo que antes |
| `sudo`, `cambio`, `abrio`, `falso` | Se pudieron cambiar, borrar o no escribir | Pudieron no salir, o salir inventados |

Si falta algo en la copia, el hueco también es un dato, pero solo se nota si se sabe qué debería haber. Con la regla del caso maia **no** consiguió ese root: solo puede agregar renglones a la planilla.

## Parte 5

1. Entró la cuenta `maia`, de la máquina `BADAJO`, por escritorio remoto: tipo 10, *RemoteInteractive*. `BADAJO$` está en *Subject*: es la cuenta de la propia computadora, que informó el ingreso.
2. `0xC000006A`: contraseña mal escrita o equivocada. Otro código, `0xC0000064`, habla de una cuenta mal escrita o que no existe.
3. El *Logon ID* de *New Logon*, `0x5F2A1C`. Se corresponde con `ses`. El 4625 no trae uno para la cuenta que falló porque no se abrió una sesión, igual que el ingreso fallido no tenía auid.
4. **Sostiene:** los dos intentos llegaron desde la misma dirección, 192.0.2.17. **No sostiene:** que los hizo la misma persona, ni que esa persona es Maia. Detrás de una dirección puede haber varios equipos y varias personas.

## Parte 6

1. **Falso.** El mensaje dice `sudo` y nombra a Noemí, pero lo mandó `logger` desde la sesión 14, de la cuenta de Ulises (dato D). No muestra ningún `sudo` de Noemí, y la cercanía de las horas no lo arregla. Si escribiste «no alcanza» porque Noemí pudo tener que ver con `sync.py`, también vale: esa pregunta sigue abierta, pero la razón que da el informe es falsa.
2. **Falso.** La razón que da no sirve: un proceso que arranca systemd no tiene auid desde el comienzo, y `ppid=1` y el dato G muestran que es ese caso. Si escribiste «no alcanza» porque alguien con root pudo tocar los registros, también vale: eso sigue abierto, pero que falte el auid no es una señal de que pasó.
3. **No alcanza.** El evento 812 muestra que se abrió para escribir desde la sesión de Ulises. Pudo cambiar o no: `stat` guarda solo la última modificación, que es de las 08:20:03.
4. **Se sostiene.** `_UID=1002` y `_AUDIT_SESSION=14` lo muestran, y el `LOGIN` 801 abrió esa sesión. Habla de la cuenta, no de la persona.
5. **No alcanza.** Misma dirección no es misma persona. El ingreso fallido no tiene auid ni sesión que lo una a Ulises.

| Hora | Qué pasó | Fuente |
| --- | --- | --- |
| Ayer, 18:10 | Se modificó `sync.py`. No se sabe quién | G |
| 07:51:02 | Contraseña equivocada para la cuenta de Noemí | A |
| 07:51:30 | Se abre la sesión 14, de la cuenta de Ulises | A y B |
| 07:58:12 | Esa sesión abre el archivo para escribir, como root | C |
| 08:19:40 | Esa sesión manda un mensaje a nombre de Noemí | D |
| 08:20:03 | El servicio abre el archivo; última modificación | E, F y G |

**La última modificación** la hizo `vuelos-sync`: su evento es de ese segundo, y el `tee` de las 07:58 ya había terminado. Antes de acusar a nadie conviene preguntar quién cambió `sync.py` ayer y para qué está. Ese archivo es de la cuenta de Noemí, y eso dice quién puede cambiarlo, no quién lo hizo. Con root, Ulises también podía. A quien usa la cuenta de Ulises hay que preguntarle por el mensaje.

**Qué falta:** qué escribió cada uno, porque no hay copia del archivo anterior; quién modificó `sync.py`; si el evento 812 cambió algo; quién usaba cada cuenta; si alguien con root tocó los registros, ya que las dos cuentas tienen `sudo` para todo.

**Un cambio en lo que se registra:** vigilar también `/usr/local/lib/vuelos/sync.py` y la unidad del servicio, con las reglas guardadas para que vuelvan después de reiniciar. También es buena respuesta guardar una copia del archivo en cada cambio, o mandar los registros a otro equipo.
