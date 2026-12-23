# Una resolución de referencia

**Qué se ejecutó y qué no.** El tramo 1, los scripts del 3, el ensayo del 4 y el buscador del 5 se corrieron en una carpeta temporal, sin `sudo`, en macOS con Bash 3.2.57. `nginx`, `systemctl` y `curl` son los del imitador. **No se corrió nada en Debian 13, ni con nginx, systemd o Docker, ni en Windows, tampoco con WSL.** Los scripts no se probaron con Bash 5 ni con las herramientas de GNU, que son las de Linux y WSL. Lo que se dice del vivero sale de sus salidas preparadas y de probar los scripts en una carpeta, donde el archivo de root se imitó con uno de solo lectura. Si tu salida dice otra cosa, vale la tuya: anotala y buscá la causa.

## 1. El archivo que no se mueve

| Caso | `salida:` | Por qué |
| --- | --- | --- |
| a | 1, `Permission denied` | `archivo` está en 600: tiene `w` y no tiene `x` |
| b | 1, el mismo mensaje | La ficha ahora se puede escribir, y no cambió nada |
| c | 0 | `archivo` tiene `w` y `x`. La ficha sigue en 444 |
| d | 1 | Escribir **adentro** de la ficha sí depende de la `w` de la ficha |
| e | 1 | `archivo` está en 500: tiene `x` y no `w`, y borrar cambia la carpeta |

**La explicación.** Mover es agregar un nombre en una carpeta y quitarlo de otra. El libro dice que la `x` de una carpeta permite entrar, por ejemplo con `cd`, y que junto con la `w` permite crear archivos adentro. Con 600 falta una de las dos. Las palabras del mensaje de `mv` cambian según el sistema; lo que se repite es `Permission denied`.

**«Es de solo lectura».** Lo refuta `b`: la ficha deja de serlo y falla igual. `c` lo confirma, porque la ficha vuelve a 444 y se mueve. Si no la hubieras devuelto a 444, `c` cambiaría dos cosas juntas, y no se sabría cuál de las dos lo arregló.

**Lo que no está en §39.16.** Dos que se usan acá: que hace falta la `x` en **todas** las carpetas del camino, y que se mira **una sola** clase, la del dueño, aunque otra tenga más permisos. Las dos salen de la clase 9 y de sus páginas de manual. También vale que root se saltea los permisos de otra manera que una cuenta común, si aclarás qué parte sí nombra el libro.

## 2. ¿De qué unidad es?

Otra unidad vale si la decidiste con un dato del caso y ese dato te llevó a la misma causa. Entonces no la cuentes como error. Lo que no vale es elegirla después de resolver.

| Caso | Unidad | Qué lo decidió | Clases |
| --- | --- | --- | --- |
| A | Procesos | Dos procesos y un número que es siempre el mismo | 4 y 5 |
| B | La máquina | Lecturas y ciclos | 2 |
| C | Archivos y scripts | El 2 después de los permisos | 8 |
| D | El servidor, o archivos y scripts | Escrito, comprobado y sin efecto | 13 y 14 |
| E | Procesos | Una llamada que no vuelve | 4 y 7 |
| F | La máquina, procesos, o archivos y scripts | Qué trae una imagen y qué no | 10 |
| G | La máquina | Un buzón leído como si fuera un número | 1 |
| H | Archivos y scripts | El código de la segunda corrida | 14 |
| I | Procesos | Dos filas con el mismo nombre | 6 y 12 |
| J | La máquina | También se frena el host | 2 y 3 |

**A.** No. Cada proceso tiene su memoria: hay dos variables `total`, y cada una llega bien a 10. Nadie suma los dos resultados. Una race condition necesita algo compartido, y daría a veces una cosa y a veces otra. Se arregla juntando los totales al cierre, por ejemplo en un archivo; si las dos cajas lo escriben a la vez, ahí sí hay que cuidar el orden.

**B.** En ninguna. 12 y 42 van a la misma línea, la 2, y se sacan una a la otra: 40 misses. Tiempo medio, $4 + 1 \cdot 100 = 104$ ciclos, peor que sin caché. No se llena: se usa una línea de diez. Más líneas ayudan solo si separan esos dos buzones: con 20, van a la 12 y a la 2, y queda resuelto, pero por el reparto y no por el tamaño. Con 43 en lugar de 42 hay 2 misses, los primeros, y 38 hits: $4 + \frac{2}{40} \cdot 100 = 9$ ciclos.

**C.** En el disco. El 2 dice que ese inode tenía **dos nombres**. Se borró uno; el otro sigue, y el contenido también. Se busca con `find RUTA -samefile`, si todavía tenés un nombre, o con `find RUTA -inum NÚMERO`, si anotaste el número antes. Sin ninguno de los dos, `find RUTA -type f -size +5G`. El caso dice que ningún proceso lo tiene abierto: por eso no es la otra explicación de la clase 8.

**D.** En `sites-enabled` tendría que haber un enlace, y hay un archivo común: empieza con `-`. Es una copia vieja. nginx lee la copia, y Sonia edita el otro. Por eso `nginx -t` pasa: lo que comprueba está bien escrito. Se compara con `diff`, se guarda la copia afuera de `sites-enabled`, se reemplaza por un enlace, `nginx -t`, `reload` y se mira el contenido de la página.

**E.** No hay evidencia de que esté colgado. Pidió leer del descriptor 0, la entrada estándar, y todavía no le contestaron. Si se lo abrió desde una terminal, espera que alguien escriba. `S` es que espera. La prueba: escribir algo y apretar Enter. Si el 0 está conectado a otra cosa, lo dice `ls -l /proc/PID/fd/0`.

**F.** Cambiaron los archivos de adentro, las bibliotecas y los programas de Debian 13. El kernel no: el contenedor usa el de la máquina virtual. Hay que actualizar el kernel **de la máquina virtual** y reiniciarla, o usar otra que lo tenga.

**G.** Sale 153. `110` suma lo que **contiene** el buzón 10, que es 3. Para sumar 10, hay que guardar `010` en un buzón y sumar ese: por ejemplo, poner `010` en el 21 y escribir `121`. Cambiar el contenido del 10 vale solo si nadie más lo usa.

**H.** La máquina no: el menú quedó como tenía que quedar. El script sí, porque se queja de un estado correcto y no se puede repetir. Hay dos arreglos razonables: copiar en lugar de mover, así el nuevo sigue ahí, o preguntar antes si está el nuevo y, si no está, decir «no hay menú nuevo» y salir con el código que decidas. Tapar el error con `|| true` no vale: esconde también los de verdad.

**I.** Se puede afirmar que hay dos procesos con el mismo nombre y dos archivos distintos. No se puede afirmar cuál es legítimo, ni que el de `Public` sea malicioso: el nombre no identifica un programa y una carpeta rara es un motivo para mirar. Sigue comparar los hashes, la firma, quién lo inició y desde cuándo. No conviene cerrarlo antes de anotar.

**J.** Lo más probable es que le falte memoria **al host**. La máquina virtual se queda con hasta 7 de 8 GB, y lo que queda no alcanza para el resto: mueve páginas al disco todo el tiempo, que es el thrashing. El «disponible» de adentro cuenta la memoria de la máquina virtual y no dice nada de la de afuera. Se comprueba en el host, mirando memoria y actividad de disco con la máquina encendida y apagada. Si el disco está quieto y las CPU al máximo, la hipótesis era otra. Bajar la memoria base a 2 GB cuesta un minuto; sumar CPU virtuales le saca más al host.

## 3. La página del lunes

**1. La causa.** El script escribe en `publico/riego.txt`, una ruta relativa: cuenta desde la carpeta en la que está Nilda, `/home/nilda`. Lo prueba `ls -l`: en `/home/nilda/publico` hay un archivo de hoy, con 18 bytes, los de «jueves cactus 9 h». El que publica nginx es del lunes, con 19, los de «lunes helechos 8 h». nginx contesta bien: entrega lo que tiene.

**2. La cadena.** Con la ruta corregida y nada más, de la prueba en una carpeta:

```text
$ ./riego.sh jueves; echo "salida: $?"
./riego.sh: line 5: /srv/vivero/publico/riego.txt: Permission denied
publicado: jueves
salida: 0
```

La página sigue en el lunes. Aparecen dos cosas más:

- **El archivo es de root**, con 644. Nilda no puede escribirlo, aunque la carpeta sea suya.
- **El script no mira si pudo.** Sigue después del error, dice «publicado» y sale con 0, el código del `echo`. También lo diría con un día que no está en `turnos.txt`, y ahí dejaría la página vacía: `>` vacía el archivo antes de que `grep` busque.

Es la respuesta de `cosecha.sh`, en la lectura 2: correr algo con `sudo` una vez puede dejar un archivo de root que rompe la corrida siguiente. Las salidas muestran que el archivo es de root desde el lunes; no muestran cómo pasó.

**3. Lo que todavía no falló.** El enlace de `sites-enabled` lleva a `vivero.conf`, y el archivo se llama `vivero`. nginx contesta porque tiene cargada una configuración de antes. Cuando se reinicie la máquina, o nginx, no va a arrancar. `sudo nginx -t` lo muestra hoy y no cambia nada. El mensaje, según el código de nginx 1.26.3, la versión de Debian 13:

```text
nginx: [emerg] open() "/etc/nginx/sites-enabled/vivero" failed (2: No such file or directory) in /etc/nginx/nginx.conf:NN
```

`NN` es el número de línea, que no conocemos. `is-active` e `is-enabled` no avisan: uno habla de ahora, y el otro, de lo que se va a intentar.

**4. El dictamen.**

| Arreglo | Qué pasaría |
| --- | --- |
| Reiniciar | **Empeora.** nginx no arranca, por el enlace. Hoy la página muestra el lunes; después, nada |
| El doble de memoria | Nada. Hay 649 MB en `available`. Los 120 de `free` no cuentan los que se pueden recuperar. Y hay que apagar la máquina para hacerlo: vale lo mismo que para reiniciar |
| Cerrar tres `sensores` | No son copias: las cuatro filas tienen el PID 702, y `NLWP` dice 4. Es un proceso con cuatro hilos. `kill 702` termina todo, y se deja de medir la humedad |
| `sudo ./riego.sh jueves` ahí | La página no cambia: root también cuenta la ruta desde `/home/nilda`. Con `sudo` se saltea permisos, no una ruta mal escrita |

**5. La reparación.** Primero, una copia de lo que se ve: las salidas de arriba. Después:

| Paso | Qué espero |
| --- | --- |
| `sudo ln -sfn /etc/nginx/sites-available/vivero /etc/nginx/sites-enabled/vivero` | `ls -l` muestra la ruta sin `.conf` |
| `sudo nginx -t` | `syntax is ok` y `test is successful` |
| `cp -p /srv/vivero/publico/riego.txt ~/riego-lunes.txt` | Una copia, por las dudas |
| `rm -f /srv/vivero/publico/riego.txt` | Funciona sin `sudo`: decide la carpeta, que es de Nilda |
| Guardar el script nuevo y `./riego.sh jueves` | `publicado: jueves en /srv/vivero/publico/riego.txt` y 0 |
| `ls -l /srv/vivero/publico` | De `nilda`, 18 bytes, con `r` para las demás. Si no, `chmod 644` |
| `curl -s http://127.0.0.1:8090/riego.txt` | `jueves cactus 9 h` |
| `./riego.sh viernes`, y otra vez el `curl` | Un error y 1. La página sigue en el jueves |

El enlace puede ir antes o después de la página, siempre que esté corregido **antes de cualquier reinicio**. Conviene primero: una falla escondida que tira todo pesa más que un dato viejo. Un `sudo systemctl reload nginx` al final comprueba que se puede cargar.

```bash
#!/bin/bash
# riego.sh: arma los turnos de riego de un día y los publica.
# Uso: riego.sh DIA
base="/srv/vivero"
if [ "$#" -ne 1 ] || [ -z "$1" ]; then
  echo "Uso: $0 DIA" >&2
  exit 2
fi
turnos="$(grep "^$1 " "$base/turnos.txt")"
if [ -z "$turnos" ]; then
  echo "$0: no encontré turnos para $1. No cambié nada." >&2
  exit 1
fi
echo "$turnos" > "$base/publico/riego.txt" || exit 1
echo "publicado: $1 en $base/publico/riego.txt"
```

Primero busca y recién después escribe. El tuyo puede ser distinto. Está bien si pasa estas cuatro pruebas: funciona desde cualquier carpeta; con un día que no está, no toca la página y no sale con 0; si no puede escribir, no dice «publicado»; y lo que publica es lo del día pedido. También valen `sudo chown nilda` sobre el archivo en lugar de borrarlo, o escribir en un archivo temporal de la misma carpeta y moverlo.

Un límite: `grep` toma el día como un patrón, así que `l.nes` encuentra `lunes`. Acá no molesta; en un script que reciba texto de otras personas, habría que comprobarlo.

**6. Lo que no prueban.** Quién dejó el archivo como root ni con qué comando; cuándo se rompió el enlace, porque la fecha es la de su creación y el archivo pudo cambiar de nombre después; qué configuración tiene cargada nginx; si los turnos de `turnos.txt` son los correctos. Tampoco que `sensores` ande bien: solo que tiene cuatro hilos.

## 4. El oral

**Los ocho casos,** corridos con el imitador:

| Qué se ve | Causas | Un comando que las separa |
| --- | --- | --- |
| 403 | 1, `precios` en 700; 2, la lista en 600 | `ls -ld` de `precios`: si no dice `drwx------`, es la lista. En la máquina virtual, lo de adentro se mira con `sudo` |
| 404 | 3, la lista cambió de nombre; 4, `root` lleva a otra carpeta | `ls` de `precios`: si `lista.txt` está, es el sitio |
| Nadie contesta, código 7 | 5, otro puerto; 6, otra dirección | `grep listen` en el sitio |
| `listo`, 0 y otro contenido | 7, la lista cambió; 8, contesta `alquileres` | `cat` de la lista: si está bien, contesta otro sitio |

El 3 sale con 1 en los seis primeros. En los dos últimos sale con 0: comprueba que llegue algo con ese nombre, no qué. `0-requisitos.sh`, de la clase 15, encuentra el 1, el 2, el 3 y el 8.

**Reparar,** con `/tmp/oral` adelante de cada ruta:

| N.º | Comando |
| --- | --- |
| 1 | `chmod 755` a `precios` |
| 2 | `chmod 644` a `lista.txt` |
| 3 | `mv` de `lista-nueva.txt` a `lista.txt` |
| 4, 5 y 6 | `./2-sitio.sh /tmp/oral 8080`, que vuelve a escribir el sitio |
| 7 | Volver a escribir `martillo 9800`. El dato bueno no está en el servidor: sale de la copia que guardaste afuera |
| 8 | Sacar `alquileres` de `sites-enabled`, o pasarlo a otro puerto si ese sitio hace falta |

Después de cualquiera, el 3 y el pedido. En los casos 4, 5, 6 y 8, si no corrés el 3, sigue cargado lo anterior.

**Un ejemplo dicho en voz alta,** para la instancia en papel, el 4:

> «El pedido da 404. Alguien contesta y no encuentra el archivo: no es el puerto ni la dirección, y un permiso daría 403. Puede ser que la lista no esté con ese nombre o que el sitio busque en otra carpeta. Miro `precios`: si no está `lista.txt`, es lo primero. Está. Entonces miro la línea `root` del sitio, y espero otra carpeta. Dice `/srv/ferreteria`, le falta `precios`. Corrijo con el 2, cargo con el 3 y pido de nuevo: espero `martillo 9800`. Lo que no sé con esto es quién lo cambió».

Con la instancia 4, mirar primero el sitio también sirve. Lo que importa es haber dicho antes qué esperabas en cada caso.

**Explicar.** Una buena respuesta dice la razón, qué pasaría con la otra opción y cómo se comprueba:

- *`127.0.0.1`:* solo contesta a la misma máquina, y nadie pidió otra cosa. Con `0.0.0.0` contestaría por todas sus direcciones. Se ve en `ss -ltn`.
- *La lista:* es un dato de Marta y cambia. Si un script la creara, cada corrida podría pisar los precios nuevos.
- *Cortar:* si el 2 falla y el 3 corre igual, carga lo que haya, y el código que se ve es el del último.
- *Máquina nueva:* la primera ya tenía cosas que nadie anotó. Un clon también las tiene.

**Predecir.** De la prueba con el imitador:

| Cambio | Resultado |
| --- | --- |
| `2-sitio.sh` con 9090, sin el 3 | El 8080 sigue entregando la lista. Está escrito, no cargado |
| Después, el 3 con 9090 | El 9090 la entrega. El 8080 da el código 7 |
| `chmod 640` a la lista | 403: el imitador, como nginx con `www-data`, cae en la clase de las demás |
| `chmod 711` a `precios` | Sigue igual. Para llegar a un nombre conocido alcanza la `x`; la `r` sirve para listar |

Si el grupo de tu lista es `www-data`, con 640 se sigue viendo: ahí decide la `r` del grupo.

**Otros tramos.** *Programación:* con `n > 0` muestra 3 y 1, y termina con `n` en -1. Con `n != 0` pasa de 1 a -1, no toca el 0 y no termina. *Seguridad:* se afectó la integridad de lo publicado, porque quien leía recibía un dato equivocado; también la disponibilidad de la lista correcta, si no había otro lugar donde verla. La confidencialidad depende de algo que no sabés: si la otra lista era pública. Cualquiera de las tres vale con su razón; nombrar la confidencialidad sin ese «si» no.

## 5. Listo para publicar

**Para cualquier servidor.** El tuyo no se parece a este. Lo que tiene que cumplir es lo mismo:

| Criterio | Cómo se comprueba | Lo que no alcanza |
| --- | --- | --- |
| Alguien que no sos vos lo puede montar | Una máquina recién instalada y solo la hoja | Que ande en la tuya, o en un clon |
| Se puede correr dos veces | La segunda no cambia nada: dos fotos iguales | Que la segunda no dé error |
| Entrega lo que tiene que entregar | Comparar lo recibido con el original | Un 200, o `listo` |
| Falla con un mensaje y un código | Quitar un requisito a propósito | Que nunca haya fallado |
| Vuelve solo después de un reinicio | Reiniciar y pedir | `is-enabled` |
| Cada resultado tiene su evidencia | Las cuatro columnas, sin huecos callados | «Probado» |
| No muestra datos de nadie | El buscador **y** leer cada archivo | El buscador solo |

**Un ejemplo completo,** con el servidor de la ferretería. Entran siete archivos: `README.md`, `ORDEN.md`, `0-requisitos.sh`, `1-paquetes.sh`, `2-sitio.sh`, `3-servicio.sh` e `INFORME.md`. Quedan afuera las cinco fotos, las notas, las capturas, el imitador, `romper.sh` y `rotura.txt`. El `README.md`:

```text
# Servidor de precios

Monta un nginx en Debian 13 que publica una lista en 127.0.0.1:8080.
Los datos son inventados.

Empezá por ORDEN.md. Hace falta una máquina virtual recién instalada y una
cuenta que pueda usar sudo. Los scripts no crean la lista: la hoja dice cómo.

Qué se probó y qué falta: INFORME.md.
```

Y el informe:

| Resultado | Evidencia | Cómo se obtuvo | Qué no muestra |
| --- | --- | --- | --- |
| El 2 se puede repetir | La segunda corrida dice `igual` en las tres líneas | En una carpeta, con Bash 3.2.57 | Que nginx acepte el archivo |
| El 3 avisa si no llega la lista | Con `precios` en 700: `curl: (22) … 403` y salida 1 | Con el imitador | Un 403 de nginx |
| El 3 no compara el contenido | Con otra lista en su lugar: `listo` y salida 0 | Con el imitador | — |
| Se instala desde cero | — | **Falta correrlo**: una máquina virtual con Debian 13 | — |
| Vuelve después de un reinicio | — | **Falta correrlo** | — |

> **Ayuda recibida.** Ejemplo: «Pedí una revisión del 3. Descarté la sugerencia de agregar `chmod -R 755` porque también les daba `x` a los archivos. Acepté `--retry-connrefused`, después de leer qué hace en curl(1) y de probar con el puerto cerrado».

Con este informe el proyecto **todavía no está**: el plan pide la instalación en una máquina virtual propia. Es honesto sobre lo que falta, y eso es lo que tiene que mostrar hasta que se corra.

**El buscador.** Encuentra `192.168.77.5` y no la dirección postal: no hay ningún patrón para ella. Sale con 1 también por `127.0.0.1`, que se queda. En la lectura, lo que suele aparecer es el nombre de un negocio real en un comentario, una ciudad o una fecha que junto con otra dice de quién es.

**Las versiones anteriores.** De una prueba propia con un repositorio de git en una carpeta: después de borrar una clave y guardar otra versión, el buscador no la encuentra y `git log -p` la sigue mostrando. Por eso se copia a una carpeta nueva, sin `.git`.

> **Fuente:** las de la práctica y las lecturas. Que se mira una sola clase de permisos y la `x` de cada carpeta, de [path_resolution(7)](https://man7.org/linux/man-pages/man7/path_resolution.7.html). El mensaje de `nginx -t`, de [ngx_conf_file.c](https://github.com/nginx/nginx/blob/release-1.26.3/src/core/ngx_conf_file.c). Se enlazan. Las resoluciones son propias.
