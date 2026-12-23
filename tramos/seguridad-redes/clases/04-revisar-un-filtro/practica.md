# El filtro de la velería

**Ayuda permitida: documentación** en las partes 1 a 4: los textos de la clase, el `README.md` del laboratorio, el manual `nft(8)` y la guía de la parte 1. Sirve para buscar cómo se escribe algo, no para que te den la revisión hecha. En la parte 5, **sin ayuda**. Todo es gratis y sin cuenta.

Son 185 minutos en cinco partes. Podés cortar al terminar cualquiera y seguir otro día con lo que guardaste en «Para retomar». El mejor corte es después de la parte 2, y la 5, que va sin ayuda, conviene hacerla otro día.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

**Qué necesitás.** Papel, Python 3.9 o más nuevo y la carpeta del laboratorio. Si no tenés el camino, corré `git clone https://github.com/pathsto/ciberseguridad.git`. Después, desde donde lo clonaste:

```sh
cd ciberseguridad/tramos/seguridad-redes/labs/04-revisar-un-filtro
python3 revisar.py
bash preparar.sh
```

La segunda orden muestra las que vas a usar. La tercera arma `trabajo/`, con una planilla y una copia de las reglas. `revisar.py` lee una red, una tabla y unas reglas escritas en archivos. **Calcula, no observa:** no abre conexiones, no mira la red de tu computadora y no usa `nft`. Junto a cada resultado anotá «calculado por un programa».

**Solo sobre lo tuyo.** Las redes de esta práctica son inventadas. No pruebes conexiones contra equipos ajenos ni cambies el filtro de una red que no administrás.

**Si algo falla, no sigas con el paso siguiente.** Anotá la orden y el mensaje.

- Si `python3` no aparece, instalá Python desde los paquetes de tu sistema o desde python.org.
- Si `revisar.py` nombra una línea del archivo, esa línea está mal escrita o usa algo que el programa no conoce. El `README.md` dice qué entiende. Que no lo conozca no quiere decir que esté mal: escribilo con las palabras de esa lista.
- Si `preparar.sh` dice que ya hay una carpeta `trabajo/`, cambiale el nombre: ahí están tus respuestas.
- Si no tenés Bash, usá `python3 revisar.py preparar`, `python3 revisar.py comprobar revision` y `python3 revisar.py comprobar reglas`.

## 1. Qué dice la guía, y qué no (25 min)

Abrí la [SP 800-41 Rev. 1](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-41r1.pdf), en inglés, y leé el §5.2.2 (páginas 5-4 y 5-5 del documento) y el §5.5 (páginas 5-7 y 5-8).

1. Para cada idea, anotá en qué apartado está, copiá las cinco o seis palabras en inglés que la sostienen y contala con las tuyas. **Dos de las seis no están en esos apartados:**
   - a) Las reglas tienen que ser lo más específicas posible sobre el tráfico que controlan.
   - b) Una regla que no contó paquetes desde la última revisión se puede sacar.
   - c) El comentario de una regla le sirve a otra persona para saber por qué se hizo.
   - d) Se lleva un registro de las decisiones y de los cambios de las reglas.
   - e) Cada regla tiene una fecha, y al llegar deja de aplicarse.
   - f) Conviene revisar a intervalos regulares, y no solo en una auditoría o una emergencia.
2. El §5.2.2 aconseja poner lo más arriba posible las reglas que más coinciden, para que el firewall ande más rápido. En una lista donde decide la primera que coincide, ¿cuándo cambia el resultado mover una regla, y cuándo no?
3. El §5.5 dice que las listas se complican con el tiempo. ¿Qué pide mirar en cada revisión, además de las reglas?

Si la página no abre, o si se terminan los 25 minutos y te falta leer, hacé el punto 2 con lo que sabés y anotá qué quedó sin cotejar.

**Para retomar:** guardá las seis ideas con su apartado.

## 2. Qué hace cada regla (45 min)

Caso ficticio. Una velería corta y cose velas de barcos. Su router une tres redes, `oficina`, `taller` y `servidores`, y no da salida a internet. Hoy es 18 de marzo de 2027 y te toca revisar el filtro. En `veleria/` hay cinco archivos para leer:

| Archivo | Qué es |
| --- | --- |
| `red.txt` | las tres redes y sus equipos |
| `permisos.txt` | lo que tiene que pasar, con el dueño de cada fila |
| `tareas.txt` | qué corre solo, y cuándo |
| `actual.nft` | las reglas de hoy, con sus contadores y desde cuándo cuentan |
| `trafico.txt` | las conexiones que aceptó la regla 3 de `forward` |

1. Leé las cuatro reglas de `input`, la cadena que ve lo dirigido al propio router. Están bien y no hay que tocarlas: la 3 y la 4 son el modelo de cómo se escribe una.
2. **En papel**, para cada regla de `forward`, de la 3 a la 10: qué fila cumple, si otra decide antes y si permite algo que ninguna fila pide. Hay una que nunca decide porque otra la tapa, una repetida y una demasiado amplia.
3. Tres reglas tienen el contador en cero. Para cada una, escribí una conexión que cumpla todas sus condiciones y qué regla creés que la decide. Después preguntalo. Los cuatro últimos datos son la interfaz por la que entra, el origen, el destino y el puerto:

   ```sh
   python3 revisar.py decide veleria veleria/actual.nft oficina 10.47.10.22 10.47.30.40 22
   ```

4. Una de esas tres hace falta. ¿Qué archivo lo muestra? ¿Qué cuenta hay que hacer con las fechas?
5. Completá `trabajo/revision.txt`. Adentro está qué palabras valen y qué quiere decir cada una. Anotá cuántas esperás tener bien y corré `bash check.sh revision`. Dice cuáles no, no por qué.
6. Cruzá `trafico.txt` con `permisos.txt`. Dos renglones no tienen fila. ¿Qué harías con cada uno? Uno de los dos muestra algo sobre una regla que ya revisaste: ¿qué? Y al revés, ¿qué permisos de la oficina no se vieron en esos nueve días?

**Para retomar:** guardá `trabajo/revision.txt` y qué ibas a preguntar, y a quién.

## 3. Achicar el filtro (55 min)

1. **La prueba, antes.** `veleria/conexiones.txt` tiene 25 conexiones: 11 que tienen que pasar y 14 que no. Leelo y predecí cuáles salen mal con las reglas de hoy. Después:

   ```sh
   python3 revisar.py probar veleria
   ```

2. Editá la cadena `forward` de `trabajo/reglas.nft`, que empieza como copia de la actual. Tiene que cumplir `permisos.txt`, y nada más. Los números de los contadores se pueden borrar: `counter` solo empieza de cero.

   La fila P2 va a medio hacer:

   ```text
   iifname "oficina" ip saddr 10.47.10.21 ip daddr 10.47.30.20 tcp dport 8443 counter accept comment "motivo: P2 guardar moldes; dueño: diseño; revisar: …"    # IPv4
   iifname "oficina" ip6 saddr … ip6 daddr … tcp dport … counter accept comment "…"                                                                          # IPv6
   ```

3. Ponele a cada regla que nombre una interfaz, una dirección o un puerto un `comment` con `motivo: …; dueño: …; revisar: AAAA-MM-DD`. En la velería la revisión se pone, a lo sumo, a un año. Para la fila P5, elegí una fecha en la que ya haya algo para mirar.
4. **Antes de comprobar**, elegí una conexión necesaria y una que no, y escribí qué regla decide cada una, por IPv4 y por IPv6.
5. Corré `bash check.sh reglas`. Contesta cuatro cosas: si todo lo necesario pasa, si pasa algo de más, si hay reglas que nunca deciden y si falta algún comentario. No dice cómo arreglarlo. Los renglones que dicen **«un origen imposible ahí»** son de la parte 4: por ahora, dejalos.
6. Corregí **una cosa por vez**. Si no entendés quién decidió algo, preguntalo con `decide` y tu archivo. Si el mismo renglón falla tres veces, dejalo escrito con lo que probaste: también se entrega.
7. Hacé una copia de tu archivo y borrale una regla de IPv6. Predecí qué va a fallar y comprobalo con `python3 revisar.py probar veleria` y el nombre de la copia.

**Lo que este resultado no demuestra.** `check.sh` prueba un ejemplo de cada clase de conexión que tus reglas y la tabla distinguen: TCP, UDP, los avisos de ICMP y otro protocolo. No mira el `ping`, no sabe si `nft` acepta el archivo ni si el servidor contesta. Y compara con la tabla: si a la tabla le falta una fila, el filtro corta esa tarea y el programa dice que está bien.

**Para retomar:** guardá `trabajo/reglas.nft` y qué te hizo corregirlo.

## 4. El origen, y cómo volver (30 min)

1. Predecí qué pasa, con **tus** reglas, si entra por `taller` una conexión que dice venir de `diseno` y va a `pedidos`, TCP 8080, por IPv4 y por IPv6. ¿Y una que entra por `oficina` y dice venir de `corte`, hacia `moldes`, TCP 8443? Comprobalo con `decide`.
2. Agregá el rechazo de los orígenes que no pueden venir de cada interfaz, para las tres y para las dos familias. Decidí dónde va y por qué. Estas reglas también llevan motivo, dueño y fecha.
3. Corré `bash check.sh` hasta que las dos partes den bien. Después repetí la prueba de la parte 3 con tu archivo: `python3 revisar.py probar veleria trabajo/reglas.nft`. Compará renglón por renglón con la de antes. `check.sh` prueba solo conexiones nuevas: no avisa si tus reglas de origen quedaron debajo de la de `established`. Eso miralo vos, con la razón que diste en el punto 2.
4. Un equipo de `taller` que usa la dirección de `corte`, ¿llega a `moldes`? ¿Qué regla lo evitaría?
5. Escribí `trabajo/vuelta.txt` como si fueras a cargar esto en el router de la velería, al que entrás por SSH desde `diseno`:
   - las órdenes exactas para guardar lo que hay, revisar el archivo nuevo sin cargarlo y dejar la vuelta programada, y qué hace cada una;
   - qué cinco conexiones probás primero, desde dónde, y cuál te haría volver;
   - qué no vas a poder dar por visto ese día, y qué fecha anotás para mirarlo.

### Optativo: en tu máquina virtual

Son unos 40 minutos más, que **no están** en los 185. **Este laboratorio todavía no se corrió:** `laboratorio.sh`, `conectar.py` y las órdenes se escribieron con la documentación, y no hay una salida de referencia. Necesitás Linux, `sudo`, `iproute2`, `procps`, `nftables` y Python. Leé el script antes de darle `sudo`: arma las tres redes y el router con network namespaces, y toca **solo** las reglas del router simulado.

1. `sudo bash laboratorio.sh armar` y `sudo bash laboratorio.sh probar`. Todavía sin reglas, todas las conexiones tienen que abrir: las que no tenían que pasar salen `MAL`. Es la prueba de control. Si alguna no abre, buscá por qué antes de seguir.
2. `sudo bash laboratorio.sh cargar veleria/actual.nft` y después `sudo bash laboratorio.sh guardar`: es tu copia para volver.
3. `sudo bash laboratorio.sh cargar trabajo/reglas.nft`. Si `nft` rechaza una línea, anotá el mensaje: es algo que `revisar.py` no vio. Predecí y repetí `probar`.
4. `sudo bash laboratorio.sh ver` muestra lo cargado, con los contadores. ¿Qué regla contó la conexión de `medidor`? ¿Aparecen tus `comment`? ¿Y lo que escribiste con `#`?
5. `sudo bash laboratorio.sh volver`, y `probar` otra vez: tienen que volver a pasar las que sobraban.
6. `sudo bash laboratorio.sh borrar`. Corré esto también si algo se cortó a la mitad.

`probar` saltea las conexiones con un origen imposible: esas quedan solo calculadas.

**Para retomar:** guardá `trabajo/reglas.nft`, `trabajo/vuelta.txt` y las dos pruebas.

## 5. El informe de la fábrica de hielo (30 min)

**Sin ayuda** y sin correr `revisar.py` hasta el final. Caso ficticio.

Una fábrica de hielo tiene tres redes. En `planta` están `camara` (`10.83.10.11`), que mide el frío, y `balanza` (`10.83.10.12`), que pesa las bolsas. En `despacho`, `mostrador` (`10.83.20.21`) y `reparto` (`10.83.20.22`). En `servicios`, `temperaturas` (`10.83.30.11`) y `etiquetas` (`10.83.30.12`). Todos tienen también IPv6, menos `balanza`. Esto es lo que hace falta:

| Fila | Desde | Hacia | Puerto | Familias |
| --- | --- | --- | --- | --- |
| H1 | `camara` | `temperaturas` | TCP 8443 | IPv4 e IPv6 |
| H2 | `balanza` | `etiquetas` | TCP 9100 | IPv4 |
| H3 | `mostrador` | `temperaturas` | TCP 8443 | IPv4 e IPv6 |

El filtro de antes, con los contadores de nueve días. La política es `drop`:

```text
ct state established,related accept                                                     # 1:  96110
ct state invalid drop                                                                   # 2:     12
iifname "planta" oifname "servicios" accept                                             # 3:   5220
iifname "planta" ip daddr 10.83.30.12 tcp dport 9100 drop                               # 4:      0
iifname "planta" ip saddr 10.83.10.12 ip daddr 10.83.30.12 tcp dport 9100 accept        # 5:      0
iifname "despacho" ip daddr 10.83.30.11 tcp dport 8443 accept                           # 6:    188
iifname "despacho" ip6 daddr 2001:db8:83:30::11 tcp dport 8443 accept                   # 7:     95
```

Quien lo revisó cargó un filtro nuevo, sin equipos trabajando, y entregó este informe:

> 1. La 4 y la 5 tienen el contador en cero: nunca decidieron nada. Las dejé donde estaban, porque no hacen diferencia.
> 2. La 3 era demasiado amplia. En su lugar puse `iifname "planta" ip saddr 10.83.10.11 ip daddr 10.83.30.11 tcp dport 8443 accept`. Probé con una conexión nueva de `camara` a `temperaturas`, por IPv4, y pasa. Lo de la planta sigue andando.
> 3. La 6 y la 7 suman 283 paquetes. Se usan, así que están bien como están.
> 4. Puse primero `iifname "despacho" ip saddr != 10.83.20.0/24 drop`. Desde `despacho` ya nadie se puede hacer pasar por otro equipo.
> 5. Antes de cambiar, guardé lo que había con `nft -s list ruleset > antes.nft`. Si mañana algo falla, corro `nft -f antes.nft` y queda como estaba.

Entregá:

- un dictamen de cada punto: qué sostiene la evidencia y qué no;
- qué va a pasar mañana, cuando la planta empiece a trabajar, y qué regla decide cada cosa que falle;
- los cambios que harías, **en orden**, con la prueba que harías después de cada uno, desde dónde, y qué esperás ver;
- qué te haría tirar tu explicación a la basura y qué no podés saber con lo que hay acá.

Recién entonces corré las dos y compará. Hacé tus cambios en una copia de `hielo/propuesta.nft`, de a uno:

```sh
python3 revisar.py probar hielo
python3 revisar.py probar hielo hielo/propuesta.nft
```

**Para retomar:** guardá tu dictamen antes de abrir la solución.

> **Fuente:** los §§5.2.2 y 5.5 de [SP 800-41 Rev. 1](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-41r1.pdf), del NIST, de dominio público. La forma de las reglas, de [nft(8)](https://manpages.debian.org/trixie/nftables/nft.8.en.html). El rechazo de orígenes, del §3 de [RFC 2827](https://www.rfc-editor.org/rfc/rfc2827.html). Las órdenes del laboratorio, de [ip-netns(8)](https://manpages.debian.org/trixie/iproute2/ip-netns.8.en.html) y [veth(4)](https://man7.org/linux/man-pages/man4/veth.4.html). El RFC y los manuales solo se enlazan. Los casos, las tablas, las reglas y el programa son propios.
