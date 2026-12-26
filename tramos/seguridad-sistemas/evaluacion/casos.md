# Casos para validarte Seguridad de sistemas e identidad

Dos casos, cada uno con su variante. Todos son **ficticios** y ninguno sale de las clases: mezclan lo que viste de la clase 1 a la 15. Ningún caso dice qué clase aplica. Parte del trabajo es elegirla.

**Se resuelven en papel.** No hace falta abrir una terminal, ni `sudo`, ni una máquina virtual. Los equipos, las personas y las salidas son inventados: las salidas están recortadas, y las escribimos para el caso. El [README](README.md) dice qué comprobamos en un Debian de verdad y qué no. Las direcciones son de documentación.

## Cómo se usan

1. **Respondé.** Elegí un caso (A o B) y respondelo **sin apuntes, sin buscar y sin ayuda**, por escrito o en voz alta grabándote. Las preguntas van en orden: contestá cada una antes de leer lo que sigue. La 2 nombra los arreglos, así que si la leés antes te contesta la 1. Calculá entre 70 y 100 minutos para responder y unos 25 para cotejar; es una estimación, no un límite. Podés hacer una pausa después de la pregunta 2.
2. **Anotá tu confianza.** Antes de comparar, poné de 1 (muy poca) a 5 (mucha) en cada pregunta.
3. **Compará y marcá.** En «Para comparar», leé primero solo el dato de la pregunta 2. Frená ahí y escribí si acertaste, por qué y qué no demuestra ese dato. Después leé el resto y marcá la [lista](lista.md) con tu frase al lado de cada casilla.
4. **Otro día, la variante.** Sin mirar lo anterior, resolvé la variante del mismo caso (A2 o B2) y repetí los pasos 2 y 3. Cambia lo que se apartó y dónde está: no esperes la misma respuesta.

Si un criterio queda en «todavía no», la lista dice qué repasar y cómo seguir. El [examinador](examinador.md) es opcional: un texto para pegar en tu propio asistente, que te toma un oral de práctica con casos nuevos y no decide si aprobaste.

Cada caso trae seis preguntas, una por criterio de la lista. Primero, un equipo que se apartó de su tabla de accesos. Después, un registro, dos tokens, una decisión de permisos y dos preguntas de tramos anteriores. Lo que hace falta y no se vio en las clases está explicado en el caso.

**Lo que vale para los cuatro casos**

- **Los equipos** tienen Debian 13. La tabla es lo previsto. Una cosa **se apartó** si una salida muestra que no cumple su fila; si rompe más de una, alcanza con nombrar una. Lo que la fila deja libre puede cambiar sin apartarse. Que quien administra puede todo con `sudo`, tomalo como comprobado.
- **La sonda** es una orden de prueba que corre con la misma cuenta y las mismas opciones de aislamiento que el servicio. Muestra qué podría hacer un programa en ese lugar.
- **El registro.** Está completo en lo que las reglas mandan anotar, y nadie lo cambió. Las horas son del reloj del equipo, salvo que el caso diga otra cosa. En las líneas de auditoría la fecha va mes/día/año.
- **Dos respuestas para clasificar una frase.** *Lo demuestra*: las líneas del caso, solas o juntas, alcanzan para afirmarla. *No lo demuestra*: no alcanzan, o dicen lo contrario.
- **Los tokens.** La firma de cada uno ya se comprobó con la clave del emisor previsto, y está bien. `exp` es la hora desde la cual ya no se acepta. Se acepta un token solo si se cumplen todas las comprobaciones que nombra el caso.

---

## Caso A · La fábrica de alfajores

Es 1 de diciembre. Una fábrica de alfajores tiene un equipo, `dulce`, con el servicio `pedidos`. Este servicio le pide datos a otro, `deposito`, con una clave.

| Quién o qué | Lo previsto |
|---|---|
| Noelia | Entra con su clave de SSH. Administra: puede todo con `sudo` |
| Bastián | Entra con su clave. Con `sudo` puede reiniciar `pedidos.service` y nada más |
| Rufina | Entra con su clave. No puede nada con `sudo` |
| Edgar | Se fue el 27 de noviembre. No entra por ningún camino |
| Todas las cuentas | Nadie entra con contraseña, ni escribiéndola ni contestando preguntas |
| `pedidos` | Corre con su propia cuenta. Lee `/srv/alfajores` y no escribe ahí. Escribe en `/var/lib/pedidos`. No lee `/srv/sueldos` |
| Clave para `deposito` | Sirve la `k5`. La `k4` está retirada |
| Copia de seguridad | Programada una vez por día, entre la 1:00 y las 5:00. La hora exacta queda libre |

Noelia entró con su clave y sacó estas salidas con `sudo`. Bastián entró con la suya esa misma mañana.

```text
S1  sshd -T, tres renglones
    pubkeyauthentication yes · passwordauthentication no · kbdinteractiveauthentication no

S2  passwd -S edgar                     edgar L 2026-11-27 0 99999 7 -1
    chage -l edgar                      Account expires : never
    /home/edgar/.ssh/authorized_keys    ecdsa-sha2-nistp384 AAAA…hQ== edgar@portatil

S3  sudo -l -U bastian                  (root) /usr/bin/systemctl restart pedidos*

S4  systemctl cat pedidos.service
    [Service]
    User=pedidos
    StateDirectory=pedidos
    StateDirectoryMode=0750
    ProtectSystem=strict
    NoNewPrivileges=yes
    ExecStart=/usr/bin/python3 /srv/alfajores/pedidos.py

S5  Sonda de pedidos
    leer /srv/alfajores/pedidos.csv        sí
    leer /srv/sueldos/noviembre.csv        sí
    escribir en /srv/alfajores             no
    escribir en /var/lib/pedidos           sí

S6  Pedido a deposito                   con k5: 200 · con k4: 401

S7  Copia de seguridad                  hoy: OnCalendar=*-*-* 03:40:00
                                        anotado en octubre: 02:15:00
```

En `sshd`, lo que no se muestra está como viene en Debian. En la regla de `sudo`, `*` acepta cualquier texto, también espacios. `sshd` y `pedidos` se reiniciaron ayer, con estos mismos archivos.

1. **Qué se apartó.** Hay **tres** cosas que se apartaron. Para cada una: qué fila rompe, qué salida la muestra y qué podría pasar por eso. Después decí qué cambió sin apartarse, y qué fila ninguna salida alcanza a comprobar, con la orden que usarías para mirarla. Escribí también un arreglo mínimo para cada una. **Hacelo antes de seguir leyendo: la pregunta 2 los nombra.**
2. **El arreglo y lo que esperás.** Noelia aplica los arreglos en dos veces:
   - **A las 11:00** corre `usermod -e 1 edgar`. En la unidad de `pedidos` agrega `InaccessiblePaths=/srv/sueldos` y corre `systemctl daemon-reload`. No reinicia nada y no toca la regla de `sudo`.
   - **A las 12:00** cambia la regla de Bastián por `/usr/bin/systemctl restart pedidos.service` y reinicia `pedidos`.

   Escribí qué esperás en cada prueba a las 11:10 y a las 12:10, y por qué:
   - P1: Edgar intenta entrar con su clave.
   - P2: ¿`sudo` le permite a Bastián `systemctl restart pedidos.service`? Se le pregunta a `sudo`, sin correr nada.
   - P3: ¿Y `systemctl restart pedidos.service ssh.service`?
   - P4: Noelia, como `root`, lista `/srv/sueldos` tal como lo ve el proceso de `pedidos` que está corriendo.
   - P5: `pedidos` contesta un pedido.

   ¿Qué más volverías a probar antes de darlo por terminado?

**El registro.** Es 3 de diciembre y todo lo anterior ya está arreglado. Hay una regla de auditoría sobre `/srv/sueldos` que anota lo que se abre para escribir y los cambios de permisos: `-p wa`. Los números de cuenta son 1000 para `noelia`, 1001 para `bastian` y 1002 para `rufina`.

```text
R1  type=LOGIN msg=audit(12/03/26 16:02:10.114:210) : pid=2210 uid=root
      old-auid=unset auid=noelia old-ses=4294967295 ses=14 res=yes
R2  type=USER_CMD msg=audit(12/03/26 16:05:31.420:233) : pid=2290 uid=noelia auid=noelia ses=14
      msg='cwd=/home/noelia cmd=tee -a /srv/sueldos/noviembre.csv exe=/usr/bin/sudo res=success'
R3  type=PATH msg=audit(12/03/26 16:05:31.460:236) : item=0 name=/srv/sueldos/noviembre.csv
    type=SYSCALL msg=audit(12/03/26 16:05:31.460:236) : syscall=openat success=yes
      a2=O_WRONLY|O_CREAT|O_APPEND pid=2293 auid=noelia uid=root ses=14 comm=tee exe=/usr/bin/tee
R4  journal, 16:20:02
      SYSLOG_IDENTIFIER=sudo  _COMM=logger  _UID=1002
      MESSAGE=noelia : PWD=/home/noelia ; USER=root ; COMMAND=/usr/bin/rm /srv/sueldos/octubre.csv
R5  stat, corrido a las 18:00
      /srv/sueldos/noviembre.csv   Modify: 2026-12-03 09:12:44
```

3. **Lo que demuestra.** Clasificá cada frase como «lo demuestra» o «no lo demuestra» y citá la línea y el campo. En las que no, decí qué línea la contradice o qué falta.
   - a) «Desde la sesión 14, abierta con la cuenta `noelia`, se pidió con `sudo` correr `tee -a` sobre `noviembre.csv`.»
   - b) «A las 16:05 se agregó un renglón a `noviembre.csv`.»
   - c) «El proceso que abrió `noviembre.csv` para escribir corría como `root`, y venía de una sesión de `noelia`.»
   - d) «A las 16:20, Noelia pidió con `sudo` borrar `octubre.csv`.»
   - e) «Esa tarde nadie leyó `noviembre.csv`.»

**Los tokens.** Rufina entra a la aplicación `vales` con la cuenta que tiene en el proveedor de la fábrica. Son las 10:20:00. `vales` comprueba el emisor, que `vales` esté entre los destinatarios, el vencimiento sin ningún margen y el nonce que inventó para ese intento. También confía en `turnos`, otra aplicación de la fábrica. Llegan dos tokens de identidad, en dos intentos distintos:

```text
        T1                              T2
iss     https://entrada.dulce.test      https://entrada.dulce.test
sub     rufina-08                       rufina-08
aud     ["vales", "turnos"]             vales
azp     vales                           vales
exp     10:20:30                        10:34:00
nonce   n-71-q8                         n-64-c2

El intento de cada uno guardó     n-71-q8 (T1)     n-72-w5 (T2)
```

4. **Dos tokens.** ¿Se acepta cada uno? Nombrá el campo que decide el rechazo, y qué cosa rara del otro no alcanza para rechazarlo. Después decí dos cosas que el token aceptado no dice.
5. **Una decisión de permisos.** Rufina tiene que leer `/var/lib/pedidos/errores.txt`, sin cambiarlo. En esa carpeta también está `clientes.csv`, que no tiene que leer. Rufina no está en el grupo `pedidos`. Tiene una contraseña, que solo le pide `sudo`. La tabla se va a actualizar con lo que se decida. Hay tres propuestas:

   ```text
   drwxr-x---  pedidos pedidos  /var/lib/pedidos
   -rw-r-----  pedidos pedidos  /var/lib/pedidos/errores.txt
   -rw-r-----  pedidos pedidos  /var/lib/pedidos/clientes.csv
   ```

   - Bastián: agregar a Rufina al grupo `sudo`.
   - Edgar había dejado escrita una regla, que nadie puso en `sudo`: `rufina ALL=(root) /usr/bin/less /var/lib/pedidos/errores.txt`. Con `less` abierto se puede ver otro archivo (`:e`) y correr un comando (`!`).
   - Noelia: `rufina ALL=(pedidos) /usr/bin/cat /var/lib/pedidos/errores.txt`.

   ¿Qué consigue y qué deja de más cada una? Elegí o escribí la tuya. Decí una prueba que tiene que pasar y una que tiene que fallar.
6. **Dos tramos anteriores.** **(a)** De *Arquitectura de computadoras y sistemas operativos*: alguien propone dejar `errores.txt` en `-rw-r--r--` y no tocar nada más. ¿Podría leerlo Rufina, sin `sudo`? ¿Qué permiso decide? **(b)** De *Introducción a la seguridad*: la defensa en capas combina prevenir, detectar y responder. ¿Qué capa es el vencimiento de la cuenta de Edgar y cuál la regla de auditoría? ¿Qué capa falta si nadie sabe qué hacer cuando aparece una línea que no esperaba?

### Para comparar (A)

**Dato de la pregunta 2.**

```text
                                              11:10            12:10
P1  Edgar, con su clave                       no entra         no entra
P2  Bastián, restart pedidos.service          permitido        permitido
P3  Bastián, restart pedidos.service y ssh    permitido        no permitido
P4  /srv/sueldos, como lo ve el proceso       noviembre.csv    nada
P5  pedidos contesta                          sí               sí
```

¿Acertaste? Explicá la coincidencia o la diferencia, y qué no demuestran estos datos. **Escribilo antes de seguir leyendo.**

- **Qué se apartó.**
  - **Edgar (S2).** La `L` dice que la contraseña está bloqueada, y nada más. La cuenta no vence, su clave sigue en el archivo y `sshd` acepta claves (S1). Puede entrar.
  - **La regla de Bastián (S3).** El `*` del final acepta también un espacio y otro nombre: `restart pedidos.service ssh.service`. Puede reiniciar otros servicios.
  - **`pedidos` y los sueldos (S5).** La sonda pudo leer `noviembre.csv`. `ProtectSystem=strict` (S4) impide escribir, no leer.
  - **Cambió sin apartarse:** la hora de la copia (S7). Las 3:40 están adentro de lo que la fila deja libre.
  - **Sin comprobar:** la fila de Rufina. Ninguna salida muestra si entra ni qué puede con `sudo`. Se mira con `sudo -l -U rufina` y pidiéndole que entre con su clave. Clases 1, 5, 6 y 15.
- **El arreglo.** Vencer la cuenta de Edgar. También sirve sacar su clave de `authorized_keys`, y es mejor hacer las dos cosas. Escribir en la regla el nombre completo, sin `*`. Impedir la lectura con `InaccessiblePaths=/srv/sueldos` y reiniciar el servicio. Vale también sacarle el permiso de lectura a la cuenta `pedidos` sobre esa carpeta.
- **Lo que esperás en cada ronda.**
  - **P1:** el vencimiento se mira al entrar, así que vale enseguida.
  - **P2 y P3:** la regla vieja dejaba las dos cosas. La nueva deja solo la primera. Mirar solo P2 no habría mostrado el cambio.
  - **P4:** a las 11:10, el archivo de la unidad ya dice otra cosa y el proceso es el de antes. `daemon-reload` relee la unidad; el proceso empieza a vivir con esa regla al reiniciar.
  - **No demuestran** que a Edgar no le quede una sesión abierta o un programa corriendo de antes: el vencimiento no los corta. Se mira con `ps -u edgar`. Tampoco dicen nada de la fila de Rufina.
  - **Antes de terminar** se prueba la tabla entera, también lo que no se tocó: que Noelia y Bastián sigan entrando, que `pedidos` siga escribiendo en su carpeta y que la `k4` siga sin servir. Clases 1, 5, 6 y 15.
- **Lo que demuestra el registro.**
  - **a)** Lo demuestra. R1 une la sesión 14 con `auid=noelia`. R2 trae `ses=14` y el `cmd`.
  - **b)** No lo demuestra. R3 muestra que se **abrió** para escribir. Abrir no es cambiar: `tee -a` sin nada para agregar abre igual. Y R5 dice que la última modificación fue a las 09:12.
  - **c)** Lo demuestra. En R3, `uid=root` dice con qué cuenta corría, y `auid=noelia` con `ses=14`, de qué sesión venía.
  - **d)** No lo demuestra. R4 parece de `sudo`, pero `SYSLOG_IDENTIFIER` y `MESSAGE` los elige quien escribe. Los campos con `_` los pone el journal: fue `logger`, desde la cuenta 1002, `rufina`. Tampoco prueba que lo haya escrito Rufina en persona.
  - **e)** No lo demuestra. La regla es `-p wa`: las lecturas no se anotan. Que no haya líneas no dice nada.
  - Clase 11.
- **Dos tokens.** **T1 se acepta.** Vence en 30 segundos y nombra dos destinatarios, y ninguna de las dos cosas lo descarta: todavía no venció, `vales` está en la lista y confía en `turnos`. **T2 se rechaza por el nonce**: trae `n-64-c2` y ese intento había guardado `n-72-w5`. Es la respuesta a otro intento, aunque todo lo demás esté bien. T1 **no dice** qué puede hacer Rufina en `vales`: eso lo decide la aplicación. Tampoco que en el teclado esté Rufina en persona. Clase 13.
- **Una decisión de permisos.** El grupo `sudo` le da todo. La regla con `less` la deja leer el archivo, y también abrir cualquier otro o correr un comando como `root`. La de Noelia alcanza: corre un programa que solo muestra, con ese archivo exacto y con la cuenta `pedidos`, no `root`. Agregarla al grupo `pedidos` le dejaría leer también `clientes.csv`. **Tiene que pasar:** `sudo -u pedidos /usr/bin/cat /var/lib/pedidos/errores.txt`. **Tiene que fallar:** lo mismo con `clientes.csv`. Vale otra solución que dé solo eso: por ejemplo, una ACL que le dé `x` en la carpeta y lectura en ese archivo, o una copia en una carpeta que ella lea, si decís quién la hace. Clase 5.
- **Dos tramos anteriores.** **(a)** No. Rufina no es la dueña ni está en el grupo, así que en la carpeta le tocan los permisos de las demás: `---`. Sin `x` en la carpeta no llega al archivo, diga lo que diga el archivo. Arquitectura, clase 9. **(b)** El vencimiento previene: frena la entrada. La regla de auditoría detecta: deja ver que algo pasó. Falta responder: quién mira, qué hace primero y a quién le avisa. Introducción a la seguridad, clase 14.

---

## Caso A2 · Variante (otro día)

Es 9 de diciembre. Una cristalería tiene un equipo, `copa`, con el servicio `catalogo`. Este servicio le pregunta las existencias a otro, `stock`, con una clave que empieza con `cri_`.

| Quién o qué | Lo previsto |
|---|---|
| Samuel | Entra con su clave de SSH. Administra: puede todo con `sudo` |
| Yamila | Entra con su clave. Con `sudo` puede editar `/etc/catalogo/precios.conf`, con `sudoedit`, y nada más |
| Otto | Entra con su clave. No puede nada con `sudo`. Lee el registro del equipo, para avisar si algo falla |
| Perla | Trabajó hasta el 4 de diciembre. No entra por ningún camino y no le queda nada corriendo |
| Claves de SSH | Cada persona tiene una sola: la de la huella que anotó Samuel |
| `catalogo` | Corre con su propia cuenta |
| Clave para `stock` | La conocen el servicio y Samuel, nadie más |
| Registro | Lo que tiene más de 60 días se borra. Un plazo más corto queda libre |

Samuel entró con su clave y sacó estas salidas con `sudo`. Yamila y Otto entraron con la suya esa misma mañana.

```text
S1  sshd -T, tres renglones
    pubkeyauthentication yes · passwordauthentication no · kbdinteractiveauthentication no

S2  chage -l perla                      Account expires : Dec 05, 2026
    authorized_keys de perla            1 renglón
    ps -u perla -o pid,lstart,args      4417  Thu Dec  3 18:20:11 2026  python3 /home/perla/subir.py

S3  sudo -l -U yamila                   (ALL : ALL) ALL
                                        (root) sudoedit /etc/catalogo/precios.conf
    sudo -l -U otto                     User otto is not allowed to run sudo on copa.

S4  authorized_keys, cuántos renglones  samuel: 1 · yamila: 1 · otto: 1

S5  systemctl cat catalogo.service
    [Service]
    User=catalogo
    LoadCredential=stock:/etc/catalogo/stock.clave
    Environment=NIVEL=detalle
    SyslogIdentifier=catalogo
    ExecStart=/usr/bin/python3 /opt/catalogo/catalogo.py

S6  journalctl -u catalogo, corrido con la cuenta otto, el último renglón
    Dec 09 08:00:02 copa catalogo[812]: pido copas.csv a stock con la clave cri_7Hq2…

S7  Registro                            hoy: MaxRetentionSec=45day
                                        anotado en octubre: 30day
```

El `(ALL : ALL) ALL` de S3 viene del grupo `sudo`. Con `NIVEL=detalle`, `catalogo` escribe en el registro cada pedido entero. Sin esa opción, escribe solo si hubo un error, y no pone la clave. `stock` acepta la clave `c7`, que es la que se ve en S6. Samuel puede emitir otra, `c8`, y retirar cualquiera de las dos. `catalogo` se reinició ayer, con esta misma unidad.

1. **Qué se apartó.** Hay **tres** cosas que se apartaron. Para cada una: qué fila rompe, qué salida la muestra y qué podría pasar por eso. Después decí qué cambió sin apartarse, y qué fila ninguna salida alcanza a comprobar, con la orden que usarías para mirarla. Escribí también un arreglo mínimo para cada una. **Hacelo antes de seguir leyendo: la pregunta 2 los nombra.**
2. **El arreglo y lo que esperás.** Samuel aplica los arreglos en dos veces:
   - **A las 15:00** saca a Yamila del grupo `sudo`. Saca `NIVEL=detalle` de la unidad, corre `systemctl daemon-reload` y reinicia `catalogo`.
   - **A las 16:00** emite `c8`, se la entrega a `catalogo`, lo reinicia y retira `c7`. Después corta los procesos de Perla.

   Escribí qué esperás en cada prueba a las 15:10 y a las 16:10, y por qué:
   - P1: Yamila entra de nuevo y pide `sudo systemctl stop catalogo`.
   - P2: Yamila edita `precios.conf` con `sudoedit`.
   - P3: Otto busca `cri_` en todo el registro guardado de `catalogo`.
   - P4: Samuel le hace un pedido a `stock` con `c7`.
   - P5: `ps -u perla`.

   ¿Qué más volverías a probar antes de darlo por terminado?

**El registro.** Es 11 de diciembre y todo lo anterior ya está arreglado. En `copa` trabaja también un agente de IA, `agente-copas`, que corre con su propia cuenta. Para tocar los datos pasa por una puerta, que anota cada pedido: quién llama, a nombre de quién (`sub`) y qué decidió. Una regla de auditoría anota cada intento de abrir `/srv/cristal/copas.csv` para escribir, salga bien o mal.

```text
R1  puerta  17:02:10  llama=agente-copas sub=otto act=agente-copas jti=c-36
              pide=stock:leer copas.csv       aceptado
R2  puerta  17:04:55  llama=agente-copas sub=otto act=agente-copas jti=c-36
              pide=stock:escribir copas.csv   rechazado: permiso
R3  type=PATH msg=audit(12/11/26 17:06:20.808:512) : item=0 name=/srv/cristal/copas.csv
    type=SYSCALL msg=audit(12/11/26 17:06:20.808:512) : syscall=openat success=no exit=EACCES
      a2=O_WRONLY|O_CREAT|O_TRUNC ppid=1 pid=5120 auid=unset uid=agente-copas ses=unset comm=python3
R4  mensaje del agente en el chat, 17:08:00
      Listo: actualicé copas.csv, como me pidió Otto.
R5  stat, corrido a las 18:00
      /srv/cristal/copas.csv   Modify: 2026-12-11 11:30:05
```

3. **Lo que demuestra.** Clasificá cada frase como «lo demuestra» o «no lo demuestra» y citá la línea y el campo. En las que no, decí qué línea la contradice o qué falta.
   - a) «El agente actualizó `copas.csv` esa tarde.»
   - b) «La puerta aceptó un pedido de lectura que hizo `agente-copas` a nombre de `otto`.»
   - c) «Un proceso con la cuenta `agente-copas` intentó abrir `copas.csv` para escribir, y el sistema no lo dejó.»
   - d) «El intento de las 17:06 salió de una sesión que Otto abrió en `copa`.»
   - e) «Otto le pidió al agente que cambiara `copas.csv`.»

**Los tokens.** Son las 12:05:00. La puerta de `stock` comprueba el emisor, que `aud` sea `stock`, el vencimiento sin ningún margen, que quien llama sea el de `act` y que lo pedido esté en `scope`. El emisor es el previsto en los dos, y quien llama ya mostró su propia credencial. Llegan dos pedidos, los dos para **leer** `copas.csv`:

```text
              T1                            T2
llama         agente-copas                  agente-envios
sub           otto                          samuel
act           agente-copas                  agente-copas
aud           stock                         stock
scope         stock:leer                    stock:leer stock:escribir
exp           12:06:00                      12:15:00
jti           c-40                          c-38
```

4. **Dos tokens.** ¿Se acepta cada uno? Nombrá el campo que decide el rechazo, y qué cosa rara del otro no alcanza para rechazarlo. Después decí dos cosas que el token aceptado no dice.
5. **Una decisión de permisos.** `catalogo` tiene que leer las fotos de `/srv/cristal/fotos`, sin cambiarlas. En el grupo `fotos` está solo Otto, que las carga; las nuevas quedan con el mismo grupo y los mismos permisos. Yamila no tiene que verlas. Hay tres propuestas:

   ```text
   drwxr-x---  otto fotos  /srv/cristal/fotos
   -rw-r-----  otto fotos  /srv/cristal/fotos/copa-azul.jpg
   ```

   - Otto: `chmod -R o+rX /srv/cristal/fotos`, que les da lectura a las demás cuentas.
   - Yamila: que `catalogo` corra con `User=root`.
   - Samuel: agregar `SupplementaryGroups=fotos` a la unidad, que suma ese grupo solo a este servicio.

   ¿Qué consigue y qué deja de más cada una? Elegí o escribí la tuya. Decí una prueba que tiene que pasar y una que tiene que fallar.
6. **Dos tramos anteriores.** **(a)** De *Arquitectura de computadoras y sistemas operativos*: alguien propone pasar `catalogo` a un contenedor en el mismo equipo, «así tiene su propio kernel y una falla del kernel de `copa` no le importa». ¿Qué está mal, y qué habría que usar para que tenga un kernel propio? **(b)** De *Introducción a la seguridad*: Samuel borra los domicilios de los clientes y deja de pedirlos, porque no hacen falta. Además contrata un seguro que le devuelve una parte de lo que cueste una filtración. ¿Qué respuesta al riesgo de que se filtren los domicilios es cada una? ¿Qué no arregla la segunda?

### Para comparar (A2)

**Dato de la pregunta 2.**

```text
                                    15:10                      16:10
P1  Yamila, stop catalogo           no permitido               no permitido
P2  Yamila, sudoedit precios.conf   sí                         sí
P3  Otto busca cri_                 aparece, hasta las 15:00   aparece, hasta las 15:00
P4  stock, con c7                   200                        401
P5  ps -u perla                     4417, subir.py             nada
```

¿Acertaste? Explicá la coincidencia o la diferencia, y qué no demuestran estos datos. **Escribilo antes de seguir leyendo.**

- **Qué se apartó.**
  - **Perla (S2).** La cuenta venció y ya no entra, aunque su clave siga en el archivo. Pero `subir.py` corre desde el 3 de diciembre: el vencimiento se mira al entrar y no corta lo que ya estaba.
  - **Yamila (S3).** Tiene la regla que corresponde y, además, `(ALL : ALL) ALL`. Puede todo como `root`. Las reglas de `sudo` se suman: la chica no achica a la grande.
  - **La clave de `stock` (S5 y S6).** `NIVEL=detalle` la escribe en el registro, y Otto lo lee. La conoce alguien más.
  - **Cambió sin apartarse:** cuánto se guarda el registro (S7). Con 45 días, lo que pasa de 60 también se borra.
  - **Sin comprobar:** la fila de las claves de SSH. S4 cuenta renglones y no dice **cuál** clave es cada una. Se mira con `ssh-keygen -lf` sobre cada archivo, y se compara la huella con la anotada. Clases 1, 4, 5, 10 y 15.
- **El arreglo.** Cortar los procesos de Perla (`pkill -u perla`). Sacar a Yamila del grupo que le da todo. Sacar `NIVEL=detalle` **y** cambiar la clave: lo que Otto ya vio no se borra. Si solo sacaste la opción, falta la mitad.
- **Lo que esperás en cada ronda.**
  - **P1 y P2:** al salir del grupo se va el permiso grande y queda el chico.
  - **P3:** el renglón viejo sigue ahí a las dos horas. Desde el reinicio no se escriben nuevos. Quitar la opción no borra lo escrito.
  - **P4:** a las 15:10, la clave que se vio **todavía sirve**. Deja de servir cuando `stock` la retira, no cuando `catalogo` empieza a usar otra.
  - **P5:** nada de lo de las 15:00 tocaba a Perla.
  - **No demuestran** que nadie haya usado `c7` mientras se veía: eso se busca en el registro de `stock`. Tampoco que Yamila no tenga una sesión abierta de antes, que conserva los grupos con los que entró. Por eso P1 pide que entre de nuevo.
  - **Antes de terminar** se prueba la tabla entera: que `c8` dé 200, que `catalogo` conteste, que Otto siga leyendo el registro y que Perla siga sin entrar. Clases 1, 5, 10 y 15.
- **Lo que demuestra el registro.**
  - **a)** No lo demuestra. Lo dice el agente (R4), y las otras líneas dicen lo contrario: la puerta rechazó (R2), el sistema no dejó abrir (R3) y el archivo no cambia desde las 11:30 (R5).
  - **b)** Lo demuestra. En R1, `llama`, `sub` y `aceptado`. Muestra a los dos: quién actuó y a nombre de quién.
  - **c)** Lo demuestra. En R3, `uid=agente-copas`, `a2=O_WRONLY|O_CREAT|O_TRUNC` y `success=no exit=EACCES`.
  - **d)** No lo demuestra. `auid=unset` y `ses=unset` dicen que ese proceso no viene del ingreso de una persona. R3 tampoco nombra a Otto.
  - **e)** No lo demuestra. `sub=otto` dice con el permiso de quién actúa, no qué le pidió. Lo afirma solo el mensaje del agente. Falta el registro de lo que Otto escribió.
  - Clases 11 y 14.
- **Dos tokens.** **T1 se acepta.** Le queda un minuto, y todavía no venció. **T2 se rechaza por `act`**: el permiso es para `agente-copas` y quien llama es `agente-envios`. Un token se puede copiar; por eso la puerta mira además la credencial de quien llama. Que tenga un `scope` más grande no lo salva. T1 **no dice** qué le pidió Otto al agente con palabras, ni que el agente vaya a usar bien lo que lea. Clase 14.
- **Una decisión de permisos.** La de Otto consigue que `catalogo` lea, y también que lea cualquier cuenta del equipo, Yamila incluida. La de Yamila consigue que lea, y además le da todo lo que puede `root`, y con eso una falla del servicio vale mucho más. La de Samuel alcanza: el servicio suma un grupo que solo tiene lectura. **Tiene que pasar:** la sonda de `catalogo` lee `copa-azul.jpg`. **Tiene que fallar:** la sonda intenta escribir ahí, o Yamila intenta leer. Agregar la cuenta `catalogo` al grupo `fotos` da un permiso parecido y también vale. Clases 1 y 6.
- **Dos tramos anteriores.** **(a)** Un contenedor usa el kernel del equipo donde corre: una falla del kernel de `copa` le importa igual. Para tener otro kernel hace falta una máquina virtual. Aun así corre sobre `copa`: si el equipo se cae, se cae también. Arquitectura, clase 10. **(b)** Borrar los domicilios y no pedirlos más es **evitar**: lo que no se guarda no se filtra. El seguro es **compartir**: vuelve una parte del costo. También vale si dijiste que transfiere esa parte. No impide la filtración ni hace que los datos vuelvan a ser privados. Introducción a la seguridad, clase 3.

---

## Caso B · El cable carril

Es 14 de diciembre. Un cable carril para turistas tiene un equipo, `cumbre`. Un sensor de viento le manda sus medidas por SSH, y el programa `partes.py` arma el parte del día.

| Quién o qué | Lo previsto |
|---|---|
| Leandro | Entra con su clave de SSH. Administra: puede todo con `sudo` |
| Zoe y Fabio | Cada uno entra con su clave, la de la huella anotada. El comentario del final queda libre. No pueden nada con `sudo` |
| Todas las cuentas | Nadie entra con contraseña, ni escribiéndola ni contestando preguntas |
| Cuenta `viento` | Es la del sensor. Su clave corre `/usr/local/bin/guardar-viento` y nada más: ni otra orden, ni una terminal, ni reenvíos |
| `partes.py` | Lee `/srv/cumbre/datos` y escribe en `/srv/cumbre/partes`. AppArmor le impide leer `/srv/cumbre/legajos` |
| Servicio `tablero` | Corre con la biblioteca del paquete `libvagon2`, versión `2.4.1-3+deb13u2` o posterior, que arregla una falla |

`libvagon2` es inventado. Leandro entró con su clave y sacó estas salidas con `sudo`. Zoe y Fabio entraron con la suya esa misma mañana, y el parte de hoy quedó escrito a las 06:00.

```text
S1  Las opciones de contraseña, en los archivos de sshd
    /etc/ssh/sshd_config
       12  Include /etc/ssh/sshd_config.d/*.conf
       58  PasswordAuthentication no
       62  KbdInteractiveAuthentication no
    /etc/ssh/sshd_config.d/10-visita.conf
        1  PasswordAuthentication yes

S2  authorized_keys de viento
    command="/usr/local/bin/guardar-viento" ecdsa-sha2-nistp384 AAAA…Zw== sensor

S3  ssh-keygen -lf, hoy                       384 SHA256:p4Tn…  zoe@casa  · 384 SHA256:Lk9e…  fabio@base
    anotado en octubre                        384 SHA256:p4Tn…  zoe@oficina · 384 SHA256:Lk9e…  fabio@base
    sudo -l -U zoe, sudo -l -U fabio          not allowed to run sudo on cumbre.

S4  aa-status, el perfil de partes.py         partes, en la lista de complain
    journal, 06:00:03
      apparmor="ALLOWED" operation="open" profile="partes" name="/srv/cumbre/legajos/turnos.txt"
      comm="partes.py" requested_mask="r" denied_mask="r"

S5  /proc/$PID/maps de tablero, el renglón de la biblioteca
    /usr/lib/x86_64-linux-gnu/libvagon.so.2.4.1
```

En `sshd`, lo que no se muestra está como viene en Debian, que permite los reenvíos. `sshd` se reinició ayer, con estos mismos archivos. Zoe, Fabio y Leandro tienen una contraseña puesta. El perfil `partes` permite lo que dice la fila de `partes.py`. Si no puede leer un archivo de otra carpeta, el programa lo saltea y sigue. Un perfil de AppArmor es la lista de lo que puede hacer un programa: en **enforce**, lo que no está en la lista se niega; en **complain**, se anota y pasa.

1. **Qué se apartó.** Hay **tres** cosas que se apartaron. Para cada una: qué fila rompe, qué salida la muestra y qué podría pasar por eso. Después decí qué cambió sin apartarse, y qué fila ninguna salida alcanza a comprobar, con la orden que usarías para mirarla. Escribí también un arreglo mínimo para cada una. **Hacelo antes de seguir leyendo: la pregunta 2 los nombra.**
2. **El arreglo y lo que esperás.** Leandro aplica los arreglos en dos veces:
   - **A las 10:00** cambia `10-visita.conf` para que diga `PasswordAuthentication no`. No recarga `sshd`. En la clave de `viento` agrega `restrict,` adelante de `command=`.
   - **A las 11:00** corre `systemctl reload ssh` y pasa el perfil `partes` a enforce.

   Escribí qué esperás en cada prueba a las 10:10 y a las 11:10, y por qué:
   - P1: qué dice `sshd -T` de `passwordauthentication`.
   - P2: Zoe intenta entrar desde un programa que ofrece solo la contraseña.
   - P3: el sensor manda una medida.
   - P4: con la clave del sensor, alguien pide un reenvío de puerto.
   - P5: `partes.py` corre: ¿lee `legajos`? ¿Escribe el parte?

   ¿Qué más volverías a probar antes de darlo por terminado?

**El registro.** Son líneas de esa misma mañana, de antes de los arreglos. `base` es otro equipo, y nadie comparó su reloj con el de `cumbre`. La regla de auditoría sobre `/srv/cumbre/legajos` anota lecturas y escrituras. Fabio es la cuenta 1002.

```text
R1  cumbre, auditoría
    type=CONFIG_CHANGE msg=audit(12/14/26 09:30:00.120:61) : auid=leandro op=add_rule key=legajos res=yes
R2  cumbre, journal, 09:41:07
      _COMM=sshd-session  _EXE=/usr/lib/openssh/sshd-session  _UID=0
      MESSAGE=Accepted password for fabio from 198.51.100.40 port 51220 ssh2
R3  cumbre, auditoría
    type=LOGIN msg=audit(12/14/26 09:41:07.300:77) : pid=3310 uid=root old-auid=unset auid=fabio ses=9 res=yes
R4  cumbre, auditoría
    type=PATH msg=audit(12/14/26 09:43:30.515:84) : item=0 name=/srv/cumbre/legajos/zoe.txt
    type=SYSCALL msg=audit(12/14/26 09:43:30.515:84) : syscall=openat success=yes
      a2=O_RDONLY pid=3342 auid=fabio uid=fabio ses=9 comm=less exe=/usr/bin/less key=legajos
R5  cumbre, journal, 09:45:12
      SYSLOG_IDENTIFIER=permisos  _COMM=logger  _UID=1002
      MESSAGE=Leandro autorizó a fabio a leer los legajos
R6  base, journal, 09:40:50
      MESSAGE=Accepted publickey for fabio from 198.51.100.40 port 49810 ssh2
```

3. **Lo que demuestra.** Clasificá cada frase como «lo demuestra» o «no lo demuestra» y citá la línea y el campo. En las que no, decí qué línea la contradice o qué falta.
   - a) «Antes de las 09:30 de ese día nadie leyó los legajos.»
   - b) «A las 09:41, alguien entró a la cuenta `fabio` de `cumbre` con contraseña.»
   - c) «Leandro había autorizado esa lectura.»
   - d) «Esa persona entró primero a `base` y 17 segundos después a `cumbre`.»
   - e) «Un proceso con la cuenta `fabio`, de la sesión 9, abrió `zoe.txt` para leerlo.»

**Los tokens.** Son las 09:00:00. La aplicación `boletos` recibe tokens de identidad del proveedor del cable carril. Comprueba el emisor, el destinatario, el vencimiento sin ningún margen, el nonce de ese intento y que `typ` sea `JWT`, sin distinguir mayúsculas. Llegan dos, en dos intentos distintos:

```text
        T1                               T2
typ     jwt                              JWT
iss     https://entrada.cumbre.test      https://entrada.cumbre.test
sub     zoe-15                           leandro-01
aud     boletos                          boletos
iat     08:59:58                         08:50:00
exp     09:04:58                         09:00:00
nonce   v-20-m7                          v-21-r4

El intento de cada uno guardó     v-20-m7 (T1)     v-21-r4 (T2)
```

4. **Dos tokens.** ¿Se acepta cada uno? Nombrá el campo que decide el rechazo, y qué cosa rara del otro no alcanza para rechazarlo. Después decí dos cosas que el token aceptado no dice.
5. **Una decisión de permisos.** La boletería usa un equipo con Windows. Zoe era de temporada y ahora es fija: tiene que poder modificar `precios.xlsx` y Windows no la deja. La sumaron a `Boleteria` y se olvidaron de sacarla de `Temporada`. Hay otras personas que están en los dos grupos, y **no** tienen que modificarlo. Este es el permiso del archivo, en el orden en que Windows lo lee:

   ```text
   1  CUMBRE\Temporada         DENY   escribir, agregar y borrar
   2  CUMBRE\Boleteria         ALLOW  modificar
   3  BUILTIN\Administrators   ALLOW  control total
   ```

   - Fabio: sumar a Zoe a `Administrators`.
   - Zoe: agregar una entrada que diga `CUMBRE\zoe ALLOW modificar`, debajo de las otras.
   - Leandro: sacar a Zoe de `Temporada`, y que cierre la sesión y entre de nuevo.

   ¿Qué consigue y qué deja de más cada una? Elegí o escribí la tuya. Decí una prueba que tiene que pasar y una que tiene que fallar.
6. **Dos tramos anteriores.** **(a)** De *Arquitectura de computadoras y sistemas operativos*: alguien quiere arreglar la fila de las contraseñas con un script de un renglón, `echo 'PasswordAuthentication no' >> /etc/ssh/sshd_config.d/10-visita.conf`, y lo corre **tres veces** sobre el archivo de S1. ¿Cuántos renglones quedan, y qué valor toma `sshd` al recargar? ¿Cómo lo escribirías para que repetirlo dé el mismo resultado, y el correcto? **(b)** De *Introducción a la seguridad*: confidencialidad, integridad y disponibilidad. ¿Cuál rompe la lectura de `zoe.txt` por alguien que no debía? ¿Y cuál se pone en riesgo si, al cerrar las contraseñas, Leandro pierde su clave el día que hay que cambiar algo urgente en `cumbre`?

### Para comparar (B)

**Dato de la pregunta 2.**

```text
                                 10:10          11:10
P1  sshd -T                      no             no
P2  Zoe, solo con contraseña     entra          no entra
P3  el sensor manda una medida   se guarda      se guarda
P4  reenvío, clave del sensor    rechazado      rechazado
P5  partes.py lee legajos        sí             no
    partes.py escribe el parte   sí             sí
```

¿Acertaste? Explicá la coincidencia o la diferencia, y qué no demuestran estos datos. **Escribilo antes de seguir leyendo.**

- **Qué se apartó.**
  - **Las contraseñas (S1).** `sshd` se queda con el **primer** valor que lee. El `Include` está en el renglón 12, así que `10-visita.conf` se lee antes que el `no` del renglón 58. Se puede entrar con contraseña.
  - **La clave del sensor (S2).** `command=` fija la orden, pero no quita lo demás. Falta `restrict`: quien tenga esa clave puede pedir un reenvío y llegar a otros puertos desde `cumbre`.
  - **`partes.py` (S4).** El perfil está en complain: anota y deja pasar. `ALLOWED` con `denied_mask="r"` quiere decir que lo leyó, y que en enforce no habría podido.
  - **Cambió sin apartarse:** el comentario de la clave de Zoe (S3). La huella es la misma, o sea que la clave es la misma.
  - **Sin comprobar:** la fila de `tablero`. S5 dice qué archivo tiene abierto, y como no dice `(deleted)`, que es el que está hoy en el disco. No dice de qué versión es. Se mira con `dpkg-query -W libvagon2`, y `dpkg -S` sobre ese archivo confirma que es de ese paquete. Clases 3, 4, 7, 9 y 15.
- **El arreglo.** Que `10-visita.conf` diga `no`, o borrarlo, y recargar. Poner `restrict,command="…"`. Pasar el perfil a enforce, después de mirar en el registro que no vaya a cortar nada que `partes.py` necesite.
- **Lo que esperás en cada ronda.**
  - **P1 y P2:** `sshd -T` lee los **archivos**, y ya dicen `no`. El `sshd` que atiende los leyó ayer y sigue con lo de antes hasta que se recarga. Por eso se prueba también entrando.
  - **P3 y P4:** `authorized_keys` se lee en cada ingreso, así que `restrict` vale enseguida, sin recargar.
  - **P5:** cambia recién a las 11:00, con enforce. Que siga escribiendo el parte muestra que el perfil no cortó de más.
  - **No demuestran** que nadie haya entrado con contraseña mientras se podía, ni quién lo hizo. Eso está en el registro. Tampoco dicen nada de `tablero`.
  - **Antes de terminar** se prueba la tabla entera: que Zoe y Fabio entren con su clave, que un ingreso contestando preguntas también falle y que la clave del sensor siga sin dar otra orden. Clases 3, 4, 7 y 15.
- **Lo que demuestra el registro.**
  - **a)** No lo demuestra. R1 dice que la regla se agregó a las 09:30. De antes, la auditoría no tiene nada, haya pasado o no. Y S4 muestra una lectura de las 06:00, la de `partes.py`.
  - **b)** Lo demuestra. En R2, `Accepted password for fabio`. Los campos `_COMM`, `_EXE` y `_UID` dicen que lo escribió `sshd`, y no otro programa. Quién tecleó la contraseña no lo dice.
  - **c)** No lo demuestra. En R5, `_COMM=logger` y `_UID=1002`: ese texto lo escribió algo que corría con la propia cuenta `fabio`. Falta algo que venga de Leandro.
  - **d)** No lo demuestra. Las horas de R2 y R6 son de dos relojes que nadie comparó. Con 17 segundos de diferencia, el orden puede ser el otro. Tampoco prueba que sea la misma persona.
  - **e)** Lo demuestra. En R4, `uid=fabio`, `ses=9`, `a2=O_RDONLY` y `success=yes`.
  - Clase 11.
- **Dos tokens.** **T1 se acepta.** Que `typ` esté en minúsculas no lo descarta, porque la comprobación no las distingue. **T2 se rechaza por `exp`**: vence a las 09:00:00 y son las 09:00:00. Desde esa hora ya no se acepta. T1 **no dice** qué puede hacer Zoe en `boletos`. Tampoco si su cuenta del proveedor se dio de baja después de las 08:59:58. Clase 13.
- **Una decisión de permisos.** Con la de Fabio, Zoe pasa a mandar en todo el equipo, y la entrada 1 la sigue frenando: está en `Temporada`. Con la de Zoe tampoco puede: Windows lee en orden, y lo negado en la 1 ya decidió. La de Leandro alcanza: sin `Temporada`, la entrada 1 no le toca, y la 2 le permite. Tiene que entrar de nuevo porque los grupos se anotan en su token al iniciar la sesión. Borrar la entrada 1 también la dejaría, y con ella a las demás personas que están en los dos grupos. **Tiene que pasar:** Zoe entra de nuevo y modifica el archivo. **Tiene que fallar:** lo intenta alguien que sigue en los dos grupos. Clase 8.
- **Dos tramos anteriores.** **(a)** Quedan cuatro: el `yes` del principio y tres `no`. `sshd` toma el primero, `yes`, así que ni siquiera arregló la fila. Hay que decir cómo tiene que **quedar** el archivo, no qué agregarle: con `>` en lugar de `>>`, queda un solo renglón las veces que se corra. Vale también comparar antes y escribir solo si es distinto. Arquitectura, clase 14. **(b)** La lectura rompe la **confidencialidad**. Lo de Leandro pone en riesgo la **disponibilidad**: el equipo anda y quien tiene que usarlo no puede. Por eso se prueba el ingreso con la clave antes de cerrar lo demás, y se guarda una forma de recuperación. Introducción a la seguridad, clase 1.

---

## Caso B2 · Variante (otro día)

Es 18 de diciembre. Una almazara, el lugar donde se hace el aceite de oliva, tiene un equipo, `prensa`. El programa `mezclas.py` calcula las mezclas y corre como servicio.

| Quién o qué | Lo previsto |
|---|---|
| Mirta | Entra con su clave de SSH. Administra: puede todo con `sudo` |
| Hilario | Entra con su clave. No puede nada con `sudo` ni por otro camino |
| Candela | Entra con su clave. Con `sudo` puede correr `/usr/local/bin/limpiar`, sin argumentos, y nada más |
| Todas las cuentas | Nadie entra con contraseña, ni escribiéndola ni contestando preguntas |
| `limpiar` | Borra las planillas viejas de `/srv/almazara/viejos`. La corre solo Candela, con `sudo` |
| `mezclas.py` | AppArmor le impide leer `/srv/almazara/compradores` |
| Paquete `libtolva1` | Instalado en la versión `3.2.1-4+deb13u4` o posterior, que arregla una falla |
| Servicio `etiquetas` | Usa `libtolva1`, y el proceso que corre ya tomó la versión arreglada |

`libtolva1` es inventado. Mirta entró con su clave y sacó estas salidas con `sudo`. Hilario y Candela entraron con la suya esa misma mañana.

```text
S1  sshd -T, cuatro renglones
    pubkeyauthentication yes · passwordauthentication no
    kbdinteractiveauthentication yes · usepam yes

S2  sudo -l -U hilario                  User hilario is not allowed to run sudo on prensa.
    sudo -l -U candela                  (root) /usr/local/bin/limpiar ""

S3  ls -l /usr/local/bin/limpiar        -rwsr-xr-x 1 root root 14480 Dec  2 11:05 /usr/local/bin/limpiar
    ls -ld /srv/almazara/viejos         drwxr-xr-x 2 root root 4096 Dec 17 09:00 /srv/almazara/viejos

S4  systemctl cat mezclas.service, el renglón que arranca el programa
    ExecStart=/usr/bin/python3 /opt/almazara/mezclas.py
    /etc/apparmor.d/mezclas, el primer renglón del perfil
    profile mezclas /opt/almazara/mezclas.py {
    aa-status, el perfil de mezclas.py  mezclas, en la lista de enforce
    /proc/$PID/attr/current del proceso que corre
    unconfined

S5  dpkg-query -W libtolva1, hoy        libtolva1  3.2.1-4+deb13u5
    anotado en noviembre                libtolva1  3.2.1-4+deb13u4
```

`limpiar` es un programa compilado, no un script. En `sudo`, `""` al final quiere decir «sin argumentos». `mezclas.py` empieza con `#!/usr/bin/python3` y tiene permiso de ejecución. Los permisos comunes de `compradores` dejan leer a la cuenta con la que corre, y el perfil permite todo lo demás que necesita. Un perfil de AppArmor es la lista de lo que puede hacer un programa: en **enforce**, lo que no está en la lista se niega. Se aplica cuando se ejecuta la ruta que nombra su primer renglón; `unconfined` es un proceso sin perfil. Mirta, Hilario y Candela tienen una contraseña puesta.

1. **Qué se apartó.** Hay **tres** cosas que se apartaron. Para cada una: qué fila rompe, qué salida la muestra y qué podría pasar por eso. Después decí qué cambió sin apartarse, y qué fila ninguna salida alcanza a comprobar, con la orden que usarías para mirarla. Escribí también un arreglo mínimo para cada una. **Hacelo antes de seguir leyendo: la pregunta 2 los nombra.**
2. **El arreglo y lo que esperás.** Mirta aplica los arreglos en dos veces:
   - **A las 08:00** pone `KbdInteractiveAuthentication no` y corre `systemctl reload ssh`. En `mezclas.service` cambia el renglón por `ExecStart=/opt/almazara/mezclas.py` y corre `systemctl daemon-reload`. No reinicia el servicio.
   - **A las 09:00** reinicia `mezclas` y corre `chmod u-s /usr/local/bin/limpiar`.

   Escribí qué esperás en cada prueba a las 08:10 y a las 09:10, y por qué:
   - P1: Hilario intenta entrar con su contraseña, contestando preguntas.
   - P2: Hilario corre `limpiar`, sin `sudo`. ¿Se borra la planilla vieja que se dejó en la carpeta para la prueba?
   - P3: Candela corre `sudo limpiar`, con otra planilla vieja.
   - P4: qué dice `/proc/$PID/attr/current` del proceso de `mezclas`.
   - P5: ¿`mezclas.py` puede leer `compradores`?

   ¿Qué más volverías a probar antes de darlo por terminado?

**El registro.** Es 21 de diciembre. La oficina usa un equipo con Windows, `oficina`. Las líneas R1 a R4 son de su registro de seguridad: el 4625 es un ingreso que falló y el 4624, uno que salió bien. R5 es de `despacho`, una aplicación inventada que corre en ese mismo equipo y anota cada **cambio** de un lote y no anota las consultas.

```text
R1  07:58:11  4625  Account For Which Logon Failed: mirta    Source: 192.0.2.61   Logon Type: 3
R2  07:58:20  4625  Account For Which Logon Failed: mirta    Source: 192.0.2.61   Logon Type: 3
R3  07:58:34  4624  Subject: -              Logon ID: 0x0
                    New Logon: candela      Logon ID: 0x7A41C
                    Source: 192.0.2.61      Logon Type: 3
R4  08:02:00  4624  Subject: OFICINA$       Logon ID: 0x3E7
                    New Logon: hilario      Logon ID: 0x81B20
                    Source: 127.0.0.1       Logon Type: 2
R5  08:05:12  despacho  lote 218  destino: «Rosario» -> «Mendoza»   Logon ID: 0x7A41C
```

3. **Lo que demuestra.** Clasificá cada frase como «lo demuestra» o «no lo demuestra» y citá la línea y el campo. En las que no, decí qué línea la contradice o qué falta.
   - a) «La sesión `0x81B20` quedó abierta con la cuenta `hilario`, no con `OFICINA$`.»
   - b) «Mirta se equivocó dos veces con su contraseña.»
   - c) «Desde `192.0.2.61` hubo dos intentos fallidos de entrar con la cuenta `mirta`.»
   - d) «Esa mañana Hilario no miró el lote 218.»
   - e) «El destino del lote 218 se cambió desde una sesión abierta con la cuenta `candela`.»

**Los tokens.** Son las 15:10:00. La puerta de `lotes` comprueba el emisor, que `aud` sea `lotes`, el vencimiento sin ningún margen, que quien llama sea el de `act` (o el de `sub`, si no hay `act`), que lo pedido esté en `scope` y que el `jti` no esté en su lista de retirados. Hoy la lista tiene `m-12` y `m-17`. El emisor es el previsto en los dos, y quien llama ya mostró su propia credencial. Llegan dos pedidos, los dos para **leer** el lote 220:

```text
              T1                            T2
llama         etiquetas                     agente-prensa
sub           etiquetas                     mirta
act           (no trae)                     agente-prensa
aud           lotes                         lotes
scope         lotes:leer                    lotes:leer
exp           15:20:00                      15:25:00
jti           m-21                          m-17
```

4. **Dos tokens.** ¿Se acepta cada uno? Nombrá el campo que decide el rechazo, y qué cosa rara del otro no alcanza para rechazarlo. Después decí dos cosas que el token aceptado no dice.
5. **Una decisión de permisos.** La almazara tiene un directorio con Kerberos, con el KDC del MIT. Son las 11:00 y Hilario deja de trabajar ahí. A las 09:00 había entrado: tiene un TGT y un ticket para el servicio `planillas`, y los dos vencen a las 19:00. Tiene que dejar de leer `planillas` **ahora**, y Candela y Mirta tienen que seguir trabajando con los tickets que ya tienen. `planillas` lee en cada pedido su propia lista de quién puede.

   En Kerberos, el **KDC** entrega los tickets. El **TGT** sirve para pedir otros sin volver a poner la contraseña, y cada servicio abre con su clave los tickets que recibe, sin preguntarle al KDC. `-allow_tix` le dice al KDC que no le dé un TGT nuevo a esa cuenta.

   Hay tres propuestas:
   - Candela: `modify_principal -allow_tix hilario`, y nada más.
   - Hilario: cambiar la clave del servicio `planillas` y borrar la vieja, y nada más.
   - Mirta: sacar a Hilario de la lista de `planillas` y además correr `modify_principal -allow_tix hilario`.

   ¿Qué consigue y qué deja de más, o sin cerrar, cada una? Elegí o escribí la tuya. Decí una prueba que tiene que pasar y una que tiene que fallar.
6. **Dos tramos anteriores.** **(a)** De *Arquitectura de computadoras y sistemas operativos*: ya sin la `s`, Hilario corre `rm /srv/almazara/viejos/2025.csv`. El archivo es `-rw-rw-rw-` de `root`, y la carpeta, `drwxr-xr-x root root`. ¿Lo puede borrar? ¿Puede cambiar lo que dice? ¿Qué permiso decide cada cosa? **(b)** De *Introducción a la seguridad*, con STRIDE: alguien averigua la contraseña de Hilario y entra con ella. Después, desde esa cuenta, consigue que algo corra como `root` gracias a la `s` de `limpiar`. ¿Qué categoría es cada paso, y por qué no son la misma?

### Para comparar (B2)

**Dato de la pregunta 2.**

```text
                                            08:10          09:10
P1  Hilario, contestando preguntas          no entra       no entra
P2  Hilario, limpiar                        la borra       no la borra
P3  Candela, sudo limpiar                   la borra       la borra
P4  el proceso de mezclas                   unconfined     mezclas (enforce)
P5  mezclas.py lee compradores              sí             no
```

¿Acertaste? Explicá la coincidencia o la diferencia, y qué no demuestran estos datos. **Escribilo antes de seguir leyendo.**

- **Qué se apartó.**
  - **Las contraseñas (S1).** `passwordauthentication no` cierra una de las dos puertas. Con `kbdinteractiveauthentication yes` y PAM, `sshd` hace la pregunta y acepta la misma contraseña.
  - **`limpiar` (S3).** La `s` en el lugar de la `x` del dueño, con `root` como dueño, hace que corra como `root` la lance quien la lance. Cualquier cuenta puede ejecutarla, así que Hilario también borra. `sudo -l` no lo muestra, porque no pasa por `sudo`.
  - **`mezclas.py` (S4).** El perfil está cargado y en enforce, y no se aplica: se elige por el programa que se ejecuta, que acá es `/usr/bin/python3`. El proceso dice `unconfined`. Puede leer `compradores`.
  - **Cambió sin apartarse:** la versión del paquete (S5). `deb13u5` es posterior a `deb13u4`, y la fila lo permite.
  - **Sin comprobar:** la fila de `etiquetas`. S5 dice qué hay **instalado**. Un proceso que arrancó antes sigue con la biblioteca vieja. Se mira en `/proc/$PID/maps`: si dice `(deleted)`, hay que reiniciarlo. Clases 3, 5, 7, 9 y 15.
- **El arreglo.** `KbdInteractiveAuthentication no` y recargar. Sacar la `s`: Candela no la necesita, porque `sudo` ya le da `root`. Arrancar el programa por su propio camino, y reiniciar. Vale también `AppArmorProfile=mezclas` en la unidad.
- **Lo que esperás en cada ronda.**
  - **P1:** ya se recargó, así que vale a las 08:10.
  - **P2 y P3:** nada cambió en `limpiar` hasta las 09:00. Después sigue andando con `sudo`, y esa es la fila prevista.
  - **P4 y P5:** a las 08:10 el proceso es el de antes, sin perfil. Cambiar la unidad no cambia lo que ya corre.
  - **No demuestran** que Hilario u otra cuenta no hayan usado `limpiar` desde el 2 de diciembre, ni que no quede otro programa con la `s`. Eso se busca con `find / -xdev -perm /6000`. Tampoco dicen nada de `etiquetas`.
  - **Antes de terminar** se prueba la tabla entera: que cada persona entre con su clave, que `sudo limpiar` con un argumento falle y que `mezclas.py` siga haciendo su cálculo. Clases 3, 5, 7 y 15.
- **Lo que demuestra el registro.**
  - **a)** Lo demuestra. En R4, `New Logon` trae `hilario` y `0x81B20`. `Subject` dice quién pidió abrir la sesión, que es el propio equipo.
  - **b)** No lo demuestra. R1 y R2 dicen qué **cuenta** se intentó, no quién estaba en el teclado. Falta algo que ubique a Mirta ahí.
  - **c)** Lo demuestra. R1 y R2: el 4625, la cuenta y `Source`.
  - **d)** No lo demuestra. `despacho` no anota las consultas. Que no haya líneas no dice nada.
  - **e)** Lo demuestra. R5 y R3 tienen el mismo `Logon ID`, `0x7A41C`, y en R3 esa sesión es de `candela`. Que haya sido Candela en persona, no: desde esa misma dirección se había probado antes con otra cuenta.
  - Clase 11.
- **Dos tokens.** **T1 se acepta.** Que no traiga `act` no lo descarta: es un servicio que actúa por su cuenta, y quien llama es el de `sub`. **T2 se rechaza por `jti`**: `m-17` está en la lista de retirados, aunque no haya vencido y todo lo demás coincida. T1 **no dice** que `etiquetas` esté sana ni que no la maneje alguien más. Tampoco para qué va a usar lo que lea. Clase 14.
- **Una decisión de permisos.** La de Candela impide que Hilario pida un TGT nuevo, y nada más: el que ya tiene le sigue sirviendo hasta las 19:00, y el ticket de `planillas` también. La de Hilario deja sin efecto todos los tickets de `planillas`, los de Candela y Mirta incluidos. Y con el TGT que tiene, él puede pedir otro. La de Mirta alcanza: `planillas` mira su lista en cada pedido, así que el corte es inmediato y solo para él; `-allow_tix` cierra lo que viene. **Tiene que pasar:** Candela lee `planillas` con el ticket que ya tenía. **Tiene que fallar:** Hilario pide `planillas` con el ticket que ya tenía. Con probar un `kinit` no alcanza. Clase 12.
- **Dos tramos anteriores.** **(a)** No lo puede borrar: borrar cambia la lista de la carpeta, y ahí le toca `r-x`, sin `w`. Sí puede cambiar lo que dice, porque para eso cuenta el permiso del archivo, `rw-`. Arquitectura, clase 9. **(b)** Entrar con la contraseña ajena es *spoofing*: usa la identidad de otra persona. Correr algo como `root` es *elevation of privilege*: con la cuenta que ya tiene, consigue más permiso del que le corresponde. Introducción a la seguridad, clase 11.
