# Antes de apagar la computadora de la grilla

La práctica suma 175 minutos en siete partes. Podés cortar al terminar la 1, la 2, la 6 o la 7. **De la 3 a la 6 hacelas seguidas:** la escena vive en un equipo encendido, y son unos 105 minutos.

**Ayuda permitida: documentación** en las partes 1 a 6: los textos de la clase, el README del laboratorio, los manuales y las páginas enlazadas. Sirve para buscar cómo se usa algo, no para que te den el resultado. En la parte 7, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia.

**Elegí una vía** y anotala:

- **Con máquina virtual:** una tuya, con Debian 13. Es la que conviene. No uses un equipo del trabajo ni uno que use otra persona: al final se reinicia.
- **Con salidas guardadas:** si no podés usar una máquina virtual, trabajás con la corrida de ejemplo del laboratorio. Son salidas reales, de un espacio aislado en un Ubuntu 26.04 que se cerró y se volvió a abrir. No es un reinicio completo; el README dice qué cambia.

En las dos necesitás Python 3.9 o posterior en tu computadora. **Si algo falla, no sigas con el paso siguiente.** Anotá el comando y el mensaje, y mirá «Si algo falla» en el README.

## El caso

**Caso ficticio.** En la Radio Comunitaria Totoral, la computadora `grilla` arma la programación. La usan Iván Sosa, que se ocupa de los sistemas, y `asistente-programacion`, un agente de IA. Iván encontró corriendo un programa que nadie reconoce. Marta Quiroga, que dirige la radio, quiere apagarla ya. Te pide que antes digas qué se pierde y que juntes lo que haga falta.

Tu máquina virtual hace de `grilla`. Tu computadora es el lugar de afuera donde se guarda todo.

## 1. Dos guías en inglés (25 min)

1. En el [RFC 3227](https://www.rfc-editor.org/rfc/rfc3227), leé los §§2.1 y 2.2, en las páginas 4 y 5.
2. En la [SP 800-86](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-86.pdf) del NIST, leé el comienzo del §5.2.1, en la página 5-5, y el §5.2.1.3, en las páginas 5-7 y 5-8. Son los números impresos al pie.
3. Contestá con tus palabras y copiá la frase corta en la que te apoyás:
   - ¿En qué renglón pone el RFC la lista de procesos? ¿Qué más hay en ese renglón?
   - ¿Por qué el NIST pone las conexiones antes que la memoria?
   - ¿Qué dos cosas del §2.2 vas a tener que cuidar al juntar?
   - ¿Por qué el NIST pide decidir rápido, y qué recomienda tener escrito de antes?

Si una página no abre, seguí con la otra y anotá cuál faltó.

**Para retomar:** guardá las respuestas.

## 2. Conocer el equipo antes de que pase algo (25 min)

1. Conseguí el laboratorio en **tu computadora**, si no lo tenés: [descargá el repositorio en un .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) y descomprimilo. Abrí la terminal y entrá en su carpeta:

   ```sh
   cd ciberseguridad-main/tramos/respuesta-incidentes/labs/02-orden-de-volatilidad
   python3 --version
   python3 guardar.py preparar
   ```

   `preparar` crea `trabajo/`, donde queda todo lo que juntes. En Windows, el comando puede ser `py` en lugar de `python3`; no lo probamos ahí.
2. **Con máquina virtual**, dejá listo el camino para entrar por SSH. El README lo explica paso a paso, en «Llegar a la máquina virtual». Después probalo, con tu cuenta de la máquina virtual en lugar de `USUARIO`:

   ```sh
   ssh -p 2222 USUARIO@127.0.0.1 hostname
   ```

   `127.0.0.1` es tu propia computadora: VirtualBox pasa lo que llega a su puerto 2222 al puerto 22 de la máquina virtual. Tiene que salir el nombre de la máquina virtual.
3. Decile al laboratorio cómo se llega, y copiá la escena a la máquina virtual **sin correrla**:

   ```sh
   python3 guardar.py equipo ssh -p 2222 USUARIO@127.0.0.1
   scp -P 2222 escena.py USUARIO@127.0.0.1:
   ```

   `scp` copia un archivo por SSH. Los dos puntos del final quieren decir «en mi carpeta personal».
4. Entrá en la máquina virtual con `ssh -p 2222 USUARIO@127.0.0.1` y corré ahí:

   ```sh
   findmnt -T /tmp
   ls -d /var/log/journal
   cat /etc/tmpfiles.d/tmp.conf
   ```

   - `findmnt -T` dice en qué está guardada una carpeta. Si en `FSTYPE` dice `tmpfs`, vive en memoria. Si salen varios renglones, vale el último.
   - Si `/var/log/journal` existe, el registro queda en disco. Es así si nadie cambió la configuración del journal.
   - El tercero puede contestar que el archivo no existe. Si existe y dice `D /tmp`, `/tmp` se vacía al arrancar.

   **Con salidas guardadas:** en ese equipo, `findmnt` dijo `tmpfs` y la carpeta del journal existe. El tercer archivo no se miró.
5. Anotá las tres respuestas, y salí con `exit`. En un incidente real no vas a tener tiempo de averiguarlo.

**Para retomar:** guardá las respuestas. La máquina virtual puede quedar apagada.

## 3. Predecir sin mirar (15 min)

1. **Con máquina virtual**, encendela, entrá y armá la escena:

   ```sh
   python3 escena.py empezar
   ```

   Es inofensiva. Deja cinco rastros:

   | Rastro | Qué es |
   | --- | --- |
   | `conexion` | Una conexión del equipo consigo mismo, entre dos puertos de `127.0.0.1` |
   | `proceso` | `copia-sleep`, una copia de `sleep`, el programa que espera sin hacer nada. Va a esperar un día |
   | `programa` | El archivo del que arrancó ese proceso. Se borró mientras corría |
   | `nota` | `/tmp/totoral-nota.txt` |
   | `registro` | Un mensaje en el journal, con la etiqueta `totoral` |

   **Todavía no los busques.** Salí con `exit`.
2. En tu computadora, abrí `trabajo/tabla.csv` con un editor de texto. Completá cada renglón:
   - `donde_vive`: memoria o disco, y qué te lo dice;
   - `sobrevive`: `sí` o `no`. Es si se lo puede leer con comandos comunes **después de un reinicio normal**;
   - `motivo`: por qué, en una frase. Si lleva una coma, va entre comillas dobles;
   - `quedo`: dejalo vacío hasta la parte 6.
3. Comprobá que esté completa. No te dice si acertaste:

   ```sh
   python3 revisar.py tabla
   ```

**Para retomar:** seguí con la parte 4. Si tenés que apagar, borrá la escena con `python3 escena.py terminar` y armala de nuevo al volver.

## 4. Juntar, con seis comandos como máximo (35 min)

Estos son los candidatos, por orden alfabético. **Todos corren en `grilla`.**

| Comando | Qué muestra |
| --- | --- |
| `cat /proc/PID/exe` | El programa del proceso con ese PID |
| `cat /tmp/totoral-nota.txt` | La nota |
| `date -u +%FT%TZ` | La hora del equipo, en UTC |
| `find ~ -type f -exec sha256sum {} +` | El hash de cada archivo de tu carpeta personal |
| `journalctl -t totoral --utc -o short-iso --no-pager` | Los mensajes del journal con esa etiqueta |
| `ss -tnp` | Las conexiones TCP abiertas: `-t`, solo TCP; `-n`, con números; `-p`, de qué proceso son |
| `TZ=UTC0 ps -eo pid,ppid,user,lstart,args` | Todos los procesos: su PID, el de quien lo inició, la cuenta, cuándo empezó y con qué comando |

1. **Escribí tu orden** en papel, con el motivo de cada lugar. Hay siete y podés usar seis: ¿cuál dejás afuera, y por qué? También podés usar otros comandos que conozcas.
2. **Con máquina virtual**, corré el primero con `guardar.py`. Va el momento (`antes`), un nombre para el archivo y el comando entre comillas dobles. Por ejemplo:

   ```sh
   python3 guardar.py antes procesos.txt "TZ=UTC0 ps -eo pid,ppid,user,lstart,args"
   ```

   Entra por SSH, corre el comando y guarda la salida en `trabajo/antes/`, en tu computadora. Anota la hora de tu computadora, el hash y el comando en `trabajo/antes/recoleccion.csv`. El primer uso guarda además una copia de tu tabla, para compararla después.
3. Seguí con los demás, en tu orden. Para el programa hace falta el PID: buscalo en lo que ya guardaste. Ese archivo es un programa: llamalo `programa` y **no lo corras**. Un programa recuperado se estudia, no se prueba.

   Si un comando falla, queda anotado y no cuenta para los seis. Volvé a pedirlo con otro nombre de archivo.
4. Traé el cuaderno de la escena. No es una herramienta de incidentes: es lo que `escena.py` anotó al empezar, para poder corregirte. No lo abras.

   ```sh
   python3 guardar.py antes cuaderno
   ```

   **Con salidas guardadas**, en lugar de los pasos 2 a 4: corré `python3 guardar.py ejemplo` y abrí los archivos de `trabajo/antes/`, menos `cuaderno.json`. El programa no está: se guardó su hash, en `programa-hash.txt`. Compará el orden de `recoleccion.csv` con el tuyo.
5. **Predecí** qué va a decir el verificador, y comprobá:

   ```sh
   python3 revisar.py antes
   ```

   Compara el hash de tu copia con el que la escena guardó antes de borrar el programa. Busca los otros cuatro rastros en lo que juntaste. Del orden pide una sola cosa: que el registro, si sobrevive, no vaya antes que la conexión, el proceso o el programa. Si algo quedó mal, el README dice cómo empezar otra vez.

**Para retomar:** seguí con la parte 5, sin apagar.

## 5. Qué agregaste vos (25 min)

Acá los comandos ya no cuentan. **Con salidas guardadas**, los resultados de los pasos 2, 3 y 5 están en `ejemplo/agregado.txt`; saltá el 4.

1. En lo que guardaste de procesos y conexiones, marcá los renglones que están ahí **porque miraste**. ¿Cómo los reconocés?
2. Mirá las fechas de la nota. `stat` muestra datos de un archivo: acá, primero la última lectura y después la última escritura.

   ```sh
   ssh -p 2222 USUARIO@127.0.0.1 "TZ=UTC0 stat -c '%x  %y' /tmp/totoral-nota.txt"
   ```

   Buscá la hora de la primera en `recoleccion.csv`. ¿Quién leyó la nota? Si guardaste la hora del equipo, usala para ver si su reloj y el tuyo coinciden.
3. **Predecí** qué pasa con la primera fecha si leés la nota otra vez. Leela con `ssh -p 2222 USUARIO@127.0.0.1 "cat /tmp/totoral-nota.txt"` y repetí el paso 2.
4. Entrá en la máquina virtual y corré `tail -n 5 ~/.bash_history`, que muestra lo último que se guardó del historial. ¿Está `python3 escena.py empezar`? ¿Están los comandos que mandaste con `guardar.py`?
5. Mirá el hash del `sleep` original, con `ssh -p 2222 USUARIO@127.0.0.1 "sha256sum /usr/bin/sleep"`. No es el de tu copia: `escena.py` le agregó un renglón al azar al final, para que cada copia sea distinta. **Si no lo supieras**, ¿qué podrías decir de ese programa sabiendo solo que los hashes son distintos?
6. Escribí en papel o en un archivo tres entradas de bitácora, con las nueve columnas de la tercera lectura: la decisión de juntar antes de apagar, la acción de guardar el programa y algo que falta saber. Las dos primeras llevan motivo. Usá las horas de `recoleccion.csv`.

**Para retomar:** guardá lo que marcaste y las tres entradas. Seguí con la parte 6.

## 6. Reiniciar y mirar qué quedó (30 min)

1. Releé tu tabla. ¿Cambiarías alguna predicción? Anotalo aparte: la copia de antes ya no se toca.
2. **Con máquina virtual**, entrá y reiniciala con `sudo systemctl reboot`. Si tu cuenta no puede usar `sudo`, usá la opción de apagado por ACPI del menú de VirtualBox, que le pide que se apague bien, y encendela de nuevo. **No la cortes de golpe:** es otra prueba, con otro resultado. Esperá a que vuelva.
3. Buscá los cinco rastros. No hay máximo:

   ```sh
   python3 guardar.py despues conexiones.txt "ss -tnp"
   python3 guardar.py despues procesos.txt "TZ=UTC0 ps -eo pid,ppid,user,lstart,args"
   python3 guardar.py despues carpeta.txt "ls -la ~/totoral-escena"
   python3 guardar.py despues nota.txt "cat /tmp/totoral-nota.txt"
   python3 guardar.py despues registro.txt "journalctl -t totoral --utc -o short-iso --no-pager"
   python3 guardar.py despues cuaderno
   ```

   `~/totoral-escena` es la carpeta donde estaba el programa antes de que se borrara. No uses el PID de antes: después de reiniciar, ese número puede ser de otro proceso.

   **Con salidas guardadas:** los mismos archivos ya están en `trabajo/despues/`.
4. Leé cada archivo y completá `quedo` en `trabajo/tabla.csv`, con `sí` o `no`. Que un comando falle no alcanza para poner `no`: leé **por qué** falló.
5. Comprobá:

   ```sh
   python3 revisar.py despues
   ```

   `FALLA` hay que arreglarlo. `mirá` marca una predicción distinta de lo que pasó: no es un error de la entrega. Escribí qué la explica.
6. Contestá:
   - Si `copia-sleep` hubiera terminado solo mientras mirabas, ¿qué otros dos rastros se iban con él?
   - Escribí tres cosas que ya nadie va a poder saber porque no se copió la memoria.
7. **Con máquina virtual**, borrá la escena: entrá y corré `python3 escena.py terminar`.

**Para retomar:** guardá `trabajo/` y tus respuestas.

## 7. Ocho minutos (20 min)

En papel y **sin ayuda**. Caso ficticio.

Un club de remo reserva los botes con un servidor alquilado. A las 14:52 UTC, Delfina ve en ese servidor un programa que nadie reconoce, y su archivo ya no está. El proveedor lo va a reiniciar a las 15:00 y no lo puede postergar. Después, el servidor vuelve a arrancar solo.

El club tiene una ficha del servidor, comprobada el mes pasado:

- `/tmp` está en el disco. Al arrancar, se vacía.
- El journal está configurado para guardarse solo en memoria.
- La aplicación de reservas tiene su propio registro. Cada renglón se copia en el momento a otra computadora.

Esto es lo que Delfina podría juntar. Va de a una cosa por vez:

| | Qué | Minutos |
| --- | --- | --- |
| A | Una copia completa del disco | 40 |
| B | Los mensajes del journal | 2 |
| C | Un archivo de `/tmp` que creó ese programa | 1 |
| D | El registro de la aplicación de reservas | 3 |
| E | La lista de procesos | 1 |
| F | El programa borrado, que sigue corriendo | 2 |
| G | La lista de conexiones | 1 |

1. ¿Qué junta y en qué orden? Escribí un motivo para cada cosa que entra y para cada una que queda afuera.
2. ¿Qué cambió la ficha en tu decisión? Nombrá algo que entra gracias a ella y algo que puede esperar gracias a ella.
3. A las 15:10, el servidor ya arrancó y todo parece normal. Escribí dos cosas que lo juntado **no** permite afirmar.

**Para retomar:** guardá las tres respuestas antes de abrir la solución.
