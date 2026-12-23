# Leer lo que recibió un equipo

**Ayuda permitida: documentación** en las partes 1 a 4: los textos de la clase, las páginas de manual y la fuente de la parte 1. Sirve para buscar cómo se escribe algo, no para que te den la respuesta hecha. En la parte 5, **sin ayuda**. Todo es gratis y sin cuenta.

Son 175 minutos en cinco partes. Podés cortar al terminar cualquiera y seguir otro día con lo que guardaste en «Para retomar». Si la hacés en dos veces, el mejor corte es después de la parte 3.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

**Qué necesitás.** Papel, Python 3.9 o más nuevo y la carpeta del laboratorio. Si no la tenés, corré `git clone https://github.com/pathsto/ciberseguridad.git`. Después, desde donde la clonaste:

```sh
cd ciberseguridad/tramos/redes/labs/10-dhcp
python3 dhcp.py
```

La última orden muestra las que vas a usar. `dhcp.py` arma y lee mensajes DHCP escritos en archivos, y calcula a qué llega un equipo con lo que recibió. **No abre conexiones ni mira la red de tu computadora.**

**Elegí una vía** para la parte 4 y anotala. Las otras partes son iguales para las dos:

- **Con máquina virtual:** la tuya, con Linux y `sudo`. Un servidor y un cliente DHCP de verdad, en una red aislada.
- **Sin máquina virtual:** la misma red en un archivo. Junto a cada resultado anotá «calculado por un programa», no «observado».

**Si algo falla, no sigas con el paso siguiente.** Anotá la orden y el mensaje.

- Si `python3` no aparece, instalá Python desde los paquetes de tu sistema o desde python.org.
- Si `dhcp.py` nombra una línea de un archivo, esa línea está mal escrita. Corregila o volvé a copiar el original.
- Si `preparar.sh` dice que ya hay una carpeta `trabajo/`, cambiale el nombre a la que está.
- Si `laboratorio.sh` se corta, corré `sudo bash laboratorio.sh borrar`, leé el mensaje y, si no lo podés resolver, seguí por la vía sin máquina virtual.

## 1. Los cuatro mensajes en la fuente (20 min)

Abrí el [RFC 2131](https://www.rfc-editor.org/rfc/rfc2131.html), en inglés. Ahí los mensajes se llaman `DHCPDISCOVER`, `DHCPOFFER`, `DHCPREQUEST` y `DHCPACK`.

1. En el §3.1, mirá la figura 3 y los pasos 1 a 5. Hacé una tabla con los cuatro mensajes: quién lo manda y si el texto dice que va a todos (*broadcasts*).
2. En el paso 4, ¿qué hacen con el REQUEST los servidores que no fueron elegidos?
3. En el paso 5, ¿qué comprobación tendría que hacer el cliente antes de usar la dirección? ¿Qué mensaje manda si alguien ya la tiene?
4. En el §4.3.1, buscá la tabla 3, «Fields and options used by DHCP servers», y su columna DHCPACK. ¿Qué opciones son obligatorias (`MUST`) en la respuesta a un DHCPREQUEST? ¿En qué renglón entran el router y la máscara? ¿Qué te dice eso de un ACK que llega sin router?

Si la página no abre, contestá los puntos 1 a 3 con la lectura 1 y anotá que quedaron sin cotejar, igual que el 4.

**Para retomar:** guardá la tabla y la respuesta del punto 4.

## 2. Un ACK, byte por byte (35 min)

En `clase/mensajes.txt` están los cuatro mensajes de `recepcion`. Este es el final del cuarto, el ACK. El número de la izquierda es la posición, en hexadecimal, del primer byte de cada renglón:

```text
0x0110:  0000 0000 0000 6382 5363 3501 0536 040a
0x0120:  2800 0233 0400 0070 803a 0400 0038 403b
0x0130:  0400 0062 7001 04ff ffff 0003 040a 2800
0x0140:  0206 040a 2800 02ff 0000 0000 0000 0000
```

Los bytes `63 82 53 63` son una marca fija: después de ella empiezan las opciones. Los ceros del final son relleno.

1. **A mano**, separá las opciones: código, largo y valor. La primera es `35 01 05`: código 53, largo 1, valor 5. La que sigue empieza en `36`. Copiá los pares de a dos cifras en un solo renglón antes de cortar: una opción puede seguir en el renglón de abajo.
2. Pasá los valores a decimal. La opción 53 es el tipo de mensaje, y su valor 5 es ACK. Los otros códigos son 54, 51, 58, 59, 1, 3 y 6. La duración son cuatro bytes: `0x7080` es 7 × 4096 + 0 × 256 + 8 × 16 + 0.
3. La dirección entregada no es una opción. Está en el campo `yiaddr`, en las posiciones `0x3a` a `0x3d`. Buscala en `clase/mensajes.txt`.
4. Compará con `python3 dhcp.py leer clase/mensajes.txt 4`. Si no coincide, buscá en qué opción te corriste. Casi siempre es un largo.
5. La red es `10.40.0.0/24` y su router es `10.40.0.1`. ¿Qué dato no corresponde? ¿A quién señala? Con la lectura 2, explicá cómo pudo haberse escrito solo.
6. Mirá los cuatro mensajes con `python3 dhcp.py leer clase/mensajes.txt`. ¿En cuáles hay un origen `0.0.0.0`? ¿Qué tienen igual los cuatro? ¿Qué lleva el REQUEST que no lleva el DISCOVER?
7. **Una ronda nueva.** `bash preparar.sh` arma un ACK al azar en `trabajo/ack.txt` y lo que tendría que decir en `trabajo/plano.txt`. Leé los bytes a mano, desde `0x011a`, y completá `trabajo/respuestas.txt`. Las opciones vienen en otro orden y puede faltar alguna. Anotá cuántas esperás tener bien y corré `bash check.sh ronda`. Recién después usá `leer`. Si no tenés Bash, sirven `python3 dhcp.py preparar` y `python3 dhcp.py comprobar ronda`.

Si tenés `tcpdump`, `tcpdump -nn -v -r clase/mensajes.pcap` muestra los mismos mensajes con sus palabras, sin `sudo`. Al router lo llama `Default-Gateway`.

**Para retomar:** guardá las ocho opciones y tu ronda, con las que corregiste.

## 3. Un dato por vez (35 min)

`redes/veterinaria.txt` describe la red con todo bien. Leela. Hay cinco variantes. Cada una cambia **una sola cosa** de lo que entrega el servidor:

| Variante | Qué cambia |
| --- | --- |
| a | router `10.40.0.2`, que es el servidor y no reenvía |
| b | no entrega ningún router |
| c | máscara `255.255.0.0` |
| d | DNS `10.40.0.1`, que no contesta consultas de nombres |
| e | no hay servidor DHCP |

1. **Antes de correr nada**, hacé una tabla: un renglón por variante y una columna por destino. Los destinos son la impresora (`10.40.0.30`), turnos por número (`10.40.7.20`), el sitio de afuera por número (`203.0.113.50`) y turnos por nombre (`turnos.veterinaria.test`). Escribí «llega» o «no llega».
2. En cada «no llega» agregá el motivo: qué dato lo causa y en qué paso se corta.
3. Comprobá de a una:

   ```sh
   python3 dhcp.py probar redes/variante-a.txt recepcion
   ```

4. Hay dos variantes con la misma fila de «llega» y «no llega». ¿Cuáles? ¿Qué notaría distinto quien usa la computadora? ¿Qué dato de su configuración las separa sin probar nada?
5. Escribí el orden más corto de pruebas que separa las cinco. Tiene que empezar por una que distinga «no recibió nada» de «recibió un dato malo».

**Para retomar:** guardá la tabla, con lo que corregiste y por qué.

## 4. Corregir y esperar (45 min)

### La renovación, para las dos vías

Un equipo recibe su ACK con un préstamo de 24 horas. El servidor calla desde 11 horas después hasta 13 horas después. Si nadie contesta entre T1 y T2, el RFC 2131 recomienda esperar la mitad de lo que falta para T2 antes de insistir.

1. Calculá a mano T1, T2 y el vencimiento, y cuándo consigue renovar. ¿Se quedó sin red en algún momento?
2. Compará con `python3 dhcp.py tiempos 24h 11h 13h`. Un cliente real suma algo de azar a esas esperas.

### Con máquina virtual

**Este laboratorio todavía no se corrió.** El script se escribió con las páginas de manual. No hay una salida de referencia: vale lo que veas en tu máquina. Leé `laboratorio.sh` antes de darle `sudo`. Hacen falta los paquetes `dnsmasq-base`, `dhcpcd-base` y `tcpdump`. Los dos primeros traen el programa sin dejar un servicio andando, y no hay que activar ninguno: el laboratorio arranca los suyos. Instalar los paquetes y leer el script puede sumar unos 20 minutos la primera vez; es una estimación. Si tu máquina virtual ya usa `dhcpcd` para su propia red, el script se niega a correr: seguí por la otra vía.

El laboratorio trabaja en una red que no tiene ningún cable a la tuya. **No corras un servidor DHCP en una red que compartís con otros.**

1. Afuera del laboratorio, guardá cómo está tu máquina: `{ ip route; hostname; cat /etc/resolv.conf; } > antes.txt`.
2. Armá la red con `sudo bash laboratorio.sh armar`. En otra terminal, dejá la captura andando:

   ```sh
   sudo ip netns exec rd10-recepcion tcpdump -nn -v -i rd10c port 67 or port 68
   ```

3. **Predecí** cuántos mensajes vas a ver, y qué router trae el ACK. En la primera terminal, corré `sudo bash laboratorio.sh pedir`. Compará la captura con la parte 2 y la tabla de rutas que muestra el script con el router del ACK.
4. Predecí y probá: `sudo ip netns exec rd10-recepcion ping -c 3 -W 1 10.40.0.1` y lo mismo con `10.40.7.20`, que está detrás del router.
5. Corregí el servidor con `sudo bash laboratorio.sh servidor bien`. **Sin tocar el cliente**, mirá su ruta con `sudo bash laboratorio.sh ver`. El préstamo dura 2 minutos. ¿Cuándo tendría que cambiar sola la ruta? Mirá cada 20 segundos y buscá en la captura qué mensajes la cambiaron.
6. Apagá el servidor con `sudo bash laboratorio.sh servidor apagado`. Predecí hasta cuándo conserva la dirección. Comprobalo con `ver` durante 3 minutos.
7. Cortá la captura con Ctrl+C y corré `sudo bash laboratorio.sh borrar`. Guardá otra vez los tres datos en `despues.txt` y compará con `diff antes.txt despues.txt`. ¿Qué esperás?

### Sin máquina virtual

1. Copiá la red: `cp redes/variante-a.txt redes/copia.txt`. Mirá el intercambio con `python3 dhcp.py intercambio redes/copia.txt recepcion` y marcá en qué mensajes viaja el dato malo.
2. Corregí el router en la copia. **Predecí** qué pasa con `recepcion`, que ya había recibido el dato malo. Para representarla, agregá al final:

   ```text
   tiene recepcion 10.40.0.114/24 router 10.40.0.2 dns 10.40.0.2
   ```

   Corré `probar` y explicá el resultado. Después borrá esa línea, que equivale a que vuelva a pedir, y corré `probar` otra vez.
3. Agregá otro equipo, `cliente consultorio 00:00:5e:00:53:22`, y dejá el rango en una sola dirección: `rango 10.40.0.114 10.40.0.114`. Predecí qué recibe cada uno. Comprobalo con `intercambio` para los dos. ¿En qué se parece lo que ve `consultorio` a la variante e? ¿Dónde mirarías para separarlos?
4. Calculá a mano, con el préstamo de 8 horas, qué pasa si el servidor calla entre las 3 y las 9 horas. Compará con `python3 dhcp.py tiempos 8h 3h 9h`.
5. Leé los puntos 3 a 6 de «Con máquina virtual», sin correrlos, y escribí tres cosas que esa captura podría mostrar y este programa no.

**Para retomar:** guardá cada predicción con su resultado, y si fue observado o calculado.

## 5. El informe del centro de jubilados (40 min)

**Sin ayuda** y sin correr `dhcp.py` hasta tener escrito tu dictamen. Caso ficticio.

La red es `172.22.8.0/23`, de `172.22.8.0` a `172.22.9.255`. Hasta el martes a las 10:00, el router y el servidor DNS eran un mismo aparato, `172.22.8.254`. A las 10:00 se lo retiró. Ahora el router es `172.22.8.1`, y el DNS lo contesta el servidor, `172.22.8.5`, que también es el servidor DHCP. La impresora es `172.22.9.40`. El archivo, `archivo.centro.test`, está en otra red: es `172.22.30.7`. Entre `172.22.8.100` y `172.22.8.240` no hay direcciones puestas a mano.

A las 10:30 se editó el servidor DHCP. Quedó así:

```text
rango 172.22.8.120 172.22.8.121
mascara 255.255.254.0
router 172.22.8.1
dns 172.22.8.254
duracion 24h
```

A las 11:10, las tres computadoras de la sala muestran esto:

| | `mesa` | `aula1` | `aula2` |
| --- | --- | --- | --- |
| Se conectó | 08:00 | 10:50 | 10:55 |
| Dirección | `172.22.8.120/23` | `172.22.8.121/23` | `169.254.33.7/16` |
| Router | `172.22.8.254` | `172.22.8.1` | ninguno |
| DNS | `172.22.8.254` | `172.22.8.254` | ninguno |
| ¿Imprime? | sí | sí | no |
| ¿Llega a `198.51.100.20`, un sitio de afuera? | no | sí | no |
| ¿Abre el archivo por su nombre? | no | no | no |

En el registro del servidor aparece el pedido de `aula2` a las 10:55, sin ninguna respuesta. Quien atendió escribió este informe:

> 1. Las tres dicen «no hay internet», así que es una sola falla.
> 2. `aula2` tiene `169.254.33.7`: el servidor DHCP le dio una dirección de otra red.
> 3. `mesa` imprime, así que recibió bien todos sus datos. Lo suyo es del proveedor de internet.
> 4. A las 10:30 puse el router nuevo en el servidor y `mesa` sigue igual. Ese cambio no sirvió: hay que volver atrás.
> 5. `aula1` llega al sitio de afuera por su número, así que el router que recibió sirve.

Entregá:

- un dictamen de cada punto: qué sostiene la evidencia y qué no;
- para cada computadora, qué dato falla y de dónde salió;
- los cambios, en orden, con la observación que harías **después de cada uno** y qué esperás ver;
- a qué hora se habría arreglado sola `mesa`, si nadie la tocaba después de corregir el servidor;
- qué haría que tires tu explicación a la basura y qué no podés saber con estos datos.

Recién entonces hacé los cambios en `trabajo/centro.txt`, que preparaste en la parte 2. Se tocan solo las líneas de la entrega y las dos que empiezan con `tiene`, que son lo que `mesa` y `aula1` ya habían recibido. Comprobá con `bash check.sh red` o `python3 dhcp.py comprobar red`: hay más de una reparación buena. Si dice que un equipo no llega, miralo con `python3 dhcp.py probar trabajo/centro.txt` y su nombre.

**Para retomar:** guardá tu dictamen antes de abrir la solución.

> **Fuente:** los mensajes, la tabla de opciones y la espera entre intentos, de los §§3.1, 4.3.1 y 4.4.5 de [RFC 2131](https://www.rfc-editor.org/rfc/rfc2131.html). Los códigos, de [RFC 2132](https://www.rfc-editor.org/rfc/rfc2132.html). Las órdenes del laboratorio, de [dnsmasq(8)](https://manpages.debian.org/trixie/dnsmasq-base/dnsmasq.8.en.html), [dhcpcd(8)](https://manpages.debian.org/trixie/dhcpcd-base/dhcpcd.8.en.html) e [ip-netns(8)](https://manpages.debian.org/trixie/iproute2/ip-netns.8.en.html). Todo eso solo se enlaza. Los casos, los mensajes y el programa son propios.
