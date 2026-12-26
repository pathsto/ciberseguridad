# Desafío 2 · Achicar lo que puede un servicio y comprobar que sigue funcionando

Cubre las clases 6 a 10 y se resuelve con lo visto hasta la 10.

**Si hiciste solo las clases esenciales, hay una versión más corta.** AppArmor usa la clase 7, para profundizar: en la parte 2 podés saltear a y b, y en la 5, las pruebas del perfil. Entonces no hacen falta las ocho pruebas de la parte 5: alcanzan cuatro, una que anda y una que falla de la unidad, y lo mismo de la clave. Hacé todo lo demás. Validá con «esencial».

El archivo de partituras de una orquesta funciona bien, y ese es el problema: nadie miró cuánto más puede hacer. Escribís la unidad que le corresponde, decís quién frena cada pedido, decidís si un arreglo ya está corriendo y cambiás una clave que quedó a la vista. En cada paso, el servicio tiene que seguir andando. Validás tu trabajo con un agente o con la solución para comparar. No hace falta esperar a nadie.

- **Ayuda permitida: documentación.** Valen las lecturas de las clases 6 a 10 y las páginas que enlazan. El asistente entra recién para validar.
- **Dónde se hace.** En papel o en un archivo de texto. No necesitás Debian, Windows ni una máquina virtual.
- **Cuánto lleva.** Entre dos horas y media y tres horas. Es una estimación: todavía no la medimos. Podés cortar al terminar cualquier parte y no hay límite de intentos.
- **No bloquea nada.** Podés seguir con la clase 11 o con el proyecto aunque no lo hayas terminado.

## El caso

Caso ficticio. La orquesta tiene tres equipos con Debian 13 y uno con Windows. Hoy es jueves 18 de febrero de 2027. Todas las horas están en UTC. En los listados, `…` es un recorte nuestro.

### El servicio `partituras`

Corre en el equipo `atril` y arma los cuadernillos de cada concierto. Es un programa en Python. Esto es **todo** lo que hace:

| Qué hace | Con qué |
| --- | --- |
| Atiende pedidos | Puerto 8470 de `127.0.0.1` |
| Lee partituras | `/srv/atril/originales`, abierta a todas las cuentas para leer |
| Lee partituras prestadas | `/srv/atril/originales/prestadas`, `drwxr-x---`, de `root`, grupo `prestamos`. Sus archivos son `-rw-r-----`, con el mismo dueño y grupo |
| Guarda cuadernillos | `/srv/atril/cuadernillos`, de la cuenta `partituras` |
| Arma archivos de paso | `/var/tmp` |
| Pide la afinación de cada obra | `http://192.0.2.40:9200`, en el equipo `afinador`, con una clave |
| Une las páginas | Llama al programa `qpdf`, que no usa la clave |

Para encontrar la clave mira primero el archivo `clave-afinador` en la carpeta que dice `CREDENTIALS_DIRECTORY`. Si esa variable no está, usa `AFINADOR_CLAVE`.

**Lo que no tiene que poder**, aunque una falla deje que otra persona lo maneje:

- leer `/srv/atril/contratos`, que está abierta a todas las cuentas para leer. La usa la administración, con otras cuentas;
- leer las carpetas personales, en `/home`;
- escribir en otra carpeta del equipo, fuera de la suya y de los archivos de paso. No cuentan las que systemd deja siempre para escribir, como `/dev/shm`;
- ganar permisos nuevos al ejecutar otro programa;
- mostrarle la clave a otra cuenta, ni pasársela a `qpdf` en el entorno.

Esta es la unidad de hoy:

```ini
[Unit]
Description=Cuadernillos de la orquesta

[Service]
User=partituras
AmbientCapabilities=CAP_DAC_READ_SEARCH
Environment=AFINADOR_CLAVE=orq_…
ProtectSystem=full
ReadWritePaths=-/srv/atril/cuadernilos
ExecStart=/usr/bin/python3 /opt/atril/partituras.py

[Install]
WantedBy=multi-user.target
```

`CAP_DAC_READ_SEARCH` deja leer cualquier archivo, sin mirar sus permisos. `ProtectSystem=full` deja en solo lectura `/usr`, `/boot`, `/efi` y `/etc`, y nada más.

### El servicio `metronomo`

También está en `atril` y ya nadie lo usa. Esta mañana alguien lo apagó y lo sacó del arranque. A la media hora estaba corriendo otra vez:

```text
$ sudo systemctl disable --now metronomo.service
$ systemctl is-active metronomo.service        (media hora después)
active
$ systemctl is-enabled metronomo.service
disabled
$ systemctl list-timers
… metronomo.timer   metronomo.service
```

### El programa `indice.py`

Está en `/opt/atril/indice.py`, es ejecutable, empieza con `#!/usr/bin/python3` y corre como root. Lee los títulos de las partituras y los nombres de los instrumentos, y escribe `/srv/atril/indice.txt`. Si no puede abrir un archivo, lo avisa y sigue con el próximo. Este es su perfil de AppArmor:

```text
abi <abi/4.0>,
include <tunables/global>

profile indice /opt/atril/indice.py flags=(complain) {
  include <abstractions/base>
  include <abstractions/python>

  /opt/atril/indice.py r,
  /srv/atril/originales/ r,
  /srv/atril/originales/*.pdf r,
  /srv/atril/indice.txt w,
}
```

Este mes llegó una carpeta nueva, `/srv/atril/originales/1890`, y el índice tiene que incluirla. En una corrida de prueba, en complain, el registro anotó esto:

| | `operation` | `name` | `denied_mask` | `fsuid` | `ouid` |
| --- | --- | --- | --- | --- | --- |
| A | `open` | `/srv/atril/originales/1890/` | `r` | 0 | 0 |
| B | `open` | `/srv/atril/originales/1890/vals.pdf` | `r` | 0 | 0 |
| C | `open` | `/srv/atril/originales/1890/misa.pdf` | `r` | 0 | 1002 |
| D | `capable` | no hay. `capname="dac_read_search"` | | | |
| E | `open` | `/etc/atril/instrumentos.csv` | `r` | 0 | 0 |
| F | `open` | `/srv/atril/contratos/solistas.csv` | `r` | 0 | 0 |

`misa.pdf` tiene permisos `-rw-------` y es de `delfina`, que la subió por error con esos permisos: es una partitura como las demás. Los otros archivos los puede leer cualquier cuenta. El programa abre `solistas.csv` porque una versión vieja mostraba los nombres de los solistas; hoy el índice no los usa.

## Qué hay que hacer

### 1. La unidad

- **a.** Nombrá por lo menos cuatro cosas que están mal o de más en la unidad de hoy, y qué permite o qué rompe cada una. Una de ellas hoy no se nota, y va a romper el servicio cuando cambies otra.
- **b.** Escribí la sección `[Service]` nueva. Si algo se arregla fuera de la unidad, un archivo, un permiso o un grupo, escribí qué cambiás. Aparte, para qué está cada línea: systemd no acepta un comentario al final de un renglón.
- **c.** ¿Por qué volvió `metronomo`? ¿Qué hacés para que no vuelva, y cómo lo comprobás?

### 2. Quién frenó qué

**a. En `atril`.** Para cada renglón, de la A a la F: ¿lo permitís? Si es así, con qué cambio, el más chico que alcance. Si no, por qué.

**b.** Pasás el perfil a enforce y lo cargás. La tarea de todas las noches corre `python3 /opt/atril/indice.py`, como root. Al otro día, el programa había leído `solistas.csv` y en el registro no hay ningún renglón. ¿Qué pasó y qué cambiás?

**c. En Windows.** El equipo se llama `PODIO`. Un archivo tiene esta lista:

```text
C:\Atril> icacls gira.txt
1  gira.txt PODIO\Suplentes:(DENY)(WD,AD)
2           PODIO\Musicos:(R)
3           PODIO\Copistas:(WD,AD)
4           BUILTIN\Administrators:(F)
```

`RD` es leer el contenido, `WD` cambiarlo y `AD` agregarle. `(R)` incluye `RD` y no incluye `WD` ni `AD`. `(F)` incluye todo. Amparo está en `Musicos` y `Copistas`. Bruno, en `Musicos`, `Copistas` y `Suplentes`. Cora, solo en `Administrators`. Ninguna otra cosa del equipo interviene.

En cada pedido, decí **si se permite** y **qué lo decide**: una entrada, varias, o qué falta.

| | Pedido |
| --- | --- |
| g | Amparo abre `gira.txt` con un editor que pide `RD`, `WD` y `AD` |
| h | Bruno lo abre con el mismo editor |
| i | Bruno lo abre con un visor que pide solo `RD` |
| j | Cora lo abre desde una consola común con un visor que pide `RD`. `whoami /all` muestra `BUILTIN\Administrators … Group used for deny only` |
| k | El servicio `visor` pide `RD`. Corre desde ayer con la cuenta `visor`, que hasta hoy no estaba en ningún grupo. A las 10:00 la agregaron a `Musicos` y nadie reinició nada |

### 3. ¿Ya corre el arreglo?

La biblioteca `libpliego`, inventada, tiene un fallo de seguridad. La tabla del rastreador de Debian dice:

```text
Release      Fixed Version
trixie       2.3.1-4+deb13u11
(unstable)   2.5.0-2
```

Los tres equipos tienen Debian 13, que es `trixie`. En cada uno hay un servicio que usa la biblioteca. Esto es lo que se veía **hoy a las 10:00**:

| Equipo | Versión instalada | Qué más se sabe |
| --- | --- | --- |
| `atril` | `2.3.1-4+deb13u12` | Se instaló hoy a las 7:00. `partituras` corre desde el lunes. En su `/proc/PID/maps` dice `/usr/lib/x86_64-linux-gnu/libpliego.so.2 (deleted)` |
| `tablero` | `2.3.1-4+deb13u8` | El servicio corre desde hoy a las 8:00. En su `maps`, la biblioteca figura sin `(deleted)` |
| `afinador` | `5.4.0-1` | El servicio corre desde hoy a las 9:00 y figura sin `(deleted)`. Alguien bajó el `.deb` de un foro. Su SHA-256 no está en el `Packages` de Debian, que ofrece la `2.3.1-4+deb13u12` |

Para cada equipo: ¿lo que corre trae el arreglo? Contestá **sí**, **no** o **no se puede saber**, con el dato que lo decide y qué hacés.

### 4. Una clave a la vista

La clave que usa `partituras` se llama `a1`. La usa también el servicio del equipo `tablero`, con la misma configuración. Solo deja leer afinaciones. La orquesta decidió esto: **se emite otra, los dos servicios siguen andando, y `a1` se retira apenas los dos usen la nueva.**

`afinador` anota cada pedido con el nombre de la clave. Es el único que las acepta. `atril` es `192.0.2.42` y `tablero`, `192.0.2.41`. Este es su registro de hoy, completo de 11:00 a 12:05:

```text
R1  11:00:04  192.0.2.41  a1  aceptado
R2  11:06:31  192.0.2.42  a1  aceptado
R3  11:15:00  administración: se emitió a2
R4  11:30:05  192.0.2.41  a1  aceptado
R5  11:36:18  192.0.2.42  a2  aceptado
R6  11:47:52  192.0.2.42  a1  aceptado
R7  12:00:04  192.0.2.41  a2  aceptado
```

`partituras` se reinició una sola vez, a las 11:35, ya con `a2`. Lee la clave al arrancar.

- **a.** ¿Por dónde se podía ver `a1` en `atril`? Nombrá dos lugares o maneras, y quién.
- **b.** A las 11:40 alguien dice: «Listo, `partituras` ya anda con la nueva». ¿Qué falta?
- **c.** Escribí los pasos en orden, desde emitir `a2` hasta el final.
- **d.** ¿Cuál es el primer renglón que permite retirar `a1` según lo decidido? ¿Qué muestra R6 y qué no?

### 5. Los dos lados

- **a.** Por lo menos ocho pruebas para después de todos tus cambios, con lo que esperás ver: cuatro que tienen que andar y cuatro que tienen que fallar. Que haya de la unidad, del perfil y de la clave.
- **b.** Algo que tus pruebas no demuestran.

## Qué tenés que lograr

1. **La unidad es la justa:** el servicio hace todo lo de la tabla y nada de la lista de lo que no.
2. **Cada rechazo tiene su dueño,** y el cambio que hacés es el que ese dueño pide.
3. **Decidís si el arreglo corre** con un dato, no con el número más alto.
4. **La clave se cambió de verdad** y las pruebas miran los dos lados.

## Qué entregás

Un solo texto con las cinco partes numeradas.

## Validá tu trabajo

### Con un agente

1. Abrí [`validador.md`](validador.md) y copiá el texto entero. En GitHub, usá el botón *Copy raw file*. **Hacelo cuando tengas tu trabajo terminado:** adentro están los resultados.
2. Pegalo en el asistente que uses. Completá al comienzo la línea «Versión que hice». Sirve uno gratuito. Cuando te pida el trabajo, pegá tus cinco partes, sin datos personales.
3. Por cada objetivo contesta **«logrado»** o **«todavía no»** (o **«no corresponde»**, si hiciste la esencial), con un dato concreto de tu trabajo. Si falta algo, te nombra todo lo que falta y te da una pista, no la solución. Corregí y volvé a pegar tu trabajo entero.

**El agente puede equivocarse**, también cuando suena seguro: puede inventar una directiva, exigir una línea que no hace falta o aprobar de más. No le creas sin mirar:

- **Si dice que tu unidad rompe algo,** pedile qué fila de la tabla deja de andar y por qué línea. Buscá esa línea en el manual.
- **Si pide una directiva más,** preguntale qué cosa de la lista sigue pudiendo el servicio sin ella.
- **Si discute un rechazo,** pedile la regla, la entrada o el dato que lo decide.
- **Si dice «logrado» en la parte 1,** elegí vos dos filas de cada lista y seguilas en tu unidad.
- Si no coincide con lo que dijo, vale lo que comprobaste. Mostráselo y pedile que revise.
- Si inventa reglas, te da la solución o sigue confundido, empezá un chat nuevo o validate sin agente.

### Sin un agente

Usá [`comparar.md`](comparar.md). Trae una unidad que cumple, las respuestas de cada parte y cómo decidir si lo tuyo también sirve. Alcanza para cerrar el desafío. Abrilo cuando tengas tu trabajo terminado.

## Cuándo está cumplido

Lo decidís vos. Está cumplido cuando **los cuatro objetivos quedan en «logrado»** y tenés, para cada uno, el dato concreto que lo muestra y que comprobaste. No se promedia: si uno queda en «todavía no», corregí y volvé a validar. En la versión esencial, lo que quedó como «no corresponde» no cuenta.

## Si te trabás

- **No sabés qué directiva da y cuál limita.** Volvé a la [lectura 2 de la clase 6](../../clases/06-solo-lo-necesario/lectura-2.md).
- **El servicio puede leer algo que no debería.** Solo lectura no tapa. Volvé a la [lectura 3 de la clase 6](../../clases/06-solo-lo-necesario/lectura-3.md).
- **Un renglón de AppArmor no tiene ruta.** Volvé a la [lectura 3 de la clase 7](../../clases/07-una-regla-del-sistema/lectura-3.md).
- **No sabés qué entrada de Windows decide.** Llevá la cuenta de lo que falta. Volvé a la [lectura 2 de la clase 8](../../clases/08-cuentas-y-permisos-windows/lectura-2.md).
- **La versión es más alta y no te convence.** Volvé a las lecturas [1](../../clases/09-que-version-corre/lectura-1.md) y [2](../../clases/09-que-version-corre/lectura-2.md) de la clase 9.
- **No sabés cuándo retirar la clave.** Volvé a la [lectura 3 de la clase 10](../../clases/10-el-secreto-de-un-servicio/lectura-3.md).
- **Pasaron veinte minutos y no avanzás.** Dejalo y volvé otro día, o abrí `comparar.md` y leé solo la parte en la que te trabaste.

> **Fuente:** el caso, los equipos, la biblioteca `libpliego`, las listas y los registros son propios. Los renglones de AppArmor tienen el formato de una prueba nuestra, y la tabla la armamos nosotros. Que un modelo puede presentar con seguridad algo falso está en [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), sección 2.2, en inglés.
