# Un equipo que se puede volver a comprobar

La práctica suma 200 minutos en seis partes. Podés cortar al terminar cualquiera: «Para retomar» dice qué guardar. Si la hacés en dos sesiones, el mejor corte es al final de la parte 3.

**Ayuda permitida: documentación** en las partes 1 a 5: los textos de la clase, el README del laboratorio, los manuales y las páginas enlazadas. Sirve para buscar cómo se usa algo, no para que te den el resultado. En la parte 6, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

**Elegí una vía** y anotala:

- **Con máquina virtual:** una tuya, con Debian 13 y una cuenta que pueda usar `sudo`. No uses un equipo del trabajo ni uno que use otra persona: el laboratorio crea cuentas, servicios y tareas, y después cambia cosas al azar.
- **Con la foto:** un archivo que guarda lo que contestó un Debian 13 de verdad. Tu script le pregunta a la foto en vez de preguntarle al equipo. Escribís y corrés lo mismo en Linux o en macOS, con Bash y Python 3. Lo que no podés hacer es reparar con el comando de verdad: lo escribís, y un programa cambia la foto.

**Si algo falla,** no sigas con el paso siguiente. Anotá el comando y el mensaje, y mirá «Si algo falla» en el README.

**No abras** `cambios.py`, `revisar.py`, `armar.py`, `grabar.py`, `evidencia.sh`, `probar.py`, la carpeta `foto` ni la solución: tienen las respuestas.

## 1. Leer y armar el equipo (25 min)

1. En [Configuration Recommendations of a GNU/Linux System](https://messervices.cyber.gouv.fr/documents-guides/linux_configuration-en-v2.pdf), en inglés, releé los §§3.1 a 3.3. Son las páginas 8 y 9. Contestá:
   - ¿Qué gana quien vigila un sistema cuando tiene menos piezas?
   - ¿Qué dice que pasa cuando alguien atraviesa una de las barreras, y para qué sirve eso?
2. En El manual del Administrador de Debian, releé el [§14.3.4, «Detección de cambios»](https://debian-handbook.info/browse/es-ES/stable/sect.supervision.html). La edición es de Debian 11 y tiene párrafos en inglés. Contestá:
   - `dpkg --verify` compara cada archivo con una suma guardada. ¿Dónde está guardada, y por qué eso es un límite?
   - ¿Qué propone para la base de datos de AIDE, y contra quién protege?
3. Con máquina virtual, instalá lo que falte. `apt update` baja la lista de versiones disponibles; tu script la va a usar:

   ```sh
   sudo apt update
   sudo apt install python3 curl cron wget openssh-server
   ```

4. Conseguí el laboratorio y entrá en su carpeta. `tar` descomprime y `cd` cambia de carpeta:

   ```sh
   wget https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.tar.gz
   tar xzf main.tar.gz
   cd ciberseguridad-main/tramos/seguridad-sistemas/labs/15-linea-de-base
   mkdir -p trabajo
   ```

   Con la foto, si no tenés `wget`, bajá [el repositorio en un .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) y descomprimilo.
5. Leé `decisiones.md`: es lo que decidió Calesitas Tornavira, un taller que arregla calesitas. Ese texto es la única fuente de lo esperado.
6. Con máquina virtual, leé `taller.sh` antes de correrlo: va a correr como root. Después armá el equipo y pedile la agenda. `curl` hace un pedido web; `--retry` lo repite mientras el servicio termina de arrancar, así que puede salir un aviso antes de la respuesta:

   ```sh
   sudo bash taller.sh crear
   curl -sS --retry 5 --retry-delay 1 --retry-connrefused http://127.0.0.1:8045/
   ```

   Tienen que salir cuatro renglones con las plazas. Todavía no mires nada más del equipo.

**Para retomar:** guardá tus cuatro respuestas.

## 2. Escribir lo esperado (30 min)

`decidido.json` es la línea de base. Es un archivo **JSON**: nombres y valores entre comillas, separados por dos puntos, con una coma entre un renglón y el siguiente, y ninguna después del último. Ya trae cuentas, reglas de sudo y versiones, y las tareas que instala Debian.

1. Completá `claves`, `servicios`, `tareas` y `registros` con lo que dice `decisiones.md`. **No mires el equipo para copiarlo.** El nombre de cada fila está en el comentario de cada función de `mirar.py`, donde dice «Qué devuelve». Por ejemplo:

   ```json
   "registros": {
     "Storage": "persistent"
   }
   ```

   Son 22 filas en total: 3 claves, 12 de servicios (seis por cada uno), 4 tareas y 3 registros.
2. Esto no está en las decisiones porque es la manera en que systemd lo dice:

   | Valor | Qué quiere decir |
   | --- | --- |
   | `UnitFileState` `enabled` | Arranca solo con el equipo |
   | `UnitFileState` `static` | No se puede habilitar por su cuenta: lo arranca otra unidad, como un temporizador |
   | `ActiveState` `active`, `inactive` | Está corriendo, o en espera. Un servicio que hace una tarea y termina queda `inactive` |
   | `NeedDaemonReload` `no` | systemd ya leyó la última versión del archivo |

   La copia corre a las 2:30. Escribí la hora como la usa el temporizador: `*-*-* 02:30:00`, es decir, todos los días a esa hora. La fila de cron es `0 6 * * 1 agenda /usr/bin/cp /srv/tornavira/agenda.csv /var/lib/copias-agenda/semana.csv`: a las 6:00, el día 1 de la semana, con la cuenta `agenda`. La fila que dice si `agenda` deja registro lleva `sí` o `no`.
3. Unas comillas adentro de un valor se escriben `\"`. Hacen falta en la clave de Selva: `"restrict,command=\"/usr/local/bin/ver-agenda\""`.
4. Al lado, en tus notas, escribí **qué queda libre** en cada área. Lo vas a necesitar en la parte 5.
5. Comprobá que el JSON esté bien escrito. Muestra el archivo, o el renglón del error:

   ```sh
   python3 -m json.tool decidido.json
   ```

**Para retomar:** guardá `decidido.json`.

## 3. Escribir el script que mira (55 min)

`mirar.py` recorre siete áreas. Tres están resueltas, una está a medio hacer y tres las escribís vos.

1. Corré el script como está, con `sudo python3 mirar.py`. Con la foto: `python3 mirar.py --foto foto/equipo.json`. ¿Qué dice de las áreas que faltan? ¿Podría decir «todo bien»?
2. Leé `sudo(e)`, que está resuelta, y `comparar`. Esto es lo que puede ser nuevo:

   | En el programa | Qué hace |
   | --- | --- |
   | `e.leer(ruta)` | El texto de un archivo, o `None` si no existe |
   | `e.listar(carpeta)` | Una lista con los nombres de sus archivos |
   | `e.correr("systemctl", "show", …)` | Lo que muestra un comando. Cada palabra va aparte |
   | `renglones(texto)` | Los renglones, sin comentarios ni vacíos |
   | `texto.splitlines()` | Parte un texto en renglones |
   | `texto.split("=", 1)` | Parte por el primer `=`: `"User=agenda"` da `["User", "agenda"]` |
   | `nombre.endswith(".timer")` | Si un texto termina así |
   | `" \| ".join(lista)` | Une una lista en un solo texto |
   | `f"{nombre} User"` | Un texto con el valor de `nombre` adentro |
   | `continue` | Pasa a la vuelta siguiente del bucle |

   Los tres primeros avisan con `NoPude` si no pudieron mirar. **No lo atrapes** en tus funciones: si sale, tiene que llegar hasta `comparar`.
3. Terminá `claves`. Corré `bash check.sh`: prueba tu script con fotos de un equipo que tiene un solo cambio cada vez, y dice cuántos vio en cada área. No cambia nada.
4. Escribí `servicios`. Para cada archivo que termina en `.service`, pedí las propiedades y guardá una fila por renglón.
5. Escribí `tareas`. Son dos cosas: los archivos de cron, y los temporizadores. Empezá por `/etc/crontab`, seguí con las dos carpetas y dejá los `.timer` para el final.
6. Escribí `registros`. La configuración puede estar repartida en varios archivos y repetir un campo: vale **lo último**. Recorré todos los renglones y quedate con el último valor de cada uno.
7. Corré `bash check.sh` después de cada función. Al terminar tiene que decir `BIEN` en el último renglón. Si te trabás más de 15 minutos con una, pasá a la siguiente y volvé.

**Para retomar:** guardá `mirar.py` y `decidido.json`.

## 4. Con permiso, sin permiso, y lo que ya estaba (15 min)

1. Predecí qué áreas no va a poder mirar una cuenta común. Corré el script **sin** `sudo`:

   ```sh
   python3 mirar.py
   ```

   Con la foto: `python3 mirar.py --foto foto/equipo.json --sin-sudo`. Para cada `NO PUDE`, escribí qué faltó. ¿Cuál es la última línea del informe?
2. Ahora con todo el permiso, y guardando el informe. `tee` muestra la salida y también la escribe en un archivo:

   ```sh
   sudo python3 mirar.py | tee trabajo/informe-0.txt
   ```

   Con la foto: `python3 mirar.py --foto foto/equipo.json | tee trabajo/informe-0.txt`.
3. En tu máquina puede haber filas distintas que son **tuyas**: tu cuenta, `root`, una clave que ya usabas, otro archivo de cron. El caso no las decidió, las decidís vos. `decidido.json` llama `estudiante` a la cuenta que administra: poné la tuya en esa fila y en `grupo sudo`. Las demás, si son como querés, agregalas a `decidido.json` con tu motivo. Para un archivo de cron, `dpkg -S` y su ruta dicen qué paquete lo trajo. En la foto no hay ninguna.
4. Queda una diferencia que no es tuya. ¿Qué decisión rompe? El renglón de esa clave tiene un comentario que da una pista: miralo con `sudo python3 equipo.py leer /home/dardo/.ssh/authorized_keys`. Con la foto, `python3 equipo.py --foto foto/equipo.json leer` y la misma ruta. ¿Qué habría pasado si copiabas la línea de base de lo que había?
5. Reparala. Abrí el archivo con `sudo nano /home/dardo/.ssh/authorized_keys`, borrá **ese renglón** y guardá con Ctrl+O, Enter y Ctrl+X. Con la foto, escribí qué borrarías y corré `python3 cambiar.py --foto reparar claves`, que deja el resultado en `trabajo/foto.json`.
6. Corré todo de nuevo. Desde ahora, con la foto usá siempre `--foto trabajo/foto.json`. Tiene que decir `Distintas: 0. Áreas sin comprobar: 0.`
7. Guardá afuera de la máquina una copia de `mirar.py`, `equipo.py` y `decidido.json`. ¿Contra quién te protege? Con máquina virtual, sacá ahora la **snapshot**: una copia de su estado para volver atrás.

**Para retomar:** guardá los informes y anotá el nombre de la snapshot.

## 5. Encontrar lo que cambió (40 min)

1. Hacé los cambios. El programa los elige al azar, no dice cuáles y guarda la respuesta aparte. En la máquina virtual pide que confirmes escribiendo `es una copia`:

   ```sh
   sudo python3 cambiar.py
   ```

   Con la foto: `python3 cambiar.py --foto`.
2. Corré tu script y guardá la salida en `trabajo/informe-1.txt`, con `tee` como antes.
3. Creá `trabajo/hallazgos.txt` con `nano`. Para cada diferencia, escribí: qué cambió, qué decisión toca, si la **rompe** o cae en lo que quedó libre, y qué vas a hacer. Dos filas pueden venir del mismo cambio.
4. Antes de reparar, ordená: ¿cuál va primero y por qué?
5. Reparalos de a uno. En el README hay una tabla con el comando de cada área; `man` y su nombre muestran el manual. Después de cada uno probá **los dos lados**, cuando los haya. Por ejemplo, para una regla de sudo, que ya no permita lo que sobra y que siga permitiendo reiniciar: `sudo -l -U dardo` muestra lo que puede. Para un servicio, que atienda con `curl` y que el **proceso** use la cuenta correcta:

   ```sh
   ps -o user= -p "$(systemctl show agenda.service -p MainPID --value)"
   ```

   `systemctl show` da el número del proceso y `ps` muestra con qué cuenta corre. Con la foto, escribí el comando y la prueba, y corré `python3 cambiar.py --foto reparar` y el nombre del área.
6. Con lo que no rompe nada, decidí: dejarlo y cambiar esa fila de `decidido.json`, con la fecha y el motivo en tus notas, o volver atrás. Con la foto, `reparar` vuelve atrás lo que tu script vio en esa área: si preferís dejar el cambio, no la corras.
7. Corré todo de nuevo y guardalo en `trabajo/informe-2.txt`. Tiene que dar cero diferencias.
8. **Recién ahora**, pedí la respuesta con `sudo python3 cambiar.py respuesta`, o `python3 cambiar.py --foto respuesta`. Compará con tus hallazgos. ¿Qué cambio no vio tu script? ¿Tu informe mentía, o decía otra cosa?
9. Reparalo también, igual que los otros. Comprobá las quince decisiones con `sudo bash check.sh equipo`, o `bash check.sh foto`. Con la foto, si en esa área habías dejado un cambio, `reparar` también lo vuelve atrás: volvé atrás su fila en `decidido.json`.
10. Escribí la fila que le agregarías a la línea de base para verlo la próxima vez: qué cosa, cómo tiene que estar, por qué y qué queda libre. No hace falta programarla.

**Para retomar:** guardá los tres informes y tus hallazgos.

## 6. Sin ayuda (35 min)

Sin apuntes, sin buscador y sin IA. Podés tener a la vista `decisiones.md` y la tabla de comandos del README.

### Otra ronda (15 min)

Si dejaste un cambio que no rompía nada, volvelo atrás en el equipo y en `decidido.json`; con la foto, con `reparar`. Después repetí la parte 5 con cambios nuevos, hasta `check.sh`. Empezá un `trabajo/hallazgos.txt` nuevo. Anotá qué encontraste sin dudar y qué no.

### El museo de máquinas de escribir (20 min)

En papel. Caso ficticio. Un museo de máquinas de escribir guarda las fichas de su colección en un equipo.

| | Constancia |
| --- | --- |
| A | Lo decidido: entran solo Olinda y Gaspar, cada uno con una clave. El servicio `fichas` usa la cuenta `fichas`. Hay una copia por noche, entre las 0:00 y las 6:00; la hora exacta es libre. Los registros se guardan 60 días |
| B | Informe del 10 de diciembre, 9:00, con `sudo`: todo igual, ninguna área sin comprobar. El script mira las claves en `authorized_keys`, lo que dice la unidad de cada servicio, los temporizadores y los registros. No mira los procesos |
| C | Informe del 17 de diciembre, 9:00, sin `sudo`: `NO PUDE` en cuentas y claves. `DISTINTO copia.timer`: esperado `*-*-* 02:00:00`, observado `*-*-* 04:30:00`. Lo demás, igual |
| D | Informe del 17 de diciembre, 11:00, con `sudo`: la misma diferencia en `copia.timer` y otra en claves, `gaspar SHA256:Qe7…`: esperado nada, observado sin límites. Lo demás, igual |
| E | Registro completo de los ingresos por SSH, del 10 al 17. El 15 de diciembre a las 22:14: `Accepted publickey for gaspar`, con la clave `SHA256:Qe7…`. Los demás usan las claves decididas |

Este es el resumen que circula:

1. «El cambio de horario de la copia rompe una decisión.»
2. «El informe de las 9:00 del 17 muestra que las claves estaban como se decidió.»
3. «La clave `Qe7…` se agregó a `authorized_keys` después del informe del 10.»
4. «Gaspar agregó esa clave.»
5. «El 15 alguien entró a la cuenta `gaspar` con esa clave.»
6. «El proceso de `fichas` está corriendo con la cuenta `fichas`.»

Entregá:

- un dictamen de cada punto y con qué constancia: **correcto** si las constancias lo muestran, **equivocado** si alguna lo contradice, **sin sustento** si ninguna lo muestra ni lo contradice;
- qué hacés con cada una de las dos diferencias, y en qué orden;
- cómo comprobarías el arreglo de la clave, con algo que se tiene que rechazar y algo que se tiene que aceptar;
- qué no podés saber con estas constancias.

**Para terminar:** con máquina virtual, `sudo bash taller.sh borrar` saca lo que creó el laboratorio. También podés volver a la snapshot, que tiene el equipo armado, y borrarlo ahí. Guardá tu dictamen antes de abrir la solución.

## Salidas para comparar

Abrilas después de tener las tuyas. Son de la corrida del laboratorio del 23 de diciembre de 2026, en un Debian 13 dentro de un contenedor con systemd, que GitHub arma y descarta. La cuenta `estudiante` es la que administra ese equipo.

**Salidas A.** El script como se entrega, en la parte 3:

```text
Mirado: 2026-12-23T22:11:00+00:00
== cuentas
  igual      dardo
  igual      elvio
  igual      estudiante
  igual      malvina
  igual      root
  igual      selva
== sudo
  igual      /etc/sudoers
  igual      /etc/sudoers.d/agenda-dardo
  igual      grupo sudo
== claves
  NO PUDE    la función todavía no está escrita
== servicios
  NO PUDE    la función todavía no está escrita
== tareas
  NO PUDE    la función todavía no está escrita
== versiones
  igual      cron
  igual      paquetes retenidos
  igual      sudo
  igual      systemd
== registros
  NO PUDE    la función todavía no está escrita

Iguales: 13. Distintas: 0. Áreas sin comprobar: 4.
No lo pude comprobar: claves, servicios, tareas, registros. De eso, este informe no dice nada.
```

**Salidas B.** El informe con permiso, en la parte 4, desde `claves`. Lo anterior es todo igual:

```text
== claves
  igual      dardo SHA256:IIJEO6fxqNISAS5lXoNk6kDlJK0PjQ6+VnP3qPoDBf0
  DISTINTO   dardo SHA256:OQhEE0NUodUdHCQvcxU2oX51MWx1tDznuAIlBRXzZv8
             esperado:  nada
             observado: sin límites
  igual      malvina SHA256:zKEbmuPt+6ynIri/e9EX9e8N6F6/wBRAFNu5hgfwiOw
  igual      selva SHA256:c8u/kFiLO9iyPSp1xVHGfPXksELuNLB4wN0YuXWuW4c
== servicios
  igual      agenda.service ActiveState
  igual      agenda.service NeedDaemonReload
  igual      agenda.service NoNewPrivileges
  igual      agenda.service ProtectSystem
  igual      agenda.service UnitFileState
  igual      agenda.service User
  igual      copia-agenda.service ActiveState
  igual      copia-agenda.service NeedDaemonReload
  igual      copia-agenda.service NoNewPrivileges
  igual      copia-agenda.service ProtectSystem
  igual      copia-agenda.service UnitFileState
  igual      copia-agenda.service User
== tareas
  igual      /etc/cron.d/e2scrub_all
  igual      /etc/cron.d/tornavira
  igual      /etc/crontab
  igual      copia-agenda.timer ActiveState
  igual      copia-agenda.timer OnCalendar
  igual      copia-agenda.timer UnitFileState
== versiones
  igual      cron
  igual      paquetes retenidos
  igual      sudo
  igual      systemd
== registros
  igual      MaxRetentionSec
  igual      Storage
  igual      agenda deja registro

Iguales: 37. Distintas: 1. Áreas sin comprobar: 0.
```

**Salidas C.** El mismo script, sin `sudo`:

```text
Mirado: 2026-12-23T22:11:04+00:00
== cuentas
  NO PUDE    /etc/shadow: Permission denied
== sudo
  NO PUDE    /etc/sudoers: Permission denied
== claves
  NO PUDE    /root/.ssh/authorized_keys: Permission denied
== servicios
  igual      agenda.service ActiveState
  igual      agenda.service NeedDaemonReload
  igual      agenda.service NoNewPrivileges
  igual      agenda.service ProtectSystem
  igual      agenda.service UnitFileState
  igual      agenda.service User
  igual      copia-agenda.service ActiveState
  igual      copia-agenda.service NeedDaemonReload
  igual      copia-agenda.service NoNewPrivileges
  igual      copia-agenda.service ProtectSystem
  igual      copia-agenda.service UnitFileState
  igual      copia-agenda.service User
== tareas
  NO PUDE    /var/spool/cron/crontabs: Permission denied
== versiones
  igual      cron
  igual      paquetes retenidos
  igual      sudo
  igual      systemd
== registros
  NO PUDE    journalctl -u agenda.service -n 1 -o cat: esta cuenta no puede leer los mensajes de los servicios

Iguales: 16. Distintas: 0. Áreas sin comprobar: 5.
No lo pude comprobar: cuentas, sudo, claves, tareas, registros. De eso, este informe no dice nada.
```

En tu máquina puede cambiar: una cuenta del grupo `adm`, por ejemplo, sí lee los registros.

**Salidas D.** `agenda` corría como root por un archivo agregado a la unidad. Se borró ese archivo, se corrió `systemctl daemon-reload` y no se reinició el servicio. Los dos primeros renglones son de ese momento; el último, de después de `systemctl restart`:

```text
la unidad: User=agenda
el proceso: root
el proceso, después de restart: agenda
```

> **Fuente:** la primera lectura es de [Configuration Recommendations of a GNU/Linux System](https://messervices.cyber.gouv.fr/documents-guides/linux_configuration-en-v2.pdf), de ANSSI, [Licencia Abierta 2.0](https://www.etalab.gouv.fr/licence-ouverte-open-licence/). La segunda, de [El manual del Administrador de Debian](https://debian-handbook.info/browse/es-ES/stable/sect.supervision.html), de Raphaël Hertzog y Roland Mas, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/deed.es). Las propiedades de systemd, de [systemctl(1)](https://manpages.debian.org/trixie/systemd/systemctl.1.en.html), que solo se enlaza. El laboratorio y los casos son propios.
