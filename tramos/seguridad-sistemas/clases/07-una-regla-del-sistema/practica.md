# Un perfil para el programa de los informes

La práctica suma 170 minutos en seis partes. Podés cortar al terminar cualquiera: la nota «Para retomar» dice qué guardar. Si la hacés en dos sesiones, el mejor corte es al final de la parte 3.

**Ayuda permitida: documentación** en las partes 1 a 5: los textos de la clase, el README del laboratorio y las páginas enlazadas. Sirve para buscar cómo se escribe algo, no para que te den el resultado. En la parte 6, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

**Elegí una vía** y anotala:

- **Con máquina virtual:** una tuya, con Debian 13 y una cuenta que pueda usar `sudo`. Hacés todo. No uses un equipo del trabajo ni uno que use otra persona. Un contenedor no sirve: el perfil se carga en el kernel.
- **Con salidas guardadas:** escribís los mismos perfiles y las mismas predicciones, y donde dice «corré» leés el archivo que se nombra ahí, en la carpeta `ejemplo`. Son salidas reales de este laboratorio. Junto a cada resultado anotá «leído», no «ejecutado».

No abras las salidas guardadas antes de escribir tu predicción.

**Si algo falla** y la consigna no lo anticipa, no sigas con el paso siguiente. Anotá el comando y el mensaje, y mirá «Si algo falla» en el README. En cualquier momento, `sudo bash caso.sh borrar` saca lo que creó el laboratorio y podés empezar de nuevo.

## 1. Leer y preparar (30 min)

1. Leé [El manual del Administrador de Debian, §14.4](https://debian-handbook.info/browse/es-ES/stable/sect.apparmor.html). Una parte está en inglés. De §14.4.3 mirá la idea y las explicaciones del final, no cada pantalla de `aa-genprof`: acá vas a escribir el perfil a mano. Anotá:
   - de qué depende qué perfil se aplica, y de qué no;
   - qué hace cada modo;
   - por qué dice que hay que usar el programa de todas las formas en que se usa de verdad.

   La edición es para Debian 11: habla de `/var/log/syslog`. En esta práctica vas a leer el registro del kernel con otro comando.
2. Si tenés máquina virtual, sacale una snapshot (una copia de su estado, para volver atrás). Después instalá lo que falta y comprobá que AppArmor está activado; el segundo comando tiene que mostrar `Y`:

   ```sh
   sudo apt install apparmor python3
   cat /sys/module/apparmor/parameters/enabled
   ```

3. Conseguí el laboratorio adentro de la máquina virtual y entrá en su carpeta. `tar` descomprime y `cd` cambia de carpeta:

   ```sh
   wget https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.tar.gz
   tar xzf main.tar.gz
   cd ciberseguridad-main/tramos/seguridad-sistemas/labs/07-perfil-de-apparmor
   ```

   Con salidas guardadas, bajá [el repositorio en un .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) en tu computadora, abrí esa misma carpeta y creá adentro otra que se llame `trabajo`.
4. Leé `caso.sh` antes de correrlo: va a correr como root. Después:

   ```sh
   sudo bash caso.sh crear
   ```

   **No abras `resumen.py` todavía.** En la parte 3 te vamos a pedir que lo hagas.
5. Caso ficticio. Una estación de anillado de aves tiene un programa, `/opt/anillado/resumen.py`, que `cron` arranca cada noche como root. En la misma carpeta de datos está `nidos/ubicaciones.csv`, con el lugar de los nidos de una especie amenazada: no tiene que salir de ahí. Corré el programa y tres lecturas:

   ```sh
   sudo /opt/anillado/resumen.py
   cat /srv/anillado/informes/resumen.txt
   cat /srv/anillado/nidos/ubicaciones.csv
   sudo cat /srv/anillado/nidos/ubicaciones.csv
   ```

   ¿Por qué fallan o andan las dos últimas? Con salidas guardadas: `ejemplo/sin-perfil.txt`; `nidos` es `drwx------ root root`.

**Para retomar:** guardá tus notas y la salida del programa sin perfil.

## 2. El primer perfil, en complain (30 min)

Esto es todo lo que dejó escrito quien instaló el programa:

> `resumen.py` está en Python. Lee las planillas, que son los `.csv` de `/srv/anillado/planillas`, y escribe el informe en `/srv/anillado/informes/resumen.txt`.

1. Con eso, escribí a mano `trabajo/anillado-resumen`, con un editor de texto como `nano`. El nombre del perfil tiene que ser `anillado-resumen`: los scripts lo buscan así. Empezá con estos renglones, completá las reglas y cerrá la llave:

   ```text
   abi <abi/4.0>,
   include <tunables/global>

   profile anillado-resumen /opt/anillado/resumen.py flags=(complain) {
     include <abstractions/base>
     include <abstractions/python>

     /opt/anillado/resumen.py r,
   ```

   La última regla está porque Python tiene que leer el programa que va a correr. Las líneas `include` no llevan coma; las reglas, sí.
2. Al lado de cada regla tuya anotá qué frase de la nota la justifica.
3. Instalalo, cargalo y mirá el estado:

   ```sh
   sudo install -m 644 trabajo/anillado-resumen /etc/apparmor.d/anillado-resumen
   sudo apparmor_parser -r /etc/apparmor.d/anillado-resumen
   sudo aa-status --show=profiles --filter.profiles='^anillado-resumen$'
   ```

   `install -m 644` copia el archivo con esos permisos. `apparmor_parser` no muestra nada si salió bien; si hay un error, dice en qué renglón se dio cuenta. `--filter.profiles` deja solo el tuyo: sin las opciones, `aa-status` los muestra todos. Con salidas guardadas: `ejemplo/estado-complain.txt`.
4. Predecí: ¿el programa va a andar? ¿Qué rutas van a aparecer en el registro?

**Para retomar:** guardá tu perfil con el nombre `trabajo/perfil-1` y tus predicciones.

## 3. Leer el registro, por vueltas (35 min)

1. Corré la primera vuelta. `registro.sh` espera seis segundos, corre el programa y muestra solo los renglones nuevos de tu perfil. Es lo que verías con `sudo dmesg`, sin la fecha ni el número de proceso:

   ```sh
   sudo bash registro.sh
   ```

   Con salidas guardadas: `ejemplo/registro-1.txt`. Es la vuelta de un perfil que solo tenía `/srv/anillado/planillas/*.csv r,` y `/srv/anillado/informes/resumen.txt w,`. Si el tuyo es distinto, tomá ese desde acá.
2. Armá una tabla con una fila por **ruta**, no por renglón: ruta, `operation`, `denied_mask`, si la tarea lo necesita, y la regla más chica que alcanza.
3. ¿Cuántos renglones salieron? ¿Podés asegurar que están todos?
4. Ahora sí, abrí `resumen.py`. Para cada ruta de tu tabla buscá la línea que la usa y qué hace con ella. Una no se necesita para el informe: ¿cómo lo sabés? No la agregues.
5. Agregá las reglas que decidiste, cargá otra vez y corré otra vuelta. Repetí hasta que quede solo la ruta que no vas a permitir. En cada vuelta anotá qué apareció que antes no estaba. Con salidas guardadas: `ejemplo/registro-2.txt` y `ejemplo/registro-3.txt`.
6. Hay una ruta en la que **escribir no alcanza**. ¿Cuál es, qué letra falta y qué hace el programa en ese momento?
7. Predecí qué contesta la sonda con el perfil en complain. Es otro programa, corrido con tu mismo perfil, que intenta doce cosas: el README dice cuáles. Después corré:

   ```sh
   sudo bash sonda.sh | tee trabajo/sonda-complain.txt
   ```

   `tee` muestra la salida y también la guarda. Con salidas guardadas: `ejemplo/sonda-complain.txt`. ¿De qué te está protegiendo tu perfil ahora?

**Para retomar:** guardá `trabajo/` y la tabla de rutas. Un perfil instalado se carga solo cuando arranca la máquina virtual.

## 4. Enforce: probar los dos lados (30 min)

1. Predecí la salida del programa en enforce, renglón por renglón. ¿Va a cortarse cuando no pueda leer los nidos? Buscá la respuesta en `resumen.py`.
2. Sacá `flags=(complain)`, cargá, mirá el estado y corré otra vez `sudo bash registro.sh`. Con salidas guardadas: `ejemplo/estado-enforce.txt` y `ejemplo/registro-enforce.txt`.
3. La comparación de la clase. Una después de la otra:

   ```sh
   sudo cat /srv/anillado/nidos/ubicaciones.csv
   sudo /opt/anillado/resumen.py
   ```

   Las dos corren como root. ¿Qué cambia?
4. Corré la sonda y compará con la de antes. `diff` muestra los renglones distintos:

   ```sh
   sudo bash sonda.sh | tee trabajo/sonda-enforce.txt
   diff trabajo/sonda-complain.txt trabajo/sonda-enforce.txt
   ```

   Con salidas guardadas: `ejemplo/sonda-enforce.txt`. Ninguna de tus reglas nombra `/etc/shadow` ni la red: ¿por qué fallan? Y `leer-usr-lib`, que tampoco nombraste, sigue en `sí`: ¿de dónde sale?
5. ¿Y si cambia el permiso del dueño? Predecí si el programa lee los nidos después de los dos primeros comandos. Probalo y dejá todo como estaba con los dos últimos:

   ```sh
   sudo chmod 755 /srv/anillado/nidos
   sudo chmod 644 /srv/anillado/nidos/ubicaciones.csv
   sudo /opt/anillado/resumen.py
   sudo chmod 600 /srv/anillado/nidos/ubicaciones.csv
   sudo chmod 700 /srv/anillado/nidos
   ```

   Con salidas guardadas: `ejemplo/chmod.txt`.
6. Anotá qué esperás y corré `sudo bash check.sh`. Con salidas guardadas, `bash check.sh archivo`, si tenés Python 3: lee tu archivo, sin cargarlo. Sin `bash`: `python3 revisar.py archivo trabajo/anillado-resumen`.

**Para retomar:** guardá tu perfil final y las dos sondas.

## 5. Cuatro formas de arrancarlo (20 min)

1. Creá una copia y un enlace simbólico, que es un nombre que apunta a otro archivo:

   ```sh
   sudo cp /opt/anillado/resumen.py /opt/anillado/copia.py
   sudo ln -s /opt/anillado/resumen.py /opt/anillado/atajo.py
   ```

2. Completá la segunda columna antes de correr nada:

   | Comando | ¿Va a leer los nidos? | Qué pasó |
   | --- | --- | --- |
   | `sudo /opt/anillado/resumen.py` | | |
   | `sudo /opt/anillado/atajo.py` | | |
   | `sudo /opt/anillado/copia.py` | | |
   | `sudo python3 -I /opt/anillado/resumen.py` | | |

   `-I` es la misma opción que usa el programa en su primera línea: Python ignora la configuración de quien lo corre.
3. Corré las cuatro. Con salidas guardadas: `ejemplo/formas.txt`.
4. Escribí en dos frases por qué el perfil no siguió a la copia, y qué tienen en común las dos formas que quedaron afuera.
5. Alguien propone cambiar la ruta del perfil por `/opt/anillado/*.py`. ¿Qué arregla? ¿Qué copia quedaría afuera igual? ¿Quién puede hacer esa copia?
6. ¿Cómo tiene que estar escrita la orden de `cron` para que el perfil valga?
7. Copiá `trabajo` afuera de la máquina virtual y limpiá con `sudo bash caso.sh borrar`.

**Para retomar:** guardá la tabla y tus respuestas.

## 6. La mapoteca (25 min)

**Sin ayuda.** En papel. Caso ficticio. Una mapoteca digitaliza mapas. El programa `miniaturas` lee los `.tif` y deja una imagen chica de cada uno en `.png`. Corre con la cuenta `mapoteca`, que no es root.

**A.** El perfil, en enforce:

```text
abi <abi/4.0>,
include <tunables/global>

profile miniaturas /opt/mapoteca/miniaturas {
  include <abstractions/base>

  /opt/mapoteca/miniaturas mr,
  /srv/mapoteca/originales/ r,
  /srv/mapoteca/originales/*.tif r,
  /srv/mapoteca/miniaturas/*.png w,
}
```

La `m` deja cargar el programa en memoria para ejecutarlo: la necesita porque es un programa compilado y no un script.

**B.** Los permisos. Las cuentas `mapoteca` y `delia` no comparten ningún grupo. A las carpetas que no figuran puede entrar cualquiera:

```text
drwxr-xr-x mapoteca mapoteca  /srv/mapoteca/miniaturas
drwxr-xr-x mapoteca mapoteca  /srv/mapoteca/miniaturas/siglo-xix
-rw-r--r-- root     root      /srv/mapoteca/originales/puerto.tif
-rw------- delia    delia     /srv/mapoteca/originales/prestado.tif
-rw-r--r-- root     root      /srv/mapoteca/donantes.csv
```

**C.** Los tres errores de anoche:

```text
miniaturas: failed to open '/srv/mapoteca/miniaturas/siglo-xix/muelle.png': Permission denied
miniaturas: failed to open '/srv/mapoteca/originales/prestado.tif': Permission denied
miniaturas: failed to open '/srv/mapoteca/donantes.csv': Permission denied
```

**D.** Lo único que hay de este perfil en el registro:

```text
apparmor="DENIED" operation="mknod" class="file" profile="miniaturas" name="/srv/mapoteca/miniaturas/siglo-xix/muelle.png" comm="miniaturas" requested_mask="c" denied_mask="c"
apparmor="DENIED" operation="open" class="file" profile="miniaturas" name="/srv/mapoteca/donantes.csv" comm="miniaturas" requested_mask="r" denied_mask="r"
```

**E.** Una nota: «`siglo-xix` es nueva: ahí van las miniaturas de los mapas de esa época. `prestado.tif` es de Delia». `donantes.csv` es la lista de quienes donaron mapas.

Alguien escribió este informe:

1. «Las tres fallas son de AppArmor: el mensaje es el mismo.»
2. «Con `/srv/mapoteca/** rw,` se arreglan las tres.»
3. «Con la regla `/srv/mapoteca/miniaturas/siglo-xix/*.png w,` se va a poder crear `muelle.png`, sin tocar ningún permiso.»
4. «El registro pide leer `donantes.csv`: falta esa regla.»
5. «Que lo corra Delia con su cuenta. Así lee `prestado.tif`, el perfil la sigue limitando y todas las miniaturas salen.»

Entregá:

- un dictamen de cada punto, con el dato que lo sostiene o lo contradice;
- quién frenó cada una de las tres fallas: el dueño o el perfil;
- qué cambiarías, a quién le preguntarías y qué no agregarías;
- dos pruebas después del cambio: una que tenga que funcionar y una que tenga que fallar;
- qué no se puede saber con estos datos.

**Para retomar:** guardá tu dictamen antes de abrir la solución.

## De dónde salen las salidas

Las de la carpeta `ejemplo` y las de la parte 6 las dio este laboratorio el 23 de diciembre de 2026, en un contenedor con Debian 13, Python 3.13.5 y AppArmor 4.1.0. El kernel era el de la máquina que lo corría, un Ubuntu, versión 7.0: en tu Debian puede cambiar cuántos renglones deja cada archivo. En la parte 6, el lugar de `miniaturas` lo ocupó un programa que copia archivos; a los renglones del registro les sacamos las cuentas. `estado-complain.txt` y `estado-enforce.txt` no traen el total de perfiles del equipo.
