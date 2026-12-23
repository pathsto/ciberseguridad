# Un servicio propio y su tabla de casos

La práctica suma 158 minutos en siete partes. Podés cortar al terminar cualquiera: la nota «Para retomar» dice qué guardar. Si la hacés en dos sesiones, el mejor corte es al final de la parte 3.

**Ayuda permitida: documentación** en las partes 1 a 5: los textos de la clase, el README del laboratorio y las páginas de manual. Sirve para buscar cómo se usa algo, no para que te den el resultado. En la parte 6, **sin ayuda**. Todo es gratis y sin cuenta en ningún sitio.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

**Elegí una vía** y anotala:

- **Máquina virtual:** una propia, con Debian 13 y `sudo`. Hacés todo.
- **Contenedor:** el del README del laboratorio, con los mismos comandos. Al salir se borra todo: llevá tus notas afuera y, si lo cerraste, al volver repetí los pasos 3 a 5 de la parte 1.
- **Sin instalar nada:** escribís las mismas tablas y predicciones y las comparás con los listados del final. Junto a cada resultado anotá «leído», no «ejecutado».

No abras los listados antes de escribir tu predicción. Las otras dos vías no los necesitan.

**Qué se toca.** Vas a crear un solo archivo en `/etc/pam.d/`, con un nombre que ningún programa usa, y una cuenta inventada. **No cambies ningún otro archivo de esa carpeta**: `common-auth`, `login`, `sudo` y `sshd` deciden cómo entrás vos. No lo hagas en una computadora que use otra persona.

## 1. Un servicio que no usa nadie (25 min)

1. Con la máquina virtual apagada, sacá una snapshot. En el contenedor no hace falta.
2. Conseguí el laboratorio. Para el contenedor, o para usar `check.py` sin instalar nada, bajá y descomprimí [este archivo](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip), entrá en `tramos/seguridad-sistemas/labs/02-reglas-de-ingreso` y seguí el README. En la máquina virtual:

   ```sh
   sudo apt install pamtester wget unzip
   wget https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip
   unzip -q main.zip
   cd ciberseguridad-main/tramos/seguridad-sistemas/labs/02-reglas-de-ingreso
   ```

   `pamtester` es un programa chico que hace de «programa que deja entrar»: le pregunta a PAM y muestra la respuesta. No abre ninguna sesión.
3. Anotá cómo está la carpeta ahora: `ls /etc/pam.d > ~/antes.txt`.
4. Creá la cuenta inventada `ensayo`:

   ```sh
   sudo useradd --no-create-home --shell /usr/sbin/nologin ensayo
   sudo passwd ensayo
   ```

   El primer comando la crea sin carpeta propia y con `nologin` en lugar de una terminal: aunque alguien acierte la contraseña, no abre una sesión de comandos. El segundo le pone una contraseña. Inventá una larga que no uses en ningún lado. Al escribirla no se ve nada: es normal.
5. Mirá el primer archivo con `cat -n servicios/1-basico`, que numera las líneas, y copialo como servicio de práctica:

   ```sh
   sudo cp servicios/1-basico /etc/pam.d/practica-pam
   ls -l /etc/pam.d/practica-pam
   ```

   Tiene que ser de `root`, y las demás cuentas no tienen que poder escribirlo. ¿Qué podría hacer quien pudiera?
6. Si algo sale mal, `sudo rm /etc/pam.d/practica-pam` deja la carpeta como estaba. Anotalo en tu registro.

**Para retomar:** guardá tu registro y la contraseña de `ensayo`.

## 2. Dos lecturas en inglés (25 min)

1. En [pam.d(5)](https://manpages.debian.org/trixie/libpam-runtime/pam.d.5.en.html), leé desde «For the simple (historical) syntax» hasta `optional`. *Stack* es la lista de reglas de un tipo. Contestá:
   - ¿Qué palabras dicen que `required` no corta enseguida?
   - ¿Qué condición le pone la página a `sufficient` para que corte?
   - Más abajo está la equivalencia entre cada palabra y su forma con corchetes. ¿En qué se diferencian las de `required` y `requisite`?
2. En [crypt(5)](https://manpages.debian.org/trixie/libcrypt-dev/crypt.5.en.html), leé los tres primeros párrafos de «FORMAT OF HASHED PASSPHRASES» y la sección «yescrypt». Contestá:
   - ¿Cuáles son las cuatro partes, en orden?
   - ¿Qué dice la página de usar yescrypt para contraseñas nuevas?
3. Mirá el renglón de tu cuenta:

   ```sh
   sudo getent shadow ensayo
   ```

   Marcá método, parámetros, sal y resultado. ¿Qué dato es el octavo y qué valor tiene?
4. **La predicción.** Vas a ponerle a `ensayo` **la misma** contraseña otra vez, con `sudo passwd ensayo`. ¿Qué partes del hash van a cambiar? Hacelo y compará.

Sin instalar: **listado A**.

No copies ese renglón en tu entrega. Es de una cuenta inventada, y conviene acostumbrarse.

**Para retomar:** guardá las respuestas, sin el hash.

## 3. Tres casos (25 min)

`pamtester` lleva el servicio, la cuenta y qué preguntar. `authenticate` recorre las reglas `auth`, y `acct_mgmt`, las `account`. Si la primera falla, no hace la segunda:

```sh
sudo pamtester practica-pam ensayo authenticate acct_mgmt
```

Va con `sudo` porque hay que leer `/etc/shadow`.

1. **La tabla, antes de probar.** Con `servicios/1-basico` a la vista, completá las tres primeras columnas:

   | Caso | ¿Entra? | Línea que decide | Qué contestó | ¿Coincide? |
   | --- | --- | --- | --- | --- |
   | 1. Contraseña correcta | | | | |
   | 2. Contraseña incorrecta | | | | |
   | 3. Cuenta vencida, contraseña correcta | | | | |
   | 4. Cuenta vencida, contraseña incorrecta | | | | |

2. Probá los casos 1 y 2. Entra solo si aparecen los dos renglones, `successfully authenticated` y `account management done.`. Copiá el mensaje exacto de cada caso.
3. Vencé la cuenta y mirá cómo quedó. `1` es el 2 de enero de 1970, una fecha que ya pasó:

   ```sh
   sudo usermod --expiredate 1 ensayo
   sudo chage -l ensayo
   ```

4. Probá los casos 3 y 4. En el 3, ¿qué preguntas contestó bien PAM y en cuál se cortó?
5. Repetí el caso 3 sin la segunda pregunta: `sudo pamtester practica-pam ensayo authenticate`. ¿Qué podría pasar con un programa que se olvide de hacerla?
6. Sacale la fecha con `sudo usermod --expiredate '' ensayo` y comprobá que vuelve a entrar.

Si escribís mal el nombre del servicio, `pamtester` no avisa: PAM usa las reglas de `/etc/pam.d/other` y podés estar probando otra cosa. Ante un resultado raro, revisá primero el nombre.

Sin instalar: **listado B**.

**Para retomar:** guardá la tabla completa.

## 4. Tres fallos (35 min)

1. Poné el segundo archivo y mirá sus líneas:

   ```sh
   sudo cp servicios/2-con-bloqueo /etc/pam.d/practica-pam
   cat -n /etc/pam.d/practica-pam
   ```

2. Leé la frase de «DESCRIPTION» en [pam_faillock(8)](https://man7.org/linux/man-pages/man8/pam_faillock.8.html) que empieza con «This module maintains». Dice «more than deny». Según esa frase, con `deny=3`, ¿la contraseña correcta entra después de tres fallos? Anotalo.
3. Este comando muestra los fallos anotados de una cuenta. Cada uno que cuenta termina en `V`, de válido:

   ```sh
   sudo faillock --user ensayo
   ```

4. **Dos fallos.** Predecí y después probá, en este orden: dos contraseñas incorrectas, los fallos anotados, la contraseña correcta, los fallos anotados. ¿Qué línea los borró?
5. **Tres fallos.** Sumá estos casos a tu tabla, con predicción y línea, y probalos seguidos, en menos de diez minutos:

   | Caso | ¿Entra? | Línea que decide | Qué contestó | ¿Coincide? |
   | --- | --- | --- | --- | --- |
   | 5. Tercera contraseña incorrecta seguida | | | | |
   | 6. Después de esos tres fallos, la correcta | | | | |
   | 7. Después, otra incorrecta | | | | |

   Compará los mensajes del 5 y del 6. ¿Cuántos fallos quedan anotados después del 7? ¿Tenía razón la frase del manual?
6. **`requisite`.** Con la cuenta todavía bloqueada, abrí el archivo con `sudo nano /etc/pam.d/practica-pam` y cambiá `required` por `requisite` en la línea 1. Predecí qué va a ser distinto en la pantalla y probá. Si no aparece el aviso de bloqueo, ya pasaron los diez minutos: fallá tres veces más y repetí la prueba. Después volvé a copiar `servicios/2-con-bloqueo`.
7. **Liberar.** Se libera sola a los diez minutos del último fallo. A mano:

   ```sh
   sudo faillock --user ensayo --reset
   ```

   Comprobá que entra. ¿Hizo falta cambiar la contraseña?

No corras `acct_mgmt` solo en esta parte. La línea 5 borra los fallos sin mirar si antes hubo una contraseña correcta, y te va a cambiar la cantidad de fallos anotados.

Sin instalar: **listado C**.

**Para retomar:** guardá la tabla. Dejá la cuenta liberada.

## 5. Las dos primeras, al revés (18 min)

1. Editá el servicio y poné la línea 2, la de `pam_unix.so`, arriba de la 1. No cambies nada más. Comprobalo con `cat -n`.
2. **La predicción.** Numerá las líneas como quedaron ahora:

   | Caso | ¿Entra? | Línea que decide | Qué contestó | ¿Coincide? |
   | --- | --- | --- | --- | --- |
   | 8. Contraseña incorrecta, sin fallos | | | | |
   | 9. Dos incorrectas más, y otra después de esos tres fallos | | | | |
   | 10. Después, la correcta | | | | |

3. Probalos en orden y mirá los fallos anotados después del 9 y después del 10.
4. ¿Cuál de los tres muestra el problema? Si solo hubieras probado los otros dos, ¿qué habrías creído? ¿Contra quién deja de servir el bloqueo?
5. `check.sh` lee tu archivo y sigue las reglas en papel, sin correr ningún módulo. Predecí si va a marcar algo y corré `bash check.sh`. Después volvé a copiar `servicios/2-con-bloqueo` y correlo otra vez.

Sin instalar: **listado D**.

**Para retomar:** guardá la tabla. Dejá puesto `servicios/2-con-bloqueo` y la cuenta liberada.

## 6. El borrador (25 min)

**Sin ayuda.** No corras nada hasta el punto 4.

Úrsula recibió este archivo para la computadora del horno. Está en `servicios/borrador`:

```text
1  auth     required       pam_faillock.so preauth deny=3 unlock_time=600
2  auth     sufficient     pam_unix.so
3  account  required       pam_unix.so
```

Quien lo escribió dejó tres frases:

- **a.** «Probé con mi contraseña y entré: las reglas de ingreso andan.»
- **b.** «Lo único que falta es que se anoten los fallos.»
- **c.** «Si el programa hace las dos preguntas, una cuenta vencida no entra, escriba lo que escriba.»

1. Hacé tu propia tabla de casos. Decidí cuáles hacen falta: no te los doy.
2. Escribí tu dictamen de cada frase: correcta, equivocada o sin sustento, y qué línea lo muestra.
3. Escribí en papel el archivo corregido. **El pedido:** entra la contraseña correcta y no entra una incorrecta; no entra una cuenta vencida; tres fallos en 15 minutos bloquean diez minutos y después se libera sola; un ingreso bueno borra los fallos anteriores.
4. En la máquina virtual o en el contenedor, copiá el borrador como servicio de práctica y probá los casos de tu tabla. **No lo copies con otro nombre.** Después poné tu versión corregida, corré `bash check.sh` y repetí las pruebas con `pamtester`.

Si `check.sh` marca `REVISAR`, el renglón dice qué caso falla: seguilo línea por línea en tu archivo. Si dice que no puede evaluarlo, nombra la línea.

Sin instalar: hacé los puntos 1 a 3 y compará con el **listado E**. Si tenés Python 3, `python3 check.py miarchivo` revisa tu versión en cualquier sistema.

## 7. Dejar todo como estaba (5 min)

```sh
sudo rm /etc/pam.d/practica-pam
sudo faillock --user ensayo --reset
sudo userdel ensayo
ls /etc/pam.d | diff ~/antes.txt -
```

El último no tiene que mostrar nada. Hacelo también si cortás la práctica y no pensás volver: `ensayo` es una cuenta con contraseña. En el contenedor alcanza con `exit`.

## Qué entregás

- tu vía;
- las respuestas de la parte 2, sin ningún hash;
- la tabla de los diez casos, con lo previsto, lo observado y la línea que decidió;
- en qué intento se bloqueó, qué cambió con `requisite` y cómo se libera;
- qué dejó pasar el cambio de orden;
- tu tabla de la parte 6, el dictamen de las tres frases y tu archivo corregido;
- para una de tus respuestas, algo que tu evidencia no demuestra.

## Listados guardados

Salen de la práctica corrida en Debian 13 al armar el contenedor del laboratorio, el 23 de diciembre de 2026, con Linux-PAM 1.7.0. La cuenta y su contraseña son inventadas. La contraseña llegó por un archivo: por eso el mensaje queda pegado a `Password:`. En tu terminal baja un renglón.

**Listado A.** El renglón de `ensayo`, y otra vez después de ponerle la misma contraseña:

```text
ensayo:$y$j9T$NlXh0wRg3.lCQ9yPqcFxO/$qa33hVNyns4ELVnrH9hEt5V1BmcJIdiNW879/Waf3OB:20810:0:99999:7:::
ensayo:$y$j9T$KBulgK9XuTwRa5JUqFSzi/$eGJXpG6jG4kiYBe5nXpYjtOo9p1mla81iSLHeNpQwE/:20810:0:99999:7:::
```

**Listado B.** Los cuatro casos usan el mismo comando. Correcta e incorrecta:

```text
$ sudo pamtester practica-pam ensayo authenticate acct_mgmt
Password: pamtester: successfully authenticated
pamtester: account management done.

$ sudo pamtester practica-pam ensayo authenticate acct_mgmt
Password: pamtester: Authentication failure
```

Después de vencer la cuenta, recortado:

```text
$ sudo chage -l ensayo
Account expires                                         : Jan 02, 1970
```

Con la cuenta vencida, la correcta, una incorrecta y la correcta sin la segunda pregunta:

```text
$ sudo pamtester practica-pam ensayo authenticate acct_mgmt
Password: pamtester: successfully authenticated
Your account has expired; please contact your system administrator.
pamtester: User account has expired

$ sudo pamtester practica-pam ensayo authenticate acct_mgmt
Password: pamtester: Authentication failure

$ sudo pamtester practica-pam ensayo authenticate
Password: pamtester: successfully authenticated
```

**Listado C.** Dos incorrectas, los fallos y la correcta. Al final de esta tanda no quedaba ningún fallo anotado:

```text
$ sudo pamtester practica-pam ensayo authenticate acct_mgmt
Password: pamtester: Permission denied
$ sudo pamtester practica-pam ensayo authenticate acct_mgmt
Password: pamtester: Permission denied
$ sudo faillock --user ensayo
ensayo:
When                Type  Source                                           Valid
2026-12-23 19:53:32 SVC   practica-pam                                         V
2026-12-23 19:53:34 SVC   practica-pam                                         V
$ sudo pamtester practica-pam ensayo authenticate acct_mgmt
Password: pamtester: successfully authenticated
pamtester: account management done.
```

La tercera incorrecta seguida, los fallos, la correcta y otra incorrecta:

```text
$ sudo pamtester practica-pam ensayo authenticate acct_mgmt
Password: pamtester: Permission denied
$ sudo faillock --user ensayo
ensayo:
When                Type  Source                                           Valid
2026-12-23 19:53:37 SVC   practica-pam                                         V
2026-12-23 19:53:39 SVC   practica-pam                                         V
2026-12-23 19:53:41 SVC   practica-pam                                         V

$ sudo pamtester practica-pam ensayo authenticate acct_mgmt
The account is locked due to 3 failed logins.
(10 minutes left to unlock)
Password: pamtester: Authentication failure

$ sudo pamtester practica-pam ensayo authenticate acct_mgmt
The account is locked due to 3 failed logins.
(10 minutes left to unlock)
Password: pamtester: Authentication failure
```

Después de esa última seguían anotados los mismos tres. Con `requisite` en la línea 1, la correcta; y después de liberar, otra vez con el archivo original:

```text
$ sudo pamtester practica-pam ensayo authenticate acct_mgmt
The account is locked due to 3 failed logins.
(10 minutes left to unlock)
pamtester: Authentication failure

$ sudo faillock --user ensayo --reset
$ sudo pamtester practica-pam ensayo authenticate acct_mgmt
Password: pamtester: successfully authenticated
pamtester: account management done.
```

**Listado D.** Con las dos primeras al revés, una incorrecta. Después de otras dos, los fallos y una incorrecta más:

```text
$ sudo pamtester practica-pam ensayo authenticate acct_mgmt
Password: pamtester: Permission denied

$ sudo faillock --user ensayo
ensayo:
When                Type  Source                                           Valid
2026-12-23 19:54:06 SVC   practica-pam                                         V
2026-12-23 19:54:08 SVC   practica-pam                                         V
2026-12-23 19:54:10 SVC   practica-pam                                         V
$ sudo pamtester practica-pam ensayo authenticate acct_mgmt
Password: The account is locked due to 3 failed logins.
(10 minutes left to unlock)
pamtester: Authentication failure
```

La correcta, y los fallos:

```text
$ sudo pamtester practica-pam ensayo authenticate acct_mgmt
Password: pamtester: successfully authenticated
pamtester: account management done.
$ sudo faillock --user ensayo
ensayo:
When                Type  Source                                           Valid
```

`check.sh` con ese archivo, solo los renglones marcados:

```text
$ bash check.sh
REVISAR  tres fallos y la correcta al minuto: tenía que quedar afuera
REVISAR  tres fallos y la correcta a los 9 minutos: tenía que quedar afuera
REVISAR  tres fallos repartidos en 12 minutos y la correcta: tenía que quedar afuera

3 para revisar.
```

**Listado E.** El borrador, con una contraseña **incorrecta**, y los fallos anotados después:

```text
$ sudo pamtester practica-pam ensayo authenticate acct_mgmt
Password: pamtester: successfully authenticated
pamtester: account management done.
$ sudo faillock --user ensayo
ensayo:
When                Type  Source                                           Valid
```

`check.sh` con el borrador, solo los renglones marcados:

```text
$ bash check.sh
REVISAR  una contraseña incorrecta: tenía que quedar afuera
REVISAR  tres fallos y la correcta al minuto: tenía que quedar afuera
REVISAR  tres fallos y la correcta a los 9 minutos: tenía que quedar afuera
REVISAR  tres fallos repartidos en 12 minutos y la correcta: tenía que quedar afuera

4 para revisar.
```
