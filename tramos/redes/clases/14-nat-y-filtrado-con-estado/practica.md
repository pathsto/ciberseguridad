# Predecir qué entra y qué no

**Ayuda permitida: documentación** en las partes 1 a 4: los textos de la clase, el `README.md` del laboratorio, el manual `nft(8)` y la fuente de la parte 1. Sirve para buscar cómo se escribe algo, no para que te den la predicción hecha. En la parte 5, **sin ayuda**. Todo es gratis y sin cuenta.

Son 190 minutos en cinco partes. Podés cortar al terminar cualquiera y seguir otro día con lo que guardaste en «Para retomar». Si la hacés en dos días, el mejor corte es después de la parte 3.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

**Qué necesitás.** Papel, Python 3.9 o más nuevo y la carpeta del laboratorio. Si no tenés el camino, corré `git clone https://github.com/pathsto/ciberseguridad.git`. Después, desde donde lo clonaste:

```sh
cd ciberseguridad/tramos/redes/labs/14-nat-y-filtrado
python3 filtro.py
```

La última orden muestra las que vas a usar. `filtro.py` lee reglas y paquetes escritos en archivos y les aplica lo que viste en las lecturas. **Calcula, no observa:** no abre conexiones, no mira la red de tu computadora y no usa `nft`. Junto a cada resultado anotá «calculado por un programa».

**Solo sobre lo tuyo.** Las reglas y las pruebas de esta práctica son para tu propio router de laboratorio. No pruebes puertos de equipos ajenos.

**Si algo falla, no sigas con el paso siguiente.** Anotá la orden y el mensaje.

- Si `python3` no aparece, instalá Python desde los paquetes de tu sistema o desde python.org.
- Si `filtro.py` nombra una línea del archivo, esa línea está mal escrita o usa algo que el programa no conoce. El `README.md` dice qué entiende.
- Si `preparar.sh` dice que ya hay una carpeta `trabajo/`, cambiale el nombre: ahí están tus respuestas.

## 1. La traducción en la fuente (20 min)

1. En el [RFC 3022](https://www.rfc-editor.org/rfc/rfc3022.html), en inglés, buscá el §2.2, «Overview of NAPT», y su figura 3. Copiá a mano los cuatro grupos de origen y destino: ida adentro, ida afuera, vuelta afuera y vuelta adentro. Marcá qué dato cambió en cada par.
2. Contestá con el texto delante:
   - ¿Qué puerto usó el equipo y qué puerto le asignó el router?
   - ¿Qué usa en lugar del puerto para un `ping`?
   - Según los últimos párrafos de la sección, ¿a quién se considera dirigido lo que empieza afuera? ¿Cuál es la excepción?
3. El texto dice que en esa configuración las sesiones tienen que empezar en la red local. ¿Es una regla que alguien eligió para protegerla o una consecuencia de cómo se traduce? Buscá qué frase te hace decidir.

Si la página no abre, hacé los puntos 1 y 2 con la lectura 1 y anotá que quedaron sin cotejar.

**Para retomar:** guardá los cuatro grupos y tus respuestas.

## 2. Dos capturas del mismo rato (35 min)

`capturas/dentro.txt` y `capturas/fuera.txt` muestran una mañana en la librería, vista desde las dos interfaces del router. **No son capturas de una red:** las calculó `filtro.py`, en una forma abreviada de la de `tcpdump`. Cada línea lleva una etiqueta, `d1` o `f1`. El router usa estas dos reglas, que ya están escritas en `reglas/nat.nft`, y **ningún filtro**:

```text
iifname "fuera" ip daddr 203.0.113.5 tcp dport 443 dnat to 192.168.30.80
oifname "fuera" masquerade
```

La primera es la regla fija para el `catalogo`. La segunda cambia el origen de lo que sale por la dirección del router.

1. **A mano**, uní cada línea de adentro con la de afuera que es el mismo paquete. En las de TCP que lo traen, el número `seq` no cambia al traducir. Anotá qué se modificó en cada par: origen, destino, puerto.
2. Con esos pares, armá la tabla: protocolo, adentro, afuera, con quién habla, y si la conversación empezó adentro o afuera.
3. Dos líneas de afuera no tienen pareja adentro. ¿Cuáles? Para cada una, escribí qué entrada o qué regla fija le falta y a quién quedó dirigida.
4. En `f3` aparece un puerto que no usó nadie adentro. ¿Por qué? Si solo tuvieras `capturas/fuera.txt`, ¿podrías decir qué equipo mandó `f1`?
5. Compará con la tabla del programa. Muestra cada entrada como dos renglones: cómo entró el primer paquete y cómo tiene que entrar la respuesta.

   ```sh
   python3 filtro.py tabla reglas/nat.nft paquetes/manana.txt
   ```

   Para pasarla a tu tabla, mirá la primera entrada: de `ida` salen «Adentro», `192.168.30.20:51000`, y «Con quién habla», `198.51.100.7:443`; el destino de `vuelta`, `203.0.113.5:51000`, es «Afuera». Si la conversación empezó afuera es al revés: «Adentro» es el origen de `vuelta`, y de `ida` salen los otros dos.

   Hay dos entradas de más con respecto a la tuya. ¿Cuáles son, y qué tienen de distinto?
6. **Sin entrada.** Leé `paquetes/sin-entrada.txt`: son tres paquetes que no contestan a nada tuyo. Predecí, para los dos primeros, si llegan a un equipo de adentro. Recién después:

   ```sh
   python3 filtro.py pasar reglas/nat.nft paquetes/sin-entrada.txt
   ```

   Escribí en dos oraciones qué muestra el segundo sobre la frase «con NAT estamos protegidos».

**Para retomar:** guardá los pares, la tabla y las dos oraciones.

## 3. Qué regla decide (45 min)

Este es el filtro de `reglas/orden.nft`. La tableta es `192.168.30.21`. La traducción es la de la parte 2.

```text
chain input {
    type filter hook input priority filter; policy drop;
    ct state established,related accept                              # 1
    iifname "dentro" tcp dport 22 accept                             # 2
}
chain forward {
    type filter hook forward priority filter; policy drop;
    ct state invalid drop                                            # 1
    iifname "dentro" ip saddr 192.168.30.21 tcp dport 443 accept     # 2
    iifname "dentro" ip saddr 192.168.30.21 drop                     # 3
    ct state established,related accept                              # 4
    iifname "dentro" tcp dport 443 accept                            # 5
    iifname "fuera" tcp dport 443 accept                             # 6
    iifname "dentro" udp dport 53 accept                             # 7
}
```

1. Leé `paquetes/orden.txt`. **A mano**, hacé una tabla para los diez paquetes: estado, cadena, regla que decide (o política) y si pasa. Hacelos en orden: el estado de cada uno depende de los anteriores. Si dudás, después del quinto hacé el punto 2 mirando solo hasta ahí: un estado mal al principio arrastra a los demás.
2. Comprobá con `python3 filtro.py pasar reglas/orden.nft paquetes/orden.txt`. Para cada diferencia, buscá en qué paso estuvo: la traducción, el estado, la cadena o el orden.
3. Sin correr nada, contestá. Después comprobalo en una copia, por ejemplo `reglas/orden-copia.nft`:
   - ¿Qué cambia si se intercambian las reglas 2 y 3 de `forward`?
   - ¿Qué paquete muestra que la regla 6 abre más que el `catalogo`? ¿Qué condición le agregarías?
4. **Una ronda nueva.** `bash preparar.sh` arma en `trabajo/` siete reglas en un orden al azar y ocho paquetes. Leé `trabajo/ronda.nft` y `trabajo/ronda.txt` y completá `trabajo/respuestas.txt` a mano, con el número de la regla que decide o la palabra `politica`. Anotá cuántas esperás tener bien y corré `bash check.sh ronda`. Si no tenés Bash, usá `python3 filtro.py preparar` y `python3 filtro.py comprobar ronda`.

**Para retomar:** guardá las dos tablas y tu ronda, con las respuestas que corregiste.

## 4. Permitir solo lo previsto (50 min)

Esto es lo que la librería quiere permitir, por IPv4 **y por IPv6**:

| Fila | Desde | Hacia | Qué |
| --- | --- | --- | --- |
| 1 | cualquier equipo de adentro | afuera | TCP 443 y UDP 53, con sus respuestas |
| 2 | afuera | el `catalogo`, `192.168.30.80` y `2001:db8:30::80` | TCP 443, con sus respuestas |
| 3 | adentro | el router | TCP 22 |
| 4 | los dos lados | el router | los mensajes de vecinos y de anuncios del router que IPv6 necesita |
| 5 | afuera | el equipo que abrió la conexión | el aviso de que un paquete no entra, si habla de una conexión abierta |
| 6 | cualquiera | cualquiera | todo lo demás, **no** |

La tabla no dice nada del `ping`. El RFC 4890 recomienda no descartarlo en IPv6. Decidí vos, anotá por qué, y sabé que el comprobador no lo mira.

1. **Primero mirá una que falla.** `reglas/solo-ipv4.nft` cumple varias filas y está en una `table ip`. Predecí cuáles de los ocho paquetes de `paquetes/seis.txt` pasan y quién decide cada uno. Comprobá con `python3 filtro.py pasar reglas/solo-ipv4.nft paquetes/seis.txt`. ¿Que pasen los de vecinos quiere decir que alguien los permitió?
2. Escribí tus reglas en `trabajo/reglas.nft`. La traducción ya está puesta y las cadenas tienen política `accept`. Al lado de cada regla, en un comentario con `#`, poné qué fila cumple. Si una regla no cumple ninguna, sacala.

   La fila 2 va a medio hacer. Para IPv4, en `forward`, ya está. La de IPv6 la completás vos:

   ```text
   iifname "fuera" ip daddr 192.168.30.80 tcp dport 443 accept    # fila 2, IPv4
   iifname "fuera" ip6 daddr … tcp dport … accept                 # fila 2, IPv6
   ```

   Si copiás una forma del manual y el programa no la conoce, no quiere decir que esté mal: escribila con las palabras del `README.md`.
3. **Antes de comprobar**, elegí tres filas. Para cada una, un paquete que tenga que pasar y uno que no, y qué regla los decide. Una de las tres tiene que ser la 4 o la 5.
4. Corré `bash check.sh reglas` (o `python3 filtro.py comprobar reglas`). Prueba 48 casos, con direcciones y puertos que cambian en cada corrida. Para cada uno que falla, dice el paquete y quién lo decidió. Corregí **una cosa por vez** y volvé a correr: a veces un arreglo destapa otro caso.

   Si el mismo caso falla tres veces, dejá el archivo y seguí ese paquete a mano, como en la parte 3: ¿qué cadena lo ve?, ¿qué regla coincide primero? Si todavía no sale, mirá cómo están escritas las reglas de `reglas/orden.nft`. Una fila sin resolver, con lo que probaste, también se entrega.

   ¿Necesitás cortar acá? Hacelo cuando no falle ningún caso de las filas 3 y 4, que son de `input`, y guardá `trabajo/reglas.nft`.
5. Hacé una copia de tus reglas y borrá la de los mensajes de vecinos. ¿Qué filas fallan? En una red de verdad, ¿lo notarías enseguida?

**Lo que este resultado no demuestra:** que `nft` acepte el archivo, que una red ande, ni que **todo** lo demás esté cerrado. El programa entiende una parte chica del lenguaje y prueba una muestra: una regla que sobra puede abrir un puerto que no está en ella. Por eso el punto 2 pide decir qué fila cumple cada regla.

### Optativo: en tu máquina virtual

Son unos 40 minutos más, que **no están** en los 190. **Este laboratorio todavía no se corrió:** `laboratorio.sh`, las reglas y las órdenes se escribieron con la documentación. No hay una salida de referencia. Necesitás Linux, `sudo`, `iproute2`, `procps`, `nftables`, `curl`, `tcpdump` y Python. Leé el script antes de darle `sudo`: arma tres equipos con network namespaces y carga las reglas **solo** en el router simulado.

1. `sudo bash laboratorio.sh armar` y `sudo bash laboratorio.sh cargar trabajo/reglas.nft`. Si `nft` rechaza una línea, anotá el mensaje: es algo que el programa no vio.
2. En otra terminal, un servidor de prueba en el `catalogo`, con una carpeta vacía. Queda andando; al terminar se corta con Ctrl+C:

   ```sh
   sudo ip netns exec rd14-adentro python3 -m http.server 443 --bind :: --directory "$(mktemp -d)"
   ```

3. Predecí y probá desde afuera, primero lo que tiene que andar y después lo que no. El `-m 5` corta la espera a los cinco segundos:

   ```sh
   sudo ip netns exec rd14-afuera curl -m 5 http://203.0.113.5:443/
   sudo ip netns exec rd14-afuera curl -m 5 'http://[2001:db8:30::80]:443/'
   sudo ip netns exec rd14-afuera curl -m 5 'http://[2001:db8:30::20]:443/'
   ```

   El tercero va a la dirección de la `caja`. En este laboratorio las dos direcciones son del mismo equipo y el servidor escucha en todas: si el segundo contesta y este no, el que lo frenó fue el router.
4. Vaciá lo que cada equipo recuerda de sus vecinos y repetí el segundo intento:

   ```sh
   sudo ip -n rd14-afuera -6 neigh flush dev eth0
   sudo ip -n rd14-adentro -6 neigh flush dev eth0
   sudo ip -n rd14-r1 -6 neigh flush dev dentro
   sudo ip -n rd14-r1 -6 neigh flush dev fuera
   ```

   Después cargá la copia sin la regla de vecinos, vaciá de nuevo y compará.
5. Para ver la traducción de verdad, dejá una captura en cada interfaz del router, en dos terminales, y repetí el primer intento:

   ```sh
   sudo ip netns exec rd14-r1 tcpdump -n -i fuera tcp
   sudo ip netns exec rd14-r1 tcpdump -n -i dentro tcp
   ```

6. `sudo bash laboratorio.sh borrar`. Corré esto también si algo se cortó a la mitad.

**Para retomar:** guardá `trabajo/reglas.nft` con sus comentarios y, si hiciste la parte optativa, qué fue observado.

## 5. El informe de la radio (40 min)

**Sin ayuda** y sin correr `filtro.py` hasta el final. Caso ficticio.

Una radio barrial tiene un servidor `aire` (`192.168.40.10` y `2001:db8:40::10`), que transmite por TCP 8000 y tiene que poder escucharse desde cualquier lado, y una `consola` (`192.168.40.30` y `2001:db8:40::30`), que se maneja desde una página en TCP 8080 y **no** se tiene que poder abrir desde afuera. La `cabina` (`192.168.40.21` y `2001:db8:40::21`) está en la misma red que las dos. El router es `203.0.113.60` por afuera. Tiene una regla fija que lleva el TCP 8000 a `aire`, traduce lo que sale y usa este filtro:

```text
table inet filtro {
    chain input {
        type filter hook input priority filter; policy drop;
        iifname "lo" accept                                  # 1: lo que el router se manda a sí mismo
        ct state established,related accept                  # 2
        meta l4proto ipv6-icmp drop                          # 3: todo ICMPv6
        iifname "dentro" tcp dport 22 accept                 # 4
    }
    chain forward {
        type filter hook forward priority filter; policy accept;
        ct state established,related accept                  # 1
        iifname "fuera" tcp dport 8000 accept                # 2
        iifname "fuera" ip daddr 192.168.40.0/24 drop        # 3
    }
}
```

Quien lo configuró escribió este informe:

> 1. Desde un teléfono con datos móviles, `http://203.0.113.60:8080/` no abre. La consola está cerrada para los de afuera.
> 2. La tabla es `inet`, así que la regla 3 de `forward` la cierra igual por IPv6.
> 3. Por las dudas probé por IPv6 desde la cabina y la consola abre. Es lo esperado: de adentro se puede.
> 4. Después de cargar las reglas, IPv6 anduvo un rato y se cortó en toda la radio. IPv4 sigue bien. El proveedor debe tener IPv6 inestable.
> 5. Igual borré la regla 3 de `input` para probar, y al rato seguía sin andar IPv6. Entonces no era eso, y la volví a poner.

Entregá:

- un dictamen de cada punto: qué sostiene la evidencia y qué no;
- para la consola: qué regla decide un intento desde afuera por IPv4 a `203.0.113.60:8080`, y cuál uno por IPv6 a `[2001:db8:40::30]:8080`;
- los dos cambios que harías primero, en orden, con la prueba que harías después de cada uno, **desde dónde**, y qué esperás ver;
- algo más que esas reglas dejan abierto y el informe no menciona;
- qué te haría tirar tu explicación a la basura y qué no podés saber con lo que hay acá.

Recién entonces corré `python3 filtro.py pasar reglas/radio.nft paquetes/radio.txt` y compará. Hacé tus cambios en una copia, de a uno, y volvé a correrlo.

**Para retomar:** guardá tu dictamen antes de abrir la solución.

> **Fuente:** el §2.2 de [RFC 3022](https://www.rfc-editor.org/rfc/rfc3022.html), en la parte 1. Los mensajes que IPv6 necesita, de los §§4.3.1 y 4.4.1 de [RFC 4890](https://www.rfc-editor.org/rfc/rfc4890.html). La forma de las reglas, de [nft(8)](https://manpages.debian.org/trixie/nftables/nft.8.en.html). Las órdenes del laboratorio, de [ip-netns(8)](https://manpages.debian.org/trixie/iproute2/ip-netns.8.en.html) y [veth(4)](https://man7.org/linux/man-pages/man4/veth.4.html). Todo eso solo se enlaza. Los casos, las reglas, los paquetes y el programa son propios.
