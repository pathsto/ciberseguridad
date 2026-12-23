# De una reunión a una red probada

**Ayuda permitida: documentación** en las partes 1 a 4: los textos de la clase, el `README.md` del laboratorio, el manual `nft(8)` y la guía de la parte 1. Sirve para buscar cómo se escribe algo, no para que te den la tabla hecha. En la parte 5, **sin ayuda**. Todo es gratis y sin cuenta.

Son 180 minutos en cinco partes. Podés cortar al terminar cualquiera y seguir otro día con lo que guardaste en «Para retomar». El mejor corte es después de la parte 2, y la 5, que va sin ayuda, conviene hacerla otro día.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

**Qué necesitás.** Papel, Python 3.9 o más nuevo y la carpeta del laboratorio. Si no tenés el camino, corré `git clone https://github.com/pathsto/ciberseguridad.git`. Después, desde donde lo clonaste:

```sh
cd ciberseguridad/tramos/redes/labs/15-una-red-que-se-comprueba
python3 red.py
```

La última orden muestra las que vas a usar. `red.py` lee una red, una tabla y unas reglas escritas en archivos. **Calcula, no observa:** no abre conexiones, no mira la red de tu computadora y no usa `nft`. Junto a cada resultado anotá «calculado por un programa».

**Solo sobre lo tuyo.** Las pruebas de esta clase son para tu propia red de laboratorio. No pruebes puertos de equipos ajenos.

**Si algo falla, no sigas con el paso siguiente.** Anotá la orden y el mensaje.

- Si `python3` no aparece, instalá Python desde los paquetes de tu sistema o desde python.org.
- Si `red.py` nombra una línea de un archivo, esa línea está mal escrita o usa algo que el programa no conoce. El `README.md` dice qué entiende. No entiende `flush ruleset`, y los puertos van con su número: `22`, no `ssh`.
- Si `preparar.sh` dice que ya hay una carpeta `trabajo/`, cambiale el nombre: ahí están tus respuestas.
- Si no tenés Bash, usá `python3 red.py preparar`, `python3 red.py comprobar tabla` y `python3 red.py comprobar reglas`.

## 1. Qué dice la guía (25 min)

Abrí la [SP 800-41 Rev. 1](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-41r1.pdf), en inglés, y leé el §4.1, del comienzo al §4.1.4 (páginas 4-1 a 4-4 del documento). Salteá el §4.1.5.

1. Para cada idea, anotá en qué apartado está, copiá las cinco o seis palabras en inglés que la sostienen y contala con las tuyas. **Dos de las seis no se sostienen**: el §4.1 no lo dice, o dice lo contrario:
   - a) Lo que no se permitió expresamente se bloquea, tanto en IPv4 como en IPv6.
   - b) Un protocolo necesario se limita a los equipos y redes que lo necesitan.
   - c) Lo que llega dirigido al propio firewall se bloquea, salvo que dé un servicio que lo requiera.
   - d) Entre las redes de una misma organización conviene bloquear todo el ICMP.
   - e) Las consultas de DNS pueden ir por UDP o por TCP.
   - f) Los equipos de trabajo tienen que poder abrir los servicios internos.
2. En el §4.1.1, marcá qué recomendaciones hablan del **perímetro**, el borde con internet. ¿Cuál leería mal alguien que tiene tres redes `10.62.x.x` unidas por un router?
3. ¿Dónde aparece la expresión *deny by default* por primera vez en el capítulo 4? ¿Está dentro del §4.1?

Si la página no abre, o si se terminan los 25 minutos y te falta leer, hacé lo que quede del punto 1 con la tabla de la lectura 2 y anotá qué quedó sin cotejar.

**Para retomar:** guardá las seis ideas con su apartado. Las vas a citar en la parte 3.

## 2. La tabla, antes que las reglas (35 min)

Caso ficticio. Una sociedad de fomento de barrio va a separar su red en tres. `red.txt` tiene el plano: las direcciones, los equipos y en qué puerto escucha cada uno. Leelo. Estas son las notas de la reunión:

> 1. En cualquier equipo de trabajo se usan las fichas de los socios todo el día. Es la página de `socios`.
> 2. La página de `cartelera`, con las actividades del mes, la miran desde trabajo y desde el wifi de invitados.
> 3. Trabajo e invitados resuelven nombres con `nombres`.
> 4. Todas las noches, `socios` guarda su copia en `copias`.
> 5. Las copias las revisa la tesorera, desde `tesoreria`. Nadie más.
> 6. El router se administra por SSH, desde trabajo.
> 7. Todo tiene que andar por IPv4 y por IPv6.
> 8. Quien arregla `cartelera` pide que ese equipo pueda entrar por SSH a los de trabajo, «por las dudas». Nadie pudo decir para qué.
> 9. Los invitados no llegan a nada más.

1. `bash preparar.sh` deja en `trabajo/` la plantilla de la tabla y la de las reglas.
2. **En papel**, pasá las notas a filas: desde, hacia, protocolo, puerto, familias, si pasa y por qué. Una de las notas no produce ninguna fila. ¿Cuál, y por qué? Otra es un pedido que no se concede: también merece una fila.
3. Agregá las filas que tienen que **fallar**: cuatro como mínimo, y no todas desde la misma red. Elegilas por el daño que harían o porque están al lado de algo permitido. Para que la prueba diga algo, tienen que ir a un puerto donde algo escucha.
4. Las notas no dicen nada del `ping`. El §4.1.4 sí. Decidí si lo permitís, desde dónde y hacia dónde, y escribí la fila, o la razón para no ponerla en un comentario con `#`. El comprobador acepta las dos cosas.
5. Pasá la tabla a `trabajo/tabla.txt`. La plantilla dice cómo se escribe cada columna.
6. Escribí cuántas filas esperás tener mal y corré `bash check.sh tabla`. Dice qué nota no está cubierta, qué fila permite algo que nadie pidió o si faltan filas del «no». No dice cómo se arregla, ni si elegiste las del «no» que más importan: eso lo comparás con la solución.

**Todavía no abras** `trabajo/reglas.nft`.

**Para retomar:** guardá `trabajo/tabla.txt` y la lista de lo que corregiste.

## 3. De la tabla a las reglas (55 min)

1. Completá `trabajo/reglas.nft`. Las cadenas vienen con política `accept`: eso también lo decidís vos. Al lado de cada regla, en un comentario con `#`, poné **qué fila cumple** y **qué apartado del §4.1 la sostiene**. Si un apartado no la sostiene, decilo: no inventes uno.
2. **Antes de comprobar**, elegí una fila del «sí» y una del «no» y escribí qué regla decide cada una, por IPv4 y por IPv6.
3. Corré `bash check.sh reglas`. Compara tus reglas con **tu** tabla y dice dos clases de cosas: las filas que no se cumplen y lo que pasa **de más**, sin que ninguna fila lo permita. No dice cómo arreglarlo. Una fila del «sí» pasa si pasan el pedido, su respuesta y los avisos de ICMP que hablan de él. Si la lista es larga, empezá por las políticas. Si dice «de invitados, con una dirección de trabajo», tu regla mira la dirección de origen y no la interfaz por la que entra el pedido.
4. Corregí **una cosa por vez** y volvé a correrlo. Si no entendés quién decidió un pedido, preguntalo:

   ```sh
   python3 red.py decide red.txt trabajo/reglas.nft visita copias tcp 9000 ipv6
   ```

   Si el mismo renglón falla tres veces, seguilo con `decide` y compará con `ejemplo/reglas.nft`. Una fila sin resolver, con lo que probaste, también se entrega.

5. Con todo bien, hacé dos copias. En la primera, quitá la dirección de destino de una regla. En la segunda, borrá `related` de la regla de `forward` que acepta las respuestas. Predecí qué filas van a fallar y qué va a aparecer de más. Compará con `python3 red.py revisar red.txt trabajo/tabla.txt` y el nombre de cada copia.

**Lo que este resultado no demuestra.** `red.py` prueba un ejemplo de cada clase de pedido que tus reglas distinguen, entre los que conoce: TCP, UDP, `ping`, otro mensaje de ICMP y GRE, otro protocolo que va sobre IP. **No prueba todo**, no sabe si `nft` acepta el archivo y no mira si el servidor contesta. Que diga que está bien no quiere decir que una red ande.

**Para retomar:** guardá `trabajo/reglas.nft` con sus comentarios y qué te hizo corregirlo.

## 4. ¿Lo frenó la regla? (35 min)

En `casos/` hay cuatro versiones de esta red: `a`, `b`, `c` y `d`. En las cuatro se prueba la misma fila: `visita` no tiene que llegar a `copias`, TCP 9000. En las cuatro, el pedido falla. **No abras los archivos de `casos/` hasta el punto 4:** trabajá como si solo pudieras probar desde afuera.

Para `a`, `b` y `d` usá `ipv4`. Para `c`, `ipv6`. `probar` muestra lo que ve quien hace el pedido, y `mirar`, lo que se vería en las dos interfaces del router:

```sh
python3 red.py probar casos/a/red.txt casos/a/reglas.nft visita copias tcp 9000 ipv4
python3 red.py probar casos/a/red.txt -                  visita copias tcp 9000 ipv4
python3 red.py mirar  casos/a/red.txt casos/a/reglas.nft visita copias tcp 9000 ipv4
```

El guion solo es el router **sin ningún filtro**: la prueba de control.

1. Antes de correr nada, escribí qué combinación de resultados te convencería de que lo frenó la regla.
2. Llená esta tabla para los cuatro. La última columna es un pedido que sí tiene que andar, `visita` a `cartelera`, TCP 8080, con reglas:

   | Caso | Con reglas | Sin reglas | En la entrada | En la salida | `cartelera`, con reglas |
   | --- | --- | --- | --- | --- | --- |
   | a | | | | | |

3. Para cada uno, elegí: lo frenó el filtro, no lo frenó el filtro o no se puede saber con esto. Escribí qué columna te hizo decidir. ¿En qué **casos** `cartelera` anda y aun así que `copias` falle no prueba que la regla lo frene?
4. Ahora sí, abrí los archivos. En `b`, `c` y `d` hay algo roto en la red. Copiá el `red.txt` de cada caso con otro nombre, por ejemplo `cp casos/b/red.txt trabajo/red-b.txt`, repará la copia y repetí la prueba con las reglas de ese caso: para `b`, `casos/b/reglas.nft`. Para encontrar qué está roto, comparalo con `casos/a/red.txt`. Predecí antes cuáles van a quedar abiertos.
5. ¿En qué orden repararías `b` en una red en uso: primero la ruta o primero la regla? ¿Por qué?

### Optativo: en tu máquina virtual

Son unos 40 minutos más, que **no están** en los 180. **Este laboratorio todavía no se corrió:** `laboratorio.sh`, las reglas y las órdenes se escribieron con la documentación. No hay una salida de referencia. Necesitás Linux, `sudo`, `iproute2`, `procps`, `nftables`, `curl`, `tcpdump` y Python. Leé el script antes de darle `sudo`: arma cuatro equipos con network namespaces y toca **solo** las reglas del router simulado.

1. `sudo bash laboratorio.sh armar`. Todavía sin reglas.
2. En dos terminales, dos servidores de prueba en `servicios`. Quedan andando; al terminar se cortan con Ctrl+C:

   ```sh
   sudo ip netns exec rd15-servicios python3 -m http.server 8080 --bind :: --directory "$(mktemp -d)"
   sudo ip netns exec rd15-servicios python3 -m http.server 9000 --bind :: --directory "$(mktemp -d)"
   ```

3. **La prueba de control.** Desde `invitados`, los cuatro pedidos. Sin reglas tienen que andar todos. Si alguno no anda, buscá por qué antes de seguir. El `-m 5` corta la espera a los cinco segundos:

   ```sh
   sudo ip netns exec rd15-invitados curl -m 5 http://10.62.20.20:8080/
   sudo ip netns exec rd15-invitados curl -m 5 'http://[2001:db8:62:20::20]:8080/'
   sudo ip netns exec rd15-invitados curl -m 5 http://10.62.20.40:9000/
   sudo ip netns exec rd15-invitados curl -m 5 'http://[2001:db8:62:20::40]:9000/'
   ```

4. `sudo bash laboratorio.sh cargar trabajo/reglas.nft`. Si `nft` rechaza una línea, anotá el mensaje: es algo que `red.py` no vio. Predecí y repetí los cuatro pedidos.
5. Dejá una captura en cada interfaz, en dos terminales, y repetí el tercero:

   ```sh
   sudo ip netns exec rd15-r1 tcpdump -n -i invitados tcp
   sudo ip netns exec rd15-r1 tcpdump -n -i servicios tcp
   ```

6. `sudo bash laboratorio.sh sin-reglas` vuelve a la prueba de control. `sudo bash laboratorio.sh borrar` borra todo: corrélo también si algo se cortó a la mitad.

Con esto se prueban cuatro pedidos de tu tabla, no la tabla entera. El DNS, el SSH y las otras filas necesitan un servidor que este laboratorio no levanta.

**Para retomar:** guardá la tabla de los cuatro casos y, si hiciste la parte optativa, qué fue observado.

## 5. El informe del planetario (30 min)

**Sin ayuda** y sin correr `red.py` hasta el final. Caso ficticio.

Un planetario tiene tres redes. En `trabajo` está `oficina`. En `servicios`, `entradas` (`10.73.20.15` y `2001:db8:73:20::15`), que vende por TCP 8443, y `cupula` (`10.73.20.70` y `2001:db8:73:20::70`), que maneja el proyector por TCP 7000. En `invitados` hay una `tablet` para el público. La tabla dice que `trabajo` llega a `entradas`, a `cupula` y al SSH del router; que `invitados` llega solo a `entradas`; y que todo vale por IPv4 y por IPv6. El filtro:

```text
table inet filtro {
    chain input {
        type filter hook input priority filter; policy drop;
        ct state established,related accept                                    # 1
        icmpv6 type { nd-neighbor-solicit, nd-neighbor-advert } accept         # 2
        tcp dport 22 accept                                                    # 3
    }
    chain forward {
        type filter hook forward priority filter; policy drop;
        ct state established,related accept                                    # 1
        iifname "invitados" ip daddr 10.73.20.70 drop                          # 2
        iifname { "trabajo", "invitados" } ip daddr 10.73.20.15 tcp dport 8443 accept            # 3
        iifname { "trabajo", "invitados" } ip6 daddr 2001:db8:73:20::15 tcp dport 8443 accept    # 4
        iifname "trabajo" ip daddr 10.73.20.70 tcp dport 7000 accept           # 5
        ip6 daddr 2001:db8:73:20::70 tcp dport 7000 accept                     # 6
    }
}
```

Quien lo configuró entregó este informe, con los resultados de sus pruebas:

> 1. Desde `tablet`, `cupula` por IPv4 queda sin respuesta. Desde `oficina`, contesta. Desde `tablet`, `entradas` contesta por IPv4 y por IPv6. La cúpula está cerrada para el público por IPv4.
> 2. Desde `tablet`, `cupula` por IPv6 también queda sin respuesta. Está cerrada por las dos.
> 3. Desde `oficina`, `cupula` por IPv6 no contesta. En el router se ve salir el pedido hacia `servicios` y no vuelve nada. A `cupula` le falta la ruta por defecto de IPv6. Se la agrego el lunes y queda terminado.
> 4. El SSH del router anda desde `oficina`. La fila se cumple.
> 5. La regla 2 de `forward` es la que protege la cúpula. La sostiene el §4.1.1 de la SP 800-41, que dice que las direcciones privadas no tienen que pasar por el firewall.

Entregá:

- un dictamen de cada punto: qué sostiene la evidencia y qué no;
- qué regla decide un intento de `tablet` a `cupula` por IPv4 y cuál uno por IPv6;
- qué va a pasar el lunes;
- los cambios, **en orden**, con la prueba que harías después de cada uno, desde dónde, con su control, y qué esperás ver;
- qué fila del «no» le falta al informe;
- qué te haría tirar tu explicación a la basura y qué no podés saber con lo que hay acá.

Recién entonces corré `python3 red.py revisar informe/red.txt informe/tabla.txt informe/reglas.nft` y compará. Hacé tus cambios en una copia, de a uno.

**Para retomar:** guardá tu dictamen antes de abrir la solución.

> **Fuente:** el §4.1 de [SP 800-41 Rev. 1](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-41r1.pdf), del NIST, de dominio público. La forma de las reglas, de [nft(8)](https://manpages.debian.org/trixie/nftables/nft.8.en.html). Las órdenes del laboratorio, de [ip-netns(8)](https://manpages.debian.org/trixie/iproute2/ip-netns.8.en.html) y [veth(4)](https://man7.org/linux/man-pages/man4/veth.4.html). Los tres manuales solo se enlazan. Los casos, las tablas, las reglas y el programa son propios.
