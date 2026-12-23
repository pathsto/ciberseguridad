# De la raíz al nombre, y de la copia al cambio

**Ayuda permitida: documentación** en las partes 1 a 4: los textos de la clase, las fuentes enlazadas y las páginas de manual (`man dig`). Sirve para buscar cómo se escribe algo, no para que te den la predicción hecha. En la parte 5, **sin ayuda**. Todo es gratis y sin cuenta.

Son 175 minutos en cinco partes. Podés cortar al terminar cualquiera y seguir otro día con lo que guardaste en «Para retomar». En dos sesiones, el mejor corte es después de la parte 2; en tres, también después de la 3.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

**Qué necesitás.** Papel, Python 3.9 o más nuevo y la carpeta del laboratorio. Si no tenés el camino, corré `git clone https://github.com/pathsto/ciberseguridad.git`. Después, desde donde lo clonaste:

```sh
cd ciberseguridad/tramos/redes/labs/11-dns
python3 nombres.py
```

La última orden muestra las que vas a usar. `nombres.py` lee zonas escritas en archivos y les aplica las reglas de la clase. **No le pregunta nada al DNS de tu computadora**, y su reloj es simulado: las horas son las que dice cada archivo. Junto a cada resultado anotá «calculado por un programa», no «observado». Tampoco busques estos nombres en tu DNS de verdad: `.test` está reservado para pruebas y lo esperable es que te digan que no existen.

**Elegí una vía** para la parte 4 y anotala. Las otras partes son iguales para las dos:

- **Con máquina virtual:** la tuya, con Linux y `sudo`. Levantás servidores de verdad, aislados, y les preguntás con `dig`.
- **Sin máquina virtual:** leés los mismos archivos de zona y hacés el experimento en el programa.

**Si algo falla, no sigas con el paso siguiente.** Anotá la orden y el mensaje.

- Si `python3` no aparece, instalá Python desde los paquetes de tu sistema o desde python.org.
- Si `nombres.py` nombra una línea de un archivo, esa línea está mal escrita. Corregila o volvé a copiar el original.
- Si un archivo no aparece, mirá con `pwd` que estés en la carpeta del laboratorio.
- Si `laboratorio.sh` se corta al armar, borra lo que había hecho y termina. Leé el mensaje y, si no lo podés resolver, seguí por la vía sin máquina virtual.

## 1. El recorrido en la fuente (20 min)

1. En [Computer Networks: A Systems Approach](https://book.systemsapproach.org/applications/infrastructure.html), en inglés, leé en el §9.3.1 la parte «Name Resolution». Contestá con tus palabras:
   - ¿Qué dos registros devuelve la raíz cuando no puede contestar?
   - ¿Cómo se sabe la dirección del primer servidor, si todavía no se puede resolver ningún nombre?
   - ¿Quién hace el recorrido en la práctica, la computadora o el servidor local? ¿Qué dos ventajas da el libro?
2. En ese ejemplo, el cliente busca `penguins.cs.princeton.edu`. Contá cuántos servidores consulta hasta tener la dirección y qué consigue de cada uno. No lo pruebes contra esos servidores: alcanza con el texto.
3. Más arriba, en «Name Servers», el libro dice que, cuando vence el TTL, el servidor tiene que sacar el registro de su caché. Compará eso con «Lo que el TTL no garantiza», de la lectura 2. ¿Qué caso agrega la lectura?

Si la página del libro no abre, hacé los puntos 1 y 2 con la tabla de la lectura 1 y anotá que quedaron sin cotejar.

**Para retomar:** guardá las respuestas y la lista de servidores.

## 2. Recorrer una delegación y romperla (35 min)

Abrí `redes/bicis.txt`. Tiene la dirección de la raíz y tres servidores. Debajo de cada servidor están su zona, los dos números del SOA y sus registros.

1. **A mano**, completá qué contesta cada servidor si le preguntás **solo a él**, sin que busque por vos. Usá: una dirección, «preguntale a…», NXDOMAIN, NODATA o «rechaza».

   | Pregunta | `ns-raiz` | `ns-test` | `ns-bicis` |
   | --- | --- | --- | --- |
   | `turnos.bicis.test` `A` | … | … | … |
   | `turnos.bicis.test` `AAAA` | … | … | … |
   | `fichas.bicis.test` `A` | … | … | … |
   | `otro.test` `A` | … | … | … |

2. Compará, de a una:

   ```sh
   python3 nombres.py preguntar redes/bicis.txt ns-test turnos.bicis.test A
   ```

   ¿En qué columna esperabas NXDOMAIN y había una derivación?
3. Predecí el recorrido completo de las cuatro preguntas: qué servidores se consultan y cómo termina. Comprobalo con `python3 nombres.py resolver redes/bicis.txt turnos.bicis.test A`, y lo mismo con las otras.
4. **Tres fallas.** `redes/falla-a.txt`, `falla-b.txt` y `falla-c.txt` son la misma red con una línea mal o de menos. En las tres, la página de turnos no abre. Leé cada archivo, sin compararlo todavía con el original, y escribí qué recibe quien pide `turnos.bicis.test` `A`, en qué servidor está la falla y qué línea es. Después comprobá con `resolver`.
5. Repará cada una en una copia, por ejemplo `cp redes/falla-a.txt redes/mi-a.txt`, y volvé a resolver. La falla A tiene por lo menos **dos** reparaciones distintas: encontralas y decí qué tiene que cumplir el nombre del servidor en la segunda.
6. ¿Cuáles de las tres se pueden separar mirando solo lo que contesta el resolver? Para las que no, ¿a qué servidor le preguntarías directo?

**Para retomar:** guardá la tabla, los recorridos y las cuatro reparaciones.

## 3. Hasta qué hora (40 min)

`redes/bicis-dia.txt` es un guion: consultas de dos resolvers, «oficina» y «casa», y cambios en `ns-bicis`. Cada resolver tiene su propia caché, que empieza vacía. `calla` quiere decir que ese servidor deja de contestar, y `contesta`, que vuelve.

1. **Sin correrlo**, hacé una tabla con una fila por consulta: hora, resolver, qué contesta, si sale de la caché y hasta qué hora vale. Llevá aparte dos listas, una por resolver, con lo que tiene guardado y su vencimiento. Los TTL y el SOA están en `redes/bicis.txt`. Las dos primeras filas van resueltas:

   | Hora | Resolver | Contesta | ¿De la caché? | Vale hasta |
   | --- | --- | --- | --- | --- |
   | 10:00:00 | oficina | `203.0.113.20` | no | 10:05:00 |
   | 10:02:00 | oficina | `203.0.113.20` | sí | 10:05:00 |

2. Compará:

   ```sh
   python3 nombres.py reloj redes/bicis.txt redes/bicis-dia.txt
   ```

   Si una fila no coincide, buscá dónde empezó la diferencia: puede ser una fila de antes.
3. Con tu tabla, explicá en una frase cada par:
   - 10:02:00 y 10:02:30: el mismo nombre, dos direcciones.
   - 10:04:30 y 10:04:40: el mismo nombre, uno no existe y otro sí.
   - 10:09:00 y 10:09:10: el servidor está callado para los dos, y a uno le anda.
4. A las 10:09:30 se pide un tipo que `turnos` no tiene. ¿Por qué no sale NODATA?
5. **Una ronda nueva.** `bash preparar.sh` arma una red y un guion al azar en `trabajo/`. Leé `trabajo/red.txt` y `trabajo/guion.txt`, y completá a mano `trabajo/respuestas.txt` con lo que contesta el resolver en las ocho consultas marcadas. Anotá cuántas esperás tener bien y corré `bash check.sh`. Va a decir también que falta el plan de la parte 5: por ahora es lo esperado. Si no tenés Bash, usá `python3 nombres.py preparar` y `python3 nombres.py comprobar`.

El programa no recuerda las fallas, y un resolver de verdad las recuerda entre un segundo y cinco minutos. En este guion no cambia ninguna respuesta. ¿Por qué?

**Para retomar:** guardá tu tabla corregida y la ronda. Para otra ronda, cambiale el nombre a `trabajo`.

## 4. Los mismos servidores, de cerca (45 min)

### Con máquina virtual

**Este laboratorio todavía no se corrió.** El script y las órdenes se escribieron con la documentación. No hay una salida de referencia: vale lo que veas en tu máquina. Leé `laboratorio.sh` antes de darle `sudo`. Todo queda en un network namespace, `rd11`, sin cable hacia afuera: tres servidores BIND con las zonas de `zonas/` y, delante del último, `dnsmasq`, que guarda copias. **`dnsmasq` no recorre la delegación:** le pregunta directo a `203.0.113.53`. El recorrido lo hacés vos.

El historial de cambios de `dnsmasq` dice que no guarda respuestas de un servidor que no ofrece buscar por otros. Por eso el de `bicis.test` se lo ofrece a él y a nadie más. A vos te contesta solo por su zona. Al terminar, `armar` comprueba que los cuatro contesten y que `dnsmasq` guarde copias, y te dice qué encontró.

1. En Debian, los paquetes son `bind9`, `bind9-dnsutils` y `dnsmasq-base`. Instalarlos necesita internet una vez, y `bind9` arranca además un servidor en la máquina, fuera del laboratorio. No hace falta: paralo con `sudo systemctl disable --now named`. Guardá `ip -br addr > antes.txt`.
2. `sudo bash laboratorio.sh armar`. Con `+norecurse` le pedís a un servidor que no busque por vos:

   ```sh
   sudo ip netns exec rd11 dig +norecurse @192.0.2.53 turnos.bicis.test A
   ```

   Repetí con `198.51.100.53` y `203.0.113.53`. Buscá en cada salida `status` y las secciones `ANSWER`, `AUTHORITY` y `ADDITIONAL`. ¿Dónde está la derivación y dónde la dirección de ayuda? Compará con tu tabla de la parte 2 y sumá `fichas.bicis.test` `A` y `turnos.bicis.test` `AAAA` en el tercero.
3. **La copia.** Preguntale a `dnsmasq`, anotá la hora y el TTL, y repetí a los treinta segundos:

   ```sh
   sudo ip netns exec rd11 dig +noall +answer @10.11.0.53 turnos.bicis.test A
   ```

   El TTL tiene que bajar. Si las dos veces da 300, o si `armar` avisó que no se guardan copias, no sigas con los puntos 4 y 5 acá: no van a dar lo que predice la clase. Anotá la salida y hacelos por la vía sin máquina virtual.
4. **El cambio.** Predecí hasta qué hora vas a ver la dirección vieja. Corré `sudo bash laboratorio.sh cambiar 203.0.113.80` y preguntale a `203.0.113.53` y a `10.11.0.53`. Volvé a preguntar después de la hora que calculaste.
5. **El silencio.** Mientras la copia todavía vale, corré `sudo bash laboratorio.sh callar`. Predecí qué pasa con `turnos.bicis.test` y con `nuevo.bicis.test`, los dos por `10.11.0.53`. ¿Recibís un SERVFAIL o nada? `dnsmasq` reenvía y no recorre: puede no coincidir con el programa. Anotá qué viste. Después, `sudo bash laboratorio.sh contestar`.
6. `sudo bash laboratorio.sh borrar`. Guardá `ip -br addr > despues.txt` y compará con `diff antes.txt despues.txt`. ¿Qué esperás?

### Sin máquina virtual

1. Leé los tres archivos de `zonas/`. Están escritos en el formato que usa BIND: `IN` es la clase de Internet y `;` empieza un comentario. En cada uno marcá el SOA, los NS que delegan y las direcciones de ayuda. ¿Qué dos registros están repetidos en `test.zone` y en `bicis.zone`? ¿Por qué hacen falta en los dos lados?
2. Compará los archivos con `redes/bicis.txt`. ¿De dónde sale el número que se usa para guardar un «no»?
3. Escribí un guion propio, `redes/mi-dia.txt`, con el formato del de la parte 3 y un solo resolver. Tiene que mostrar, en orden: una copia que se usa con 270 segundos por delante, un cambio que todavía no se ve, la primera consulta que ve la dirección nueva y, con el servidor callado, una consulta que anda y otra que no. **Predecí** cada resultado y corré `reloj`.
4. Cambiá una sola hora del guion para que la consulta que andaba con el servidor callado deje de andar. Decí antes cuál y por qué.
5. Escribí tres cosas que una consulta real podría mostrar y este programa no puede.
6. Leé los puntos 2 a 5 de «Con máquina virtual», sin correrlos, y anotá qué orden corresponde a cada línea de tu guion.

**Para retomar:** guardá cada predicción con su resultado, y si fue observado o calculado.

## 5. La mudanza que salió mal (35 min)

**Sin ayuda.** Caso ficticio, con un relato armado para la clase.

El mes pasado la cooperativa mudó `turnos.bicis.test` de `203.0.113.20` a `203.0.113.80`. El registro tenía TTL 21600, seis horas. El SOA, los mismos números que en `redes/bicis.txt`. Quien lo hizo dejó esta nota:

> 1. A las 13:30 cambié la dirección y, en el mismo guardado, bajé el TTL a 120. Así, a las 13:32 estaba todo el mundo en el servidor nuevo.
> 2. A las 13:35 probé desde la oficina y dio la dirección nueva. El cambio había llegado a todos.
> 3. A las 15:00 apagué el servidor viejo. Hasta las 19:00 llamaron socios que no podían sacar turno. Es la propagación del DNS: tarda lo que tarda y no se puede hacer nada.
> 4. A las 18:10:30 una socia probó `ayuda.bicis.test`, que todavía no existía. Lo creé a las 18:11:00. A las 18:12:00 a ella le seguía diciendo que no existe, así que el registro estaba mal: lo borré y enseguida lo hice de nuevo, igual. A las 18:13:00 le anduvo.

Entregá:

- un dictamen de cada punto: qué sostiene la evidencia y qué no;
- hasta qué hora pudo haber llamadas como las del punto 3, con la cuenta;
- qué contestaba el resolver de esos socios: ¿SERVFAIL, NXDOMAIN o una dirección?;
- qué no podés saber con esta nota.

**Ahora hacelo bien,** con otros números. Suponé que la mudanza es mañana. El registro tiene TTL 14400 y apunta a `203.0.113.20`. El trabajo empieza a las 09:00:00. El servidor nuevo, `203.0.113.80`, atiende recién desde las 17:00:00. El viejo se apaga a las 18:00:00, y no se puede correr. Al final, el TTL tiene que quedar otra vez en 14400. Escribí el plan en `trabajo/plan.txt`, una línea por cambio, con esta forma:

```text
12:34:56 cambia ns-bicis turnos.bicis.test TTL A DIRECCIÓN
```

Al lado, en papel, anotá para cada cambio la hora en que vence la última copia de lo que había antes. Hay muchos planes que sirven. Si `trabajo/` no está, corré antes `bash preparar.sh`.

Recién entonces corré `bash check.sh`. Si dice «revisalo», leé qué copia sobrevive y rehacé esa cuenta antes de cambiar la hora. Que el plan cierre no dice que tu dictamen esté bien.

**Para retomar:** guardá tu dictamen y tu plan antes de abrir la solución.

> **Fuente:** las preguntas de la parte 1, sobre el §9.3.1 de [Computer Networks: A Systems Approach](https://book.systemsapproach.org/applications/infrastructure.html), de Larry Peterson y Bruce Davie. Las órdenes del laboratorio, de [dig(1)](https://manpages.debian.org/trixie/bind9-dnsutils/dig.1.en.html), [dnsmasq(8)](https://manpages.debian.org/trixie/dnsmasq-base/dnsmasq.8.en.html), [ip-netns(8)](https://manpages.debian.org/trixie/iproute2/ip-netns.8.en.html) y el [manual de BIND](https://bind9.readthedocs.io/en/stable/chapter3.html). A quién se le ofrece recursión, de `allow-recursion` en la [referencia de BIND](https://bind9.readthedocs.io/en/stable/reference.html). Qué respuestas dice no guardar `dnsmasq`, de la versión 2.61 en su [historial de cambios](https://sources.debian.org/src/dnsmasq/2.91-1%2Bdeb13u2/CHANGELOG/). Todo eso solo se enlaza. Los casos, las zonas y el programa son propios.
