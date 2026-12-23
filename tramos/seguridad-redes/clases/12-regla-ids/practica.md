# Una regla, ocho capturas y tres candidatas

La práctica suma 180 minutos en seis partes. Podés cortar al terminar cualquiera: la nota «Para retomar» dice qué guardar. Si la hacés en dos sesiones, el mejor corte es al final de la parte 3.

**Ayuda permitida: documentación** en las partes 1 a 5: los textos de la clase, el README del laboratorio y las páginas enlazadas. Sirve para buscar cómo se usa algo, no para que te den el resultado. En la parte 6, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

**Elegí una vía** y anotala:

- **Con Suricata:** en una máquina virtual propia con Debian 13, como la del tramo Redes de datos. Hace falta `sudo` una sola vez, para instalar.
- **Sin Suricata:** en Linux, macOS o WSL (el Linux que se instala dentro de Windows), con Bash y Python 3.9 o posterior. Usás los avisos guardados de tres reglas. Junto a esos resultados anotá «leído», no «ejecutado».

Sin ninguna de las dos, podés hacer todo en papel con las salidas del final, menos la ronda nueva: para esa usá la ronda 3, que está ahí.

Las redes, los equipos y las capturas son inventados. Suricata lee archivos guardados: en ningún paso mira una red.

**Si algo falla, no sigas con el paso siguiente.** Anotá el comando y el mensaje, y mirá «Si algo falla» en el README.

## 1. Preparar y leer el formato (30 min)

1. Conseguí el laboratorio, si no lo tenés: `git clone --depth 1 https://github.com/pathsto/ciberseguridad`. Sin `git`, en esa misma página, **Code** y **Download ZIP**. Si bajaste el ZIP, la primera carpeta se llama `ciberseguridad-main`. Después:

   ```sh
   cd ciberseguridad/tramos/seguridad-redes/labs/12-regla-ids
   python3 --version
   bash preparar.sh
   ls trabajo
   ```

   `python3 --version` tiene que mostrar 3.9 o un número mayor. `preparar.sh` crea `trabajo/`, donde vas a escribir.
2. **Solo con Suricata.** Al instalarlo, Debian deja un servicio encendido que mira la red. Acá no hace falta, así que se apaga enseguida:

   ```sh
   sudo apt update
   sudo apt install suricata
   sudo systemctl disable --now suricata
   systemctl is-enabled suricata
   systemctl is-active suricata
   suricata -V
   ```

   `disable` hace que no arranque la próxima vez, y `--now` lo detiene ahora. Después, `is-enabled` tiene que decir `disabled`. `is-active` puede decir `inactive`, o `failed` si no había podido arrancar: en los dos casos está detenido. Si dice `active`, no sigas. `suricata -V` muestra la versión; la de Debian 13 es 7.0.10.
3. Leé en inglés [Rules Format](https://docs.suricata.io/en/suricata-7.0.10/rules/intro.html), de §8.1.1 a §8.1.6. Usa una sola regla de ejemplo. Contestá con tus palabras y copiá la frase corta en la que te apoyás:
   - ¿El número de puerto decide qué protocolo es?
   - ¿Existe `<-`? ¿Qué escribirías si te interesara lo que va del servidor al cliente?
   - ¿Se puede cambiar el orden de las opciones sin que cambie nada?
   - ¿Cómo se escribe «toda esta red menos un equipo»? Anotalo: lo vas a usar en la parte 6.
4. En la regla de ejemplo de esa página, marcá la acción, las direcciones, el sentido, el estado de la conexión y los dos textos buscados. Escribí en una frase qué pregunta contesta.

**Para retomar:** guardá tus respuestas de los puntos 3 y 4.

## 2. La tabla de pruebas, antes de la regla (30 min)

Caso ficticio. Una fábrica de acordeones tiene estas redes:

| Red o equipo | Dirección |
| --- | --- |
| Red de trabajo | `10.12.1.0/24` |
| Servidor `pedidos` | `10.12.2.20`, con HTTP en los puertos 80 y 8080 y HTTPS en el 8443 |
| Servidor `archivo` | `10.12.2.21` |

Hasta octubre, `pedidos` daba una copia de todos los encargos en la ruta `/interno/respaldo`. Desde entonces las copias están en `archivo`, y nadie debería pedir la ruta vieja. La página sigue ahí. La pregunta es:

> ¿Algún equipo de la red de trabajo le pide a `pedidos`, por HTTP sin cifrar, la ruta `/interno/respaldo`?

Vale por cualquier puerto, con o sin algo después de un `?`, y conteste lo que conteste el servidor.

1. Mirá las seis primeras capturas. `leer.py` muestra quién le dijo qué a quién:

   ```sh
   python3 leer.py captura datos/captura-1.pcap
   ```

   Repetilo con las otras cinco, cambiando el número.
2. Hacé una tabla con un renglón por captura: origen, destino y puerto, qué se pide, dónde aparece el texto `/interno/respaldo` y **si la pregunta se contesta que sí**. Dos tienen que dar aviso y cuatro no.
3. Para cada una de las cuatro, escribí **qué la diferencia** del pedido que buscás.
4. Una de las cuatro es distinta de las demás: la regla tiene que callar, porque la pregunta es por HTTP sin cifrar, pero la captura no te deja saber si igual pidieron la ruta vieja. ¿Cuál es, y qué escribirías al lado?

Sin computadora: **salidas A**.

**Para retomar:** guardá la tabla.

## 3. Tu regla (35 min)

1. Escribila en papel **antes de leer la parte 4**, que muestra otras. Seguí este orden: la acción, el protocolo, las direcciones y los puertos, el sentido, el estado de la conexión, dónde mirar y qué buscar. Agregale `msg`, un `sid` entre 1000000 y 1999999 y `rev:1`.
2. Copiala en `trabajo/mia.rules`, por ejemplo con `nano trabajo/mia.rules`. Va en un solo renglón.
3. **Predecí** con tu tabla en qué capturas de la 1 a la 6 va a avisar. Para cada una de las que callan, anotá **qué parte** de la regla la hace callar. Escribí los números en el renglón `mia` de `trabajo/respuestas.txt`.
4. **Con Suricata**, probá primero que la regla se pueda leer y después pasala por una captura:

   ```sh
   mkdir trabajo/una
   suricata -T -S trabajo/mia.rules -l trabajo/una
   suricata -r datos/captura-2.pcap -S trabajo/mia.rules -l trabajo/una
   python3 -m json.tool --json-lines < trabajo/una/eve.json | head -40
   ```

   | Opción | Qué hace |
   | --- | --- |
   | `-T` | Revisa la configuración y la regla, y termina |
   | `-S` | Usa **solo** las reglas de ese archivo |
   | `-l` | Escribe los resultados en esa carpeta |
   | `-r` | Lee una captura guardada, en lugar de mirar la red |

   No hace falta `sudo`. Es normal que avise que no pudo crear un «unix command socket»: es para darle órdenes mientras corre, y acá no se usa. Si lo repetís, usá otra carpeta: así no se mezclan los avisos de dos corridas.

   `json.tool` pone cada campo en su línea. Buscá el evento con `"event_type": "alert"`. ¿Qué dicen `signature`, `action` y `url`? Si no hay ninguno, seguí igual: el punto 5 te ayuda a encontrar por qué.
5. Pasala por todas:

   ```sh
   bash check.sh regla
   ```

   Corre Suricata una vez por captura y dice en cuáles se equivocó tu regla. Si algo no coincide, volvé a la captura, explicá por qué y recién después cambiá la regla. Subí `rev` con cada cambio.

   **Sin Suricata**, `check.sh regla` te va a decir que no la probó. Hacé la prueba a mano: una tabla con tus partes en las columnas (origen, destino, sentido, dónde mira, qué busca) y las seis capturas en los renglones. En cada celda poné «cumple» o «no cumple». La regla avisa solo si se cumplen todas. En la parte 4 la comparás con avisos reales.

**Para retomar:** guardá `mia.rules`, tu predicción y lo que corregiste. Este es un buen lugar para cortar.

## 4. Tres candidatas (30 min)

Otras tres personas escribieron una regla para la misma pregunta. Están en `reglas/A.rules`, `reglas/B.rules` y `reglas/C.rules`:

```text
alert tcp any any -> any any (msg:"A: respaldo viejo"; content:"/interno/respaldo"; sid:1000001; rev:1;)
alert http 10.12.1.0/24 any -> 10.12.2.20 80 (msg:"B: respaldo viejo"; flow:established,to_server; http.uri; content:"/interno/respaldo"; sid:1000002; rev:1;)
alert http 10.12.1.0/24 any -> 10.12.2.20 any (msg:"C: respaldo viejo"; flow:established,to_server; http.uri; content:"/interno/respaldo"; startswith; sid:1000003; rev:1;)
```

1. **Predecí** en qué capturas de la 1 a la 6 avisa cada una y escribilo en los renglones `A`, `B` y `C` de `respuestas.txt`.
2. Comprobalo:

   ```sh
   bash check.sh candidatas
   ```

   Compara con lo que dio Suricata, guardado en `datos/eve/`. Para ver los avisos:

   ```sh
   python3 leer.py avisos datos/eve/A
   ```

   Hacé lo mismo con `B` y `C`.
3. ¿Cuántos avisos da cada regla en esas seis capturas? ¿Cuántos esperabas de una regla correcta? ¿Alcanza con contar?
4. En el aviso de A sobre la captura 1, ¿quién figura como origen? ¿Por qué?
5. Arreglá B con la menor cantidad de cambios posible. ¿Qué captura prueba cada cambio?
6. Compará C con la tuya. Si son distintas y las dos aciertan, ¿en qué tráfico darían distinto?

Sin computadora: **salidas B**.

**Para retomar:** guardá las tres predicciones y el arreglo de B.

## 5. Dos capturas más, y la palabra `drop` (25 min)

1. Leé las capturas 7 y 8 con `leer.py`. Fijate en la ruta de la 7 y en el renglón `apertura` de la 8. Para cada una decidí si la pregunta se contesta que sí y **predecí** qué hace la regla C. Anotalo en `nuevas` y corré `bash check.sh nuevas`.
2. En cada una, ¿es un falso positivo, un falso negativo o ninguno? ¿Qué parte de C lo explica?
3. Decidí qué hacer con la 7: cambiar la regla o dejarla como está. Escribí el motivo y **qué dejarías de ver** con tu decisión. Si la cambiás y tenés Suricata, volvé a correr `check.sh regla` y mirá la 7 con `leer.py avisos` y la última carpeta `trabajo/salida-N`.
4. Alguien propone cambiar `alert` por `drop`. Antes de mirar, **predecí**: ¿qué va a decir `action` si Suricata lee la captura 2 con esa regla? ¿Y con `--simulate-ips`, que hace de cuenta que está en línea?

   ```sh
   sed 's/^alert/drop/' reglas/C.rules > trabajo/bloquear.rules
   mkdir trabajo/copia trabajo/enlinea
   suricata -r datos/captura-2.pcap -S trabajo/bloquear.rules -l trabajo/copia
   suricata -r datos/captura-2.pcap -S trabajo/bloquear.rules -l trabajo/enlinea --simulate-ips
   grep -h '"event_type":"alert"' trabajo/copia/eve.json trabajo/enlinea/eve.json
   ```

   El primer renglón es de la copia y el segundo, de la simulación. Compará `action`, `pcap_cnt` (el número de paquete en el que se decidió) y `status`.
5. Escribí para la fábrica qué cambia si la regla bloquea: dónde tiene que estar Suricata, qué le pasa a quien abre la página de la captura 7 y qué harías antes de decidirlo.

Sin Suricata: **salidas C**, después de predecir.

**Para retomar:** guardá tu decisión sobre la 7 y la nota del punto 5.

## 6. Una ronda nueva y un taller de paraguas (30 min)

**Sin ayuda.** Primero la ronda, después el caso.

### La ronda (10 min)

`reglas/ronda.rules` contesta otra pregunta, sobre la lista de precios:

```text
alert http 10.12.1.0/24 any -> 10.12.2.0/24 any (msg:"Cambio en la lista de precios"; flow:established,to_server; http.method; content:"POST"; http.uri; content:"/precios"; startswith; sid:1000010; rev:1;)
```

En `trabajo/` hay seis capturas nuevas, de `ronda-a.pcap` a `ronda-f.pcap`. Leelas con `leer.py`, escribí en `ronda` las letras de las que dan aviso y corré `bash check.sh ronda`. Si falla, explicá qué parte de la regla leíste mal.

### El taller (20 min)

Caso ficticio. Un taller de paraguas guarda sus moldes en `10.14.2.9`, con HTTP en los puertos 80 y 8080 y HTTPS en el 8443. Solo la computadora de diseño, `10.14.1.5`, puede cambiar un molde: lo hace con un pedido `PUT` a `/moldes/` y un número. La red de trabajo es `10.14.1.0/24`. Pusieron esta regla en un sensor que recibe una **copia** del tráfico:

```text
drop http any any -> 10.14.2.9 80 (msg:"Molde cambiado"; flow:established,to_server; http.method; content:"PUT"; http.uri; content:"/moldes"; sid:1000031; rev:1;)
```

Esto pasó en una tarde. La tabla se escribió para la clase:

| | Origen | Puerto | Pedido | Respuesta |
| --- | --- | --- | --- | --- |
| 1 | `10.14.1.5` | 80 | `PUT /moldes/12` | 200 |
| 2 | `10.14.1.18` | 80 | `PUT /moldes/12` | 200 |
| 3 | `10.14.1.18` | 8080 | `PUT /moldes/13` | 200 |
| 4 | `10.14.1.18` | 80 | `GET /moldes/12` | 200 |
| 5 | `10.14.1.22` | 80 | `PUT /viejos/moldes/3` | 200 |
| 6 | `10.14.1.22` | 8443 | no se puede leer | no se puede leer |

El informe del turno dice:

1. «Hubo tres avisos, así que hubo tres cambios de moldes que no correspondían.»
2. «Los avisos dicen `allowed`: alguien había autorizado esos cambios.»
3. «La regla dice `drop`, así que el pedido 2 no llegó al servidor.»
4. «Por el 8443 nadie cambió un molde.»

Entregá:

- en qué pedidos avisa la regla, uno por uno, y con qué parte lo decidís;
- un dictamen de cada punto del informe: se sostiene, está equivocado o falta evidencia, y con qué dato;
- la regla corregida, para avisar si **otro equipo de la red de trabajo** cambia un molde por HTTP sin cifrar;
- dos pruebas más que harías antes de usarla: una que tiene que avisar y una que no;
- si la pondrías a bloquear mañana, y por qué.

**Para retomar:** guardá tu dictamen antes de abrir la solución.

## Salidas guardadas

Los avisos son salidas reales de Suricata 7.0.10, el de Debian 13, que leyó estas mismas capturas el 23 de diciembre de 2026 en el CI de este repo. Las de `leer.py` tienen que dar igual en tu máquina.

**Salidas A.** Lo que se dijo en cada captura, con `leer.py captura`. En la 1, completo:

```text
== datos/captura-1.pcap
apertura: sí, desde el SYN
10.12.1.14:40112 -> 10.12.2.20:80
    GET /ayuda HTTP/1.1
    Host: pedidos.fuelle.test
    User-Agent: navegador-del-taller

10.12.2.20:80 -> 10.12.1.14:40112
    HTTP/1.1 200 OK
    Content-Type: text/plain; charset=utf-8
    Content-Length: 58

    La copia vieja estaba en /interno/respaldo. Ya no se usa.
```

Las otras, resumidas:

| Captura | Apertura | Cliente | Servidor | Pedido | Respuesta |
| --- | --- | --- | --- | --- | --- |
| 2 | sí | `10.12.1.14:40120` | `10.12.2.20:80` | `GET /interno/respaldo` | 200, «Copia del lunes: 214 pedidos.» |
| 3 | sí | `10.12.1.22:51300` | `10.12.2.20:8443` | bytes que no se leen como texto | bytes que no se leen como texto |
| 4 | sí | `10.12.1.22:51344` | `10.12.2.21:80` | `GET /interno/respaldo` | 200, «Copia del martes: 219 pedidos.» |
| 5 | sí | `10.12.1.31:38870` | `10.12.2.20:8080` | `GET /interno/respaldo?dia=lunes` | 404, «No existe esa página.» |
| 6 | sí | `10.12.1.31:38902` | `10.12.2.20:80` | `GET /buscar?texto=/interno/respaldo` | 200, «Sin resultados.» |
| 7 | sí | `10.12.1.22:51402` | `10.12.2.20:80` | `GET /interno/respaldo-guia` | 200, «Las copias se piden ahora en archivo.» |
| 8 | no está en la captura | `10.12.1.14:40044` | `10.12.2.20:80` | `GET /interno/respaldo` | 200, «Copia del lunes: 214 pedidos.» |

**Salidas B.** `leer.py avisos` con cada candidata, en las ocho capturas. Mirá las dos últimas recién en la parte 5:

```text
$ python3 leer.py avisos datos/eve/A
captura-1: avisos: 1
    10.12.2.20:80 -> 10.12.1.14:40112  1000001  allowed  A: respaldo viejo
captura-2: avisos: 1
    10.12.1.14:40120 -> 10.12.2.20:80  1000001  allowed  A: respaldo viejo
captura-3: sin avisos
captura-4: avisos: 1
    10.12.1.22:51344 -> 10.12.2.21:80  1000001  allowed  A: respaldo viejo
captura-5: avisos: 1
    10.12.1.31:38870 -> 10.12.2.20:8080  1000001  allowed  A: respaldo viejo
captura-6: avisos: 1
    10.12.1.31:38902 -> 10.12.2.20:80  1000001  allowed  A: respaldo viejo
captura-7: avisos: 1
    10.12.1.22:51402 -> 10.12.2.20:80  1000001  allowed  A: respaldo viejo
captura-8: avisos: 1
    10.12.1.14:40044 -> 10.12.2.20:80  1000001  allowed  A: respaldo viejo
$ python3 leer.py avisos datos/eve/B
captura-1: sin avisos
captura-2: avisos: 1
    10.12.1.14:40120 -> 10.12.2.20:80  1000002  allowed  B: respaldo viejo
captura-3: sin avisos
captura-4: sin avisos
captura-5: sin avisos
captura-6: avisos: 1
    10.12.1.31:38902 -> 10.12.2.20:80  1000002  allowed  B: respaldo viejo
captura-7: avisos: 1
    10.12.1.22:51402 -> 10.12.2.20:80  1000002  allowed  B: respaldo viejo
captura-8: sin avisos
$ python3 leer.py avisos datos/eve/C
captura-1: sin avisos
captura-2: avisos: 1
    10.12.1.14:40120 -> 10.12.2.20:80  1000003  allowed  C: respaldo viejo
captura-3: sin avisos
captura-4: sin avisos
captura-5: avisos: 1
    10.12.1.31:38870 -> 10.12.2.20:8080  1000003  allowed  C: respaldo viejo
captura-6: sin avisos
captura-7: avisos: 1
    10.12.1.22:51402 -> 10.12.2.20:80  1000003  allowed  C: respaldo viejo
captura-8: sin avisos
```

**Salidas C.** Los dos avisos del punto 4 de la parte 5, con los campos que se comparan:

| Cómo corrió | `action` | `pcap_cnt` | `status` |
| --- | --- | --- | --- |
| Leyendo una copia | `allowed` | 7 | 200 |
| Con `--simulate-ips` | `blocked` | 4 | no está |

En la captura 2, el paquete 4 es el pedido y el 6, la respuesta.

**La ronda 3**, resumida:

| Captura | Cliente | Servidor | Pedido | Cuerpo del pedido | Respuesta |
| --- | --- | --- | --- | --- | --- |
| a | `10.12.1.41` | `10.12.2.20:80` | `GET /ayuda` | no tiene | 200, «Los cambios van con POST a /precios.» |
| b | `10.12.3.56` | `10.12.2.21:8080` | `POST /precios` | `fuelle=120` | 403, «No tenés permiso.» |
| c | `10.12.1.51` | `10.12.2.20:80` | `POST /notas` | «Revisar /precios antes del viernes» | 200, «Listo.» |
| d | `10.12.1.44` | `10.12.2.20:80` | `POST /precios-mayoristas` | `fuelle=120` | 200, «Listo.» |
| e | `10.12.1.21` | `10.12.2.20:8080` | `POST /borrador/precios` | `fuelle=120` | 200, «Listo.» |
| f | `10.12.1.12` | `10.12.2.20:8443` | bytes que no se leen como texto | no se sabe | bytes que no se leen como texto |
