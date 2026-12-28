Va en el mismo orden que la consigna: podés leer una parte y corregir antes de pasar a la siguiente. Si usás un asistente, también sirve para revisar lo que te conteste.

<!-- con-niveles
**Si hiciste la versión esencial,** no cuentan a ni b de la parte 2, ni las pruebas del perfil en la 5. Ahí alcanzan cuatro pruebas: una que anda y una que falla de la unidad, y lo mismo de la clave. Cada objetivo queda en «logrado» con lo demás.
-->

## 1. La unidad

**a. Lo que está mal o de más.** Con cuatro alcanza, si una es la segunda:

- `AmbientCapabilities=CAP_DAC_READ_SEARCH` deja leer cualquier archivo del equipo, también `/etc/shadow`. Alguien la puso para que leyera `prestadas`.
- **`ReadWritePaths=-/srv/atril/cuadernilos`** tiene una sola «l» en `nilos`. Con el guion adelante, systemd saltea una ruta que no existe y no avisa. Hoy no se nota, porque `full` deja escribir en `/srv`. Con `strict`, `partituras` no puede guardar nada.
- `Environment=AFINADOR_CLAVE=…` le muestra la clave a cualquier cuenta de `atril` que use `systemctl show`. `qpdf` también la hereda.
- `ProtectSystem=full` no toca `/srv`, `/var` ni `/home`.
- Nada tapa `contratos` ni `/home`.
- Falta `NoNewPrivileges=yes`: un programa con setuid le puede dar permisos nuevos.

**b. Una unidad que cumple:**

```ini
[Service]
User=partituras
SupplementaryGroups=prestamos
LoadCredential=clave-afinador:/etc/partituras/clave-afinador
CapabilityBoundingSet=
NoNewPrivileges=yes
ProtectSystem=strict
ReadWritePaths=/srv/atril/cuadernillos
PrivateTmp=yes
ProtectHome=yes
InaccessiblePaths=/srv/atril/contratos
ExecStart=/usr/bin/python3 /opt/atril/partituras.py
```

| Línea | Para qué está |
| --- | --- |
| `User` | No corre como root |
| `SupplementaryGroups` | Lee `prestadas` por el grupo, sin la capability |
| `LoadCredential` | Recibe la clave en un archivo que solo abren la cuenta del servicio y root. `qpdf` ya no la hereda |
| `CapabilityBoundingSet` | Un techo vacío: ninguna |
| `NoNewPrivileges` | No gana permisos al ejecutar otro programa |
| `ProtectSystem` y `ReadWritePaths` | Escribe solo en su carpeta |
| `PrivateTmp` | Tiene su propio `/var/tmp` para los archivos de paso |
| `ProtectHome` | No ve las carpetas personales |
| `InaccessiblePaths` | No entra en `contratos`, aunque esté abierta |

`qpdf` corre con la misma cuenta. Si alguien lo cambiara por otro programa, podría abrir ese archivo. Lo que se cortó es que la reciba sin pedirla y que la vea el resto del equipo.

**Fuera de la unidad:** el archivo `/etc/partituras/clave-afinador`, de root, con permisos `-rw-------`, en una carpeta que también es solo de root.

**También cumplen:**

- Sumar la cuenta `partituras` al grupo `prestamos`, en lugar de `SupplementaryGroups=`.
- `ReadWritePaths=/srv/atril/cuadernillos /var/tmp`, sin `PrivateTmp`.
- `TemporaryFileSystem=/srv:ro`, y después mostrarle solo `originales`, con `BindReadOnlyPaths=`, y `cuadernillos`, con `BindPaths=`. Así `contratos` ni aparece.
- Cerrar `contratos` a las demás cuentas, si la administración sigue entrando.
- No poner `CapabilityBoundingSet=`. Con `NoNewPrivileges=yes` y sin la capability, el servicio ya no tiene de dónde sacar una.

**No cumplen:**

- Sacar la capability y olvidarse del grupo: las partituras prestadas dejan de salir.
- Copiar `cuadernilos` en la unidad nueva.
- `ProtectHome=read-only`: frena escribir, no leer.
- `SetCredential=`: systemd le muestra ese dato a cualquiera.
- `EnvironmentFile=`: ya no la muestra `systemctl show`, y `qpdf` la sigue heredando.
- `PrivateNetwork=yes`: no llega a `afinador`.

**c. `metronomo`.** Lo arrancó `metronomo.timer`. Un servicio desactivado puede arrancar si se lo pide otra unidad. Se arregla con `sudo systemctl disable --now metronomo.timer metronomo.service`. También sirve `mask` en el servicio, si su archivo no está en `/etc/systemd/system`: ahí `mask` se niega. Para comprobarlo, `metronomo.timer` ya no figura en `systemctl list-timers` y, pasada más de media hora, `is-active` dice `inactive`.

**El objetivo 1 queda en «logrado»** si tu unidad deja hacer todo lo de la tabla y nada de la otra lista, si el archivo de la clave lo puede leer solo root, si encontraste la ruta mal escrita y otras tres, y si nombraste el timer.

## 2. Quién frenó qué

**a. En `atril`:**

| | ¿Lo permitís? | Con qué, o por qué no |
| --- | --- | --- |
| A | sí | `/srv/atril/originales/1890/ r,` |
| B | sí | `/srv/atril/originales/1890/*.pdf r,` |
| C | sí | La regla de la B ya la incluye. No alcanza: mirá la D |
| D | no hace falta | `misa.pdf` es `-rw-------` y de otra cuenta. Se corrige el archivo: `chmod 644` |
| E | sí | `/etc/atril/instrumentos.csv r,` |
| F | no | El índice ya no usa a los solistas |

El renglón D no tiene ruta porque no lo frena una regla de archivo. Root necesita esa capability para leer un archivo que sus permisos le niegan. Agregar `capability dac_read_search,` también hace andar el índice. Es más de lo que hace falta: vale para todos los archivos que el perfil deja leer. Si la elegiste diciendo eso, cuenta.

Para las carpetas, sirve también `/srv/atril/originales/**/ r,` con `/srv/atril/originales/**.pdf r,`. Alcanza a todas las carpetas de adentro, también a `prestadas`: decidilo sabiéndolo. No sirve `/srv/atril/** r,`: abre `contratos`.

**b.** El perfil se aplica cuando se ejecuta `/opt/atril/indice.py`. Con `python3` adelante, lo que se ejecuta es `/usr/bin/python3`, y corre sin perfil. Por eso leyó el archivo y no quedó ningún renglón. Se cambia la tarea para que ejecute `/opt/atril/indice.py` por su ruta. Si la pasás a un servicio de systemd, también podés nombrar el perfil con `AppArmorProfile=indice`.

**c. En Windows:**

| | ¿Se permite? | Qué lo decide |
| --- | --- | --- |
| g | sí | La 1 no es para Amparo. La 2 da `RD`; la 3, `WD` y `AD`. No falta nada |
| h | no | La 1: niega `WD` y `AD`, que hacen falta |
| i | sí | La 2. La 1 no niega `RD`, así que se sigue |
| j | no | La 4 se saltea, porque ese grupo está solo para negar. Se acaba la lista y falta `RD` |
| k | no | El token se armó ayer, sin `Musicos`. La lista está bien: hay que reiniciar el servicio |

**El objetivo 2 queda en «logrado»** si coinciden las respuestas y quién las decide, en los tres bloques.

## 3. ¿Ya corre el arreglo?

La fila que vale es la de `trixie`.

| Equipo | ¿Corre el arreglo? | El dato | Qué hacés |
| --- | --- | --- | --- |
| `atril` | **no** | `maps` dice `(deleted)`: el proceso usa el archivo viejo, de la `u10`, que es anterior a `u11`. La `u12` trae el arreglo, pero todavía no corre | Reiniciar `partituras` y volver a mirar |
| `tablero` | **no** | `u8` es anterior a `u11`. El número se compara como número | Actualizar y reiniciar el servicio |
| `afinador` | **no se puede saber** | No es el paquete que publicó Debian. El número lo puso quien lo armó | Instalar el de Debian, reiniciar y mirar qué más vino de ahí |

En `tablero`, que no diga `(deleted)` quiere decir que corre lo instalado. Lo instalado es lo que está mal. En `afinador`, `5.4.0-1` es más alto que todo, y no prueba qué código tiene adentro.

**El objetivo 3 queda en «logrado»** si coinciden las tres respuestas, con su dato y con lo que hacés.

## 4. Una clave a la vista

**a.** Cualquier cuenta de `atril` la podía ver con `systemctl show partituras -p Environment` o con `systemctl cat partituras`. También estaba en el entorno de `qpdf`.

**b.** Falta que `tablero` pase a la nueva: R4 lo muestra con `a1`. Falta retirar `a1` y comprobar que se rechaza. Que un servicio ande con `a2` no dice nada de `a1`.

**c. Los pasos:**

1. Emitir `a2`. Las dos sirven.
2. En `atril`, guardar `a2` en su archivo de root, con la unidad nueva, y reiniciar `partituras`.
3. Lo mismo en `tablero`.
4. Mirar en el registro de `afinador` que los dos usaron `a2`.
5. Retirar `a1` en `afinador`.
6. Probar: los dos servicios andan y un pedido con `a1` se rechaza.
7. Buscar quién hizo R6.

**d.** **R7**, a las 12:00:04. Recién ahí los dos servicios usaron `a2`. R6 muestra que alguien pidió con `a1` desde `atril`, doce minutos después de que `partituras` se reiniciara. No dice quién ni con qué programa: puede ser un script olvidado o alguien que copió la clave. Eso no es un motivo para esperar. Es uno más para retirarla.

## 5. Los dos lados

| Tiene que andar | Tiene que fallar |
| --- | --- |
| Un cuadernillo con una partitura prestada se guarda | Con la misma unidad, leer `contratos/solistas.csv` |
| `partituras` consigue la afinación con `a2` | Con la misma unidad, leer un archivo de `/home` |
| `tablero` consigue la afinación con `a2` | Con la misma unidad, escribir en una carpeta de prueba de `/srv` donde cualquier cuenta puede escribir |
| El índice, en enforce, incluye `vals.pdf` y `misa.pdf` | El índice, en enforce, intenta leer `solistas.csv`: queda un renglón `DENIED` |
| `maps` de `partituras` ya no dice `(deleted)` | Un pedido a `afinador` con `a1` |

Para las tres primeras de la derecha hace falta un programa que lo intente, corrido con la misma unidad. `partituras` nunca lo intenta, así que mirar que funciona no lo prueba. Usá archivos y carpetas que los permisos comunes le dejarían abrir: si no, no sabés si lo frenó la unidad.

**Un límite.** Las pruebas contestan por lo que intentan. No dicen si alguien leyó algo con la capability de antes, ni quién copió `a1`.

**El objetivo 4 queda en «logrado»** si:

- en la 4a nombraste dos lugares o maneras de ver `a1`, y quién, y en la 4b, qué falta;
- ningún servicio se queda sin clave en tu orden, y `a1` se retira al final;
- nombraste R7, y qué muestra R6 y qué no;
- hay cuatro pruebas que andan y cuatro que fallan, ciertas con lo que escribiste, y tocan la unidad, el perfil y la clave;
- el límite es verdadero.

## Cómo seguir

Si los cuatro están en «logrado», elegí un dato de cada uno, comprobalo y cerrá el desafío. Si uno quedó en «todavía no», corregí esa parte y volvé a comparar.

Si un asistente te dijo otra cosa, pedile la línea, la entrada o el renglón que lo decide y seguilo vos en el caso.

Para ver que lo entendiste, contestá sin mirar: ¿qué cambiaría en la unidad si `partituras` tuviera que atender en el puerto 80? ¿Y si `a1` permitiera borrar las afinaciones?

> **Fuente:** qué hace cada directiva, de [systemd.exec(5)](https://manpages.debian.org/trixie/systemd/systemd.exec.5.en.html), y cómo se activa una unidad desde un timer, de [systemd.timer(5)](https://manpages.debian.org/trixie/systemd/systemd.timer.5.en.html); los perfiles, de [apparmor.d(5)](https://manpages.debian.org/trixie/apparmor/apparmor.d.5.en.html); el orden de las versiones, de [deb-version(7)](https://manpages.debian.org/trixie/dpkg-dev/deb-version.7.en.html). Son manuales en inglés y solo se enlazan. Cómo se recorre una lista de Windows, de [How AccessCheck Works](https://learn.microsoft.com/en-us/windows/win32/secauthz/how-dacls-control-access-to-an-object), y el grupo que sirve solo para negar, de [SID Attributes in an Access Token](https://learn.microsoft.com/en-us/windows/win32/secauthz/sid-attributes-in-an-access-token), de Microsoft, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es); cambios: resumen en español y casos propios. El 23 de diciembre de 2026 corrimos la unidad de hoy, la misma con `strict`, la solución, la variante con `TemporaryFileSystem` y el timer con el systemd de Debian 13, en un contenedor de prueba. Un programa nuestro hizo de `partituras` e intentó lo que está permitido y lo que no. El perfil lo corrimos en Ubuntu 24.04. No corrimos la parte de Windows ni la conexión con `afinador`: se siguieron a mano.
