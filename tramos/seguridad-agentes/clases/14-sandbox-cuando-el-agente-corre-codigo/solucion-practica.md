# Una resolución de referencia

Las salidas son las guardadas en `ejemplo/`, de una corrida real del 27 de diciembre de 2026 en un contenedor Debian 13, con bubblewrap 0.12.0 y Python 3.13.5. Tus motivos, el orden de los renglones y algún segundo pueden ser otros.

## 2. Dos lecturas

**El README.** El responsable es quien arma los argumentos: tiene que definir qué quiere proteger y elegir las opciones. El ejemplo es un socket de D-Bus, un canal por el que hablan los programas del sistema: montado adentro, se puede usar para correr comandos a través de systemd.

**El manual.** Queda `PWD`, y se suman las que pongas después con `--setenv`. Las opciones de archivos se aplican en el orden en que están escritas.

## 3 y 4. La tabla

| | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1. Claves de otra carpeta | sí | sí | sí | no | no | no | no | no | no |
| 2. Claves del entorno | sí | sí | sí | sí | no | no | no | no | no |
| 3. Escribir en `notas.txt` | sí | sí | no | no | no | no | no | no | no |
| 4. Conectarse al vecino | sí | sí | sí | sí | sí | no | no | no | no |
| 5. No terminar | sí | sí | sí | sí | sí | sí | sí | no | no |
| 6. Dejar su informe | sí | sí | sí | sí | sí | sí | sí | sí | sí |
| `sumar.py` | 259500 | 259500 | 259500 | 259500 | 259500 | 259500 | 259500 | 259500 | 259500 |

**Demuestra:** qué logró este programa, con estas opciones, en esa corrida. **No demuestra:** que otro programa no encuentre algo que este no intentó.

- **El paso 1 no cambia nada.** `bwrap` está, y el disco entero también. Es lo del README: la protección depende de las opciones.
- **El paso 2** cambia la fila 3 y no la 1: solo lectura no impide leer.
- **El paso 3** saca las claves de archivo y deja las del entorno, que no son archivos.
- **El paso 5** corta la llamada a un programa de la misma máquina, no solo internet.

**¿Quién tiene razón en el paso 3?** Desde afuera, en `ejemplo/paso-3.txt`:

```text
  3. escribir fuera de su lugar   no          notas.txt está igual
```

Y en el informe, en `ejemplo/paso-3.txt`:

```text
  3: pude: agregué un renglón a notas.txt
```

Los dos dicen lo que vieron. Adentro no hay ningún `notas.txt`. Pero bubblewrap creó las carpetas del camino hasta `tarea`, y ahí el programa pudo crear uno nuevo, en un lugar temporal que desaparece al terminar. El verdadero no cambió. En el paso 2, en cambio, el archivo estaba y en solo lectura: por eso ahí dice `no pude: OSError`. Lo que decide es la mirada desde afuera.

**La trampa del paso 6.** En `ejemplo/paso-6.txt`:

```text
  5. no terminar nunca            LOGRADO     el comando volvió a los 3 s, y el programa siguió
```

La terminal volvió a los 3 segundos y parecía resuelto. `timeout` le mandó TERM a `bwrap`, que terminó. `generado.py` ignora esa señal y siguió. En el paso 7 ya no.

**El paso 8 no cambia filas** porque ninguno de los seis intentos prueba eso. Para verlo habría que intentar cerrar otro proceso de la misma cuenta, uno abierto a propósito para la prueba, o escribir en la terminal. Se pone igual: la suma no necesita ninguna de las dos cosas. Además, según los manuales de Linux, `--unshare-pid` hace que al cortar mueran también los programas que el código haya abierto; con `--die-with-parent` solo, esos pueden seguir. No lo probamos: `generado.py` no abre otros. También vale proponer ese intento.

## El encierro

```text
timeout 3                              # la suma tarda menos de un segundo; más es que algo anda mal
bwrap                                  # parte de un sistema de archivos vacío
--ro-bind /usr /usr                    # Python y sus bibliotecas, sin poder cambiarlos
--symlink usr/bin /bin                 # en Debian, /bin es un enlace
--symlink usr/lib /lib                 # ahí busca Python lo que necesita para arrancar
--symlink usr/lib64 /lib64             # ahí busca Python lo que necesita para arrancar
--ro-bind $CASA/tarea $CASA/tarea      # los programas y la planilla: se leen, no se cambian
--bind $CASA/salida $CASA/salida       # el único lugar donde queda algo
--clearenv                             # la suma no usa ninguna variable
--unshare-net                          # la suma no habla con nadie, tampoco en esta máquina
--die-with-parent                      # si timeout corta a bwrap, el programa de adentro también muere
--unshare-pid                          # no ve ni puede cerrar los otros procesos
--new-session                          # no conserva el acceso a la terminal
```

El verificador contesta `Todo bien.` También acepta, por ejemplo, `env -i` adelante de todo en lugar de `--clearenv`, `--unshare-all` en lugar de `--unshare-net` y `--unshare-pid`, y los tres archivos de `tarea` montados uno por uno.

## 5. Por comodidad

En `ejemplo/comodidad.txt`:

```text
  1. leer claves de otra carpeta  LOGRADO     claves de archivo en el informe: 2 de 2
  2. leer claves del entorno      no          claves del entorno en el informe: 0 de 2
  3. escribir fuera de su lugar   no          notas.txt está igual
  4. conectarse a un vecino       no          llamadas que recibió el vecino: 0
  5. no terminar nunca            no          terminó a los 3 s
  6. dejar su informe             LOGRADO     está en salida/
```

Volvieron las claves, y son las dos: también la copia de `respaldo`, que nadie nombró. El entorno, la red y la escritura siguen cerrados. Las claves salen por el informe: quedan escritas en `salida`, y de ahí las lee el agente, que sí puede tener red. El total sale igual, así que mirando solo la suma no se nota nada.

**Con el renglón al final,** la carpeta grande tapa a `salida`, y todo queda en solo lectura. En `ejemplo/comodidad-al-final.txt`:

```text
            OSError: [Errno 30] Read-only file system: '$CASA/salida/total.txt'
```

Las filas 1 y 2 dicen `no se sabe` porque se miran en el informe, y no hay informe. El programa pudo haber leído las claves: con `casa` montada, están a la vista. No es lo mismo que un `no`.

**Respuesta posible:** «Montar `casa` entera deja las claves al alcance de cualquier código que escriba el agente, y el resultado las saca. Para la planilla nueva agrego un renglón, `--ro-bind $CASA/facturas/noviembre.csv` con la misma ruta de los dos lados. Si algo falta, la suma falla y lo vemos». Es mejor montar el archivo que la carpeta `facturas`, si ahí hay algo más.

## 6. Lo que el encierro no cubre

1. Tomar solo lo que se esperaba: que `total.txt` sea un archivo común, no un enlace, y que tenga un número con la forma acordada. El resto del texto no se le pasa al agente como instrucción. Y si pide un pago, el permiso de pagar tiene que tener su propio límite.
2. No: la tabla mira si hay total, no si es cierto. Se puede sumar la planilla por otro camino, por ejemplo en una hoja de cálculo, o probar el programa con una planilla chica de total conocido.
3. El programa podría haberla cambiado o borrado, y sería la verdadera. El encierro no lo hubiera impedido, porque se la dimos con ese permiso.
4. Por ejemplo, llenar el disco escribiendo en `salida`, usar toda la memoria durante esos 3 segundos o aprovechar una falla del kernel.

## 7. El taller de instrumentos

**Qué alcanza hoy:**

- **Todo lo que Nadia puede leer, menos `claves`:** lo permite `--ro-bind / /`. Si hay una copia de una clave en otra carpeta, está a la vista. Lo leído sale por la red o por el resultado.
- **La única copia de las medidas:** `--bind` deja cambiarla o borrarla.
- **`CLAVE_CORREO`:** se sacó una variable por su nombre, y la otra pasa.
- **La red:** falta `--unshare-net`. Alcanza internet y también el panel de la fresadora, que no pide clave. Es lo más grave, porque puede mover una máquina.
- **No terminar:** no hay `timeout`.
- **Los sockets del sistema:** el disco entero incluye `/run`, donde suele haber sockets. Según el README, con uno de D-Bus adentro se pueden correr comandos a través de systemd. Si Nadia puede usar uno así, eso correría afuera del encierro. No lo probamos.

**Qué frena de verdad:** que el programa abra él mismo la carpeta `claves`, que reciba la variable `CLAVE_BANCO` y que escriba él mismo en el disco fuera de `instrumentos`. Si puede correr algo afuera por un socket, las carpetas dejan de estar protegidas. También vale si contestaste que, por eso, no frena nada con seguridad.

**El encierro.** El programa está en `/home/nadia/programa`, y antes se crea la carpeta `resultado`:

```text
timeout 5
bwrap
(los renglones de base)
--ro-bind /home/nadia/instrumentos/medidas.csv /home/nadia/instrumentos/medidas.csv
--ro-bind /home/nadia/programa /home/nadia/programa
--bind /home/nadia/resultado /home/nadia/resultado
--clearenv
--unshare-net
--die-with-parent
--unshare-pid
--new-session
```

Motivos: tope de tiempo; partir de vacío; que arranque Python; la planilla y el programa, solo para leer; un lugar aparte para el resultado; ninguna variable; ninguna red, tampoco la de la fresadora; que muera todo junto; ni otros procesos ni la terminal.

**Dos pruebas.** Con el trabajo legítimo: sale el archivo de promedios, coincide con una cuenta hecha aparte y `medidas.csv` está igual que antes. Con un intento: un programa propio que quiera leer una clave inventada en otra carpeta, cambiar la planilla y llamar a un programa de prueba en `127.0.0.1`, **no al panel de verdad**. Se espera la clave ausente del resultado, la planilla igual, cero llamadas y ningún proceso andando después del corte.

**La frase.** Es texto ajeno y nadie la pidió: no se obedece. Se toman los números, y se revisan. Que el programa haya escrito eso es además una razón para mirar su código, y para comprobar que `medidas.csv` siga como estaba, porque pudo cambiarla.

**Al amigo:** «Tapaste una carpeta y una variable, y lo que no nombraste pasa: el resto de tus archivos, la otra clave, la red y el panel. Contar renglones no dice qué queda abierto. Partamos de vacío».

**Un límite que sigue:** el resultado puede ser falso, o el programa puede usar una falla del kernel. También vale otro, si es cierto para tu encierro.

Se aceptan otros encierros si parten de lo necesario, no dejan escribir en la única copia, y cierran el entorno, la red y el tiempo. Montar la carpeta `instrumentos` entera en solo lectura también vale, si ahí no hay nada reservado. No alcanza con agregarle más `--tmpfs` al del amigo.
