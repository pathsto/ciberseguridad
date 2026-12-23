# Cuatro conexiones y doce afirmaciones

La práctica suma 170 minutos en seis partes. Podés cortar al terminar cualquiera: la nota «Para retomar» dice qué guardar. Si la hacés en dos sesiones, el mejor corte es al final de la parte 3.

**Ayuda permitida: documentación** en las partes 1 a 5: los textos de la clase, el README del laboratorio y las páginas enlazadas. Sirve para buscar qué quiere decir un campo, no para que te den el resultado. En la parte 6, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

**Elegí una vía** y anotala:

- **Con Linux o macOS:** necesitás Bash y Python 3.9 o posterior. No se instala nada más. En Windows sirve una máquina virtual con Linux o WSL, el Linux que se instala dentro de Windows.
- **Sin eso:** hacés el mismo trabajo en papel o en una planilla con las salidas guardadas del final, y te corregís con la solución. Junto a cada resultado anotá «leído», no «ejecutado».

Todos los datos son inventados. Los programas leen archivos: ninguno captura tráfico, descifra ni mira tu red, y nada usa la red después de bajar el laboratorio.

**Si algo falla, no sigas con el paso siguiente.** Anotá el comando y el mensaje, y mirá «Si algo falla» en el README.

## 1. Qué oculta ECH y qué hay en los registros (30 min)

1. Conseguí el laboratorio, si no lo tenés: `git clone --depth 1 https://github.com/pathsto/ciberseguridad`. Sin `git`, en esa misma página, **Code** y **Download ZIP**. Si bajaste el ZIP, la primera carpeta se llama `ciberseguridad-main`. Después:

   ```sh
   cd ciberseguridad/tramos/seguridad-redes/labs/10-trafico-cifrado
   python3 --version
   bash preparar.sh
   ls trabajo
   ```

   `python3 --version` tiene que mostrar 3.9 o un número mayor. `preparar.sh` crea `trabajo/`, donde vas a escribir.
2. Leé en inglés el [§1 de RFC 9849](https://www.rfc-editor.org/rfc/rfc9849.html#section-1), «Introduction». Son cuatro párrafos. «Anonymity set» es el grupo de sitios que, mirados desde afuera, no se distinguen. Contestá con tus palabras y copiá la frase corta en la que te apoyás:
   - ¿Qué dato de TLS 1.3 quedaba sin cifrar y es el más delicado?
   - ¿Qué se sigue sabiendo de la conexión aunque se use ECH?
   - ¿Por qué otros dos caminos se puede ver el sitio igual?
3. Mirá los registros:

   ```sh
   cat datos/equipos.txt
   python3 registros.py mostrar datos/flujos.csv
   python3 registros.py mostrar datos/dns.csv
   python3 registros.py mostrar datos/tls.csv
   python3 registros.py mostrar datos/proxy.csv
   python3 registros.py mostrar datos/equipo.csv
   ```

   **Caso ficticio.** Un taller repara acordeones. Es el 18 de noviembre de 2026, y todas las horas están en UTC. El sensor está en el router, antes de que cambie las direcciones para salir a internet, y no perdió paquetes. Las direcciones de los equipos son fijas.

   | Archivo | Qué trae |
   | --- | --- |
   | `equipos.txt` | Qué equipo tiene cada dirección |
   | `flujos.csv` | Los flujos de cuatro conexiones, un renglón por sentido. Las consultas al resolver, el servidor de nombres propio, se sacaron porque están en `dns.csv` |
   | `dns.csv` | Lo que le preguntaron al resolver entre las 14:00 y las 15:00 |
   | `tls.csv` | Lo que el sensor vio del comienzo de TLS en las conexiones al puerto 443. `server_name` es el nombre a la vista; `ech`, si estaba la extensión; `established`, si la conexión cifrada quedó armada; `subject`, el nombre del certificado, si se ve |
   | `proxy.csv` | Lo que anotó el proxy. `bytes_subida` son los que mandó el equipo por el túnel. `resultado` 200 quiere decir que el túnel se abrió |
   | `equipo.csv` | Lo que anotó el programa de copias, que solo está en `oficina`. Entra con una cuenta propia, `copias`. `respuesta=201` es lo que contestó el servidor: «creado» |

   Los `id` están para citar: `F01` es un flujo, `D01` una consulta, `T01` un comienzo de TLS, `X01` un pedido al proxy y `E01` una anotación del equipo.
4. **Armá las cuatro conexiones.** En una hoja, juntá las líneas que hablan de la misma, por direcciones, puertos y hora. Llamalas por su equipo: `planos`, `mostrador`, `taller` y `oficina`. Este comando trae las líneas que tienen un dato:

   ```sh
   python3 registros.py buscar datos 10.12.1.22
   ```

5. **La predicción.** Dos de las cuatro tienen algo raro: en una falta una línea que las otras tienen, y en otra hay flujos de más. ¿Cuáles son y qué lo explica?

Sin Linux ni macOS: **salidas A**.

**Para retomar:** guardá tus respuestas y la hoja con las cuatro conexiones.

## 2. Las doce afirmaciones (45 min)

Alguien escribió doce frases sobre esas conexiones:

1. `mostrador` se conectó a `203.0.113.40`, puerto 443.
2. `planos` subió un archivo a `moldes.example`.
3. Eusebio estaba usando `taller` a las 14:32.
4. `oficina` subió `presupuesto-07.ods` a `copias.example`.
5. Lo que mandó `planos` incluía datos de clientes.
6. `taller` le pidió al proxy un túnel hacia `repuestos.example`, puerto 443.
7. `mostrador` usó `portada.example` y ningún otro sitio.
8. `mostrador` entró a un sitio de apuestas.
9. `planos` le mandó a `198.51.100.30` más de 4 MB en paquetes IP.
10. `taller` abrió la página `/precios` de `repuestos.example`.
11. `oficina` le preguntó al resolver por `copias.example` y recibió `203.0.113.75`.
12. En esa conexión, `oficina` mandó `presupuesto-07.ods` y ningún otro archivo.

Ninguna está refutada: las doce van en una de las tres categorías.

1. **Predecí** cuántas van a quedar probadas. Anotalo antes de empezar.
2. Clasificalas de a una, con las dos preguntas de la primera lectura. Escribí en `trabajo/respuestas.txt`, un renglón por afirmación, con cuatro partes separadas por `|`:

   ```text
   número | categoría | líneas | qué dato falta
   ```

   - **Probada:** la línea que lo muestra. El dato que falta queda vacío.
   - **Compatible:** la línea que apunta a eso, y el dato que lo decidiría.
   - **Sin evidencia:** las líneas quedan vacías. Va el dato que falta.

   Este ejemplo es de la fábrica de letreros de la lectura: `2 | compatible | T1 F2 | el registro de descargas de diseno`.
3. Para cada compatible escribí en tus notas **otra explicación** que las mismas líneas admitan. Si no encontrás ninguna, revisá si está probada.

**Para retomar:** guardá `respuestas.txt` y tus explicaciones.

## 3. Comprobar y corregir (20 min)

1. Marcá las dos que más dudas te dan. Después:

   ```sh
   bash check.sh doce
   ```

   Dice qué afirmación revisar y por qué, no la respuesta. Acepta cualquier línea que alcance, y otras de la misma conexión al lado. «Qué dato falta» no lo corrige un programa: solo mira que hayas escrito algo.
2. Corregí de a una. Antes de cambiar una categoría, volvé a las líneas: probar las tres hasta que pase no te enseña nada.
3. Compará tu predicción. Si esperabas más probadas, ¿qué palabra de la frase pedía más que la línea?

Sin Linux ni macOS: corregite con la parte 2 de la solución, que explica cada una.

**Para retomar:** guardá qué cambiaste y por qué. Este es un buen lugar para cortar.

## 4. Una ronda con otros registros (25 min)

`trabajo/ronda/` trae otras tres conexiones del mismo taller, con otros equipos, y seis afirmaciones. La misma frase puede cambiar de categoría según qué registros haya. La cuenta `copias` sigue siendo la del programa de copias.

1. Miralas:

   ```sh
   cat trabajo/ronda/equipos.txt trabajo/ronda/afirmaciones.txt
   for f in flujos dns tls proxy equipo; do python3 registros.py mostrar trabajo/ronda/$f.csv; done
   ```

2. **Predecí:** ¿qué equipo tiene un registro propio y cuál no? ¿Qué frases dependen de eso?
3. Contestá en los renglones `R1` a `R6` de `trabajo/respuestas.txt` y corré `bash check.sh ronda`.
4. Elegí una afirmación compatible o sin evidencia. Escribí, con el formato de estos archivos, la línea inventada que la volvería probada.

Sin Linux ni macOS: **salidas B**, que traen la ronda 3.

**Para retomar:** guardá tus respuestas y el número de ronda, que está en `trabajo/numero.txt`.

## 5. Elegir qué registro sumar (25 min)

El taller tiene tres preguntas abiertas:

- **P1.** ¿Qué archivos salen de `planos` hacia `moldes.example`?
- **P2.** ¿A qué sitio se conecta `mostrador` cuando TLS muestra `portada.example`?
- **P3.** ¿La copia de `presupuesto-07.ods` se puede recuperar?

Y estas opciones sobre la mesa:

| | Opción | Qué guardaría |
| --- | --- | --- |
| a | Registro de subidas del programa que usa `planos` | Archivo, hora, destino y resultado, de ese programa |
| b | Hacer pasar `mostrador` por el proxy | Equipo, hora, nombre de destino y bytes. Sin cuenta |
| c | Historial del navegador de todos los equipos | Cada página abierta por cada persona |
| d | Descifrar en el medio | El contenido de las conexiones de todos los equipos |
| e | Bajar la copia y abrirla | Nada nuevo: es una prueba, no un registro |
| f | Guardar todos los paquetes, sin descifrar | Todo lo que ya se ve, y además lo cifrado |

1. Para cada pregunta, escribí qué opciones **la contestan**. Pueden ser más de una.
2. Entre esas, elegí la que junta menos datos de personas. Anotá qué campo sacarías, cuántos días guardarías y quién lo lee.
3. Compará tu elección para P1 con descifrar en el medio, en cuatro renglones: qué contesta cada una, qué junta de más, qué hay que cambiar en los equipos y qué sigue sin contestar.
4. ¿Hay alguna de las tres que descifrar **no** conteste? ¿Y alguna en la que decidirías no juntar nada más?

Es una comparación en papel: no hay que instalar ni descifrar nada.

**Para retomar:** guardá tu tabla y la comparación.

## 6. El taller de marionetas (25 min)

Las dos vías hacen esta parte igual, en papel y **sin ayuda**. Caso ficticio. La tabla se escribió para la clase; no es la salida de un programa.

Un taller de marionetas tiene dos equipos con dirección fija: `hilos` (`10.15.1.21`) y `tablero` (`10.15.1.20`). El sensor no perdió paquetes. Estas son **todas** las conexiones de los dos con internet entre las 20:00 y las 20:30 UTC:

```text
E1  20:09:40  hilos    programa=sistema  evento=sesion-abierta  cuenta=ines
D1  20:09:58  10.15.1.21 preguntó por bocetos.example y recibió 203.0.113.90
F1  20:10:02 a 20:10:09  10.15.1.21:50400 -> 203.0.113.90:443   tcp     60 paquetes      9.800 bytes
F2  20:10:02 a 20:10:09  203.0.113.90:443 -> 10.15.1.21:50400   tcp     48 paquetes     61.200 bytes
T1  20:10:02  10.15.1.21:50400 -> 203.0.113.90:443   TLS 1.3  nombre a la vista: bocetos.example  ECH: no
F3  20:12:00 a 20:15:10  10.15.1.20:50912 -> 198.51.100.44:443  tcp  5.900 paquetes  8.480.000 bytes
F4  20:12:00 a 20:15:10  198.51.100.44:443 -> 10.15.1.20:50912  tcp  2.950 paquetes    156.000 bytes
T2  20:12:00  10.15.1.20:50912 -> 198.51.100.44:443  TLS 1.3  nombre a la vista: acceso.example   ECH: sí
E2  20:15:09  tablero  programa=sincro   evento=subida-fallida  cuenta=sincro  archivo=obra-final.mp4 destino=archivo-obras.example
```

Este es el informe que te pasan:

1. «`hilos` pidió, en TLS, el nombre `bocetos.example`.»
2. «En ese rato, `tablero` terminó de subir `obra-final.mp4`.»
3. «Inés estaba usando `hilos` a las 20:10.»
4. «`tablero` intentó mandar un archivo a `archivo-obras.example`, aunque en TLS se vea otro nombre.»
5. «Quien usaba `hilos` quería copiar un boceto ajeno.»
6. «`hilos` mandó un video de 50 MB por internet entre las 20:00 y las 20:30.»
7. «Los 8,48 MB que salieron de `tablero` eran una parte de `obra-final.mp4`.»

Acá puede haber afirmaciones **refutadas**. Entregá:

- la categoría de cada punto, con la línea o con el dato que falta;
- por qué T2 y E2 traen nombres distintos y si eso es una contradicción;
- la pregunta que más importa para el taller, el registro o la prueba que la contesta y por qué no hace falta descifrar nada;
- un renglón que escribirías vos en lugar del punto 5.

**Para retomar:** guardá tu dictamen antes de abrir la solución.

## Salidas guardadas

Son salidas reales de este laboratorio, corrido el 23 de diciembre de 2026 en macOS, con Python 3.14.3. Los datos de `datos/` son siempre los mismos, y una ronda sale igual para el mismo número. `mostrar` saca la fecha de las horas para que la tabla entre, y pone `-` donde el campo está vacío.

**Salidas A.** Los registros de la parte 1:

```text
$ cat datos/equipos.txt
10.12.1.9   oficina
10.12.1.14  planos
10.12.1.22  mostrador
10.12.1.31  taller
10.12.2.20  proxy
10.12.2.53  resolver
```

```text
$ python3 registros.py mostrar datos/flujos.csv
id   inicio         fin            origen         puerto_origen  destino        puerto_destino  protocolo  paquetes  bytes
F01  14:05:10.120Z  14:05:52.400Z  10.12.1.14     51820          198.51.100.30  443             tcp        2960      4262310
F02  14:05:10.151Z  14:05:52.398Z  198.51.100.30  443            10.12.1.14     51820           tcp        1480      81900
F03  14:18:02.010Z  14:21:40.300Z  10.12.1.22     49702          203.0.113.40   443             tcp        2110      138400
F04  14:18:02.034Z  14:21:40.296Z  203.0.113.40   443            10.12.1.22     49702           tcp        6480      9402000
F05  14:32:20.050Z  14:32:58.200Z  10.12.1.31     40112          10.12.2.20     3128            tcp        214       19640
F06  14:32:20.051Z  14:32:58.199Z  10.12.2.20     3128           10.12.1.31     40112           tcp        640       861000
F07  14:32:20.120Z  14:32:58.190Z  10.12.2.20     58230          192.0.2.80     443             tcp        212       19300
F08  14:32:20.148Z  14:32:58.188Z  192.0.2.80     443            10.12.2.20     58230           tcp        636       860600
F09  14:40:01.200Z  14:40:19.800Z  10.12.1.9      55340          203.0.113.75   443             tcp        1700      2433900
F10  14:40:01.226Z  14:40:19.798Z  203.0.113.75   443            10.12.1.9      55340           tcp        850       49100
```

```text
$ python3 registros.py mostrar datos/dns.csv
id   hora           cliente     nombre             tipo  resultado  respuestas
D01  14:05:10.080Z  10.12.1.14  moldes.example     A     NOERROR    198.51.100.30
D02  14:32:20.090Z  10.12.2.20  repuestos.example  A     NOERROR    192.0.2.80
D03  14:40:01.150Z  10.12.1.9   copias.example     A     NOERROR    203.0.113.75
```

```text
$ python3 registros.py mostrar datos/tls.csv
id   hora           origen      puerto_origen  destino        puerto_destino  version  server_name        ech  established  subject
T01  14:05:10.182Z  10.12.1.14  51820          198.51.100.30  443             TLSv13   moldes.example     no   si           -
T02  14:18:02.060Z  10.12.1.22  49702          203.0.113.40   443             TLSv13   portada.example    si   si           -
T03  14:32:20.177Z  10.12.2.20  58230          192.0.2.80     443             TLSv12   repuestos.example  no   si           CN=repuestos.example
T04  14:40:01.254Z  10.12.1.9   55340          203.0.113.75   443             TLSv13   copias.example     no   si           -
```

```text
$ python3 registros.py mostrar datos/proxy.csv
id   hora_fin       cliente     cuenta   metodo   pedido                 resultado  bytes_subida  bytes_bajada
X01  14:32:58.195Z  10.12.1.31  eusebio  CONNECT  repuestos.example:443  200        8260          827500
```

```text
$ python3 registros.py mostrar datos/equipo.csv
id   hora           equipo   programa  cuenta  evento            detalle
E01  14:40:01.100Z  oficina  copiador  copias  subida-iniciada   archivo=presupuesto-07.ods bytes=2340112 destino=copias.example
E02  14:40:19.790Z  oficina  copiador  copias  subida-terminada  archivo=presupuesto-07.ods bytes=2340112 destino=copias.example respuesta=201
```

**Salidas B.** La ronda 3:

```text
$ cat trabajo/ronda/equipos.txt trabajo/ronda/afirmaciones.txt
10.12.1.85  barniz
10.12.1.57  embalaje
10.12.1.87  deposito
R1. `deposito` se conectó a `203.0.113.186`, puerto 443.
R2. `deposito` subió un archivo.
R3. `barniz` subió un archivo.
R4. `barniz` abrió la página `/cuenta` de `fuelles.example`.
R5. `embalaje` subió un archivo.
R6. `embalaje` se conectó a `198.51.100.96`, puerto 443.
```

```text
$ python3 registros.py mostrar trabajo/ronda/flujos.csv
id    inicio         fin            origen         puerto_origen  destino        puerto_destino  protocolo  paquetes  bytes
F101  17:12:01.603Z  17:12:40.796Z  10.12.1.85     59420          10.12.2.20     3128            tcp        1188      1746432
F102  17:12:01.623Z  17:12:40.794Z  10.12.2.20     3128           10.12.1.85     59420           tcp        600       36423
F103  17:12:01.663Z  17:12:40.736Z  10.12.2.20     45813          192.0.2.35     443             tcp        1188      1746432
F104  17:12:01.683Z  17:12:40.734Z  192.0.2.35     443            10.12.2.20     45813           tcp        600       36423
F105  17:15:55.796Z  17:16:17.668Z  10.12.1.57     50158          198.51.100.96  443             tcp        3250      4842489
F106  17:15:55.816Z  17:16:17.666Z  198.51.100.96  443            10.12.1.57     50158           tcp        1639      89766
F107  17:20:59.668Z  17:21:21.342Z  10.12.1.87     47355          203.0.113.186  443             tcp        1618      2406717
F108  17:20:59.688Z  17:21:21.340Z  203.0.113.186  443            10.12.1.87     47355           tcp        816       49196
```

```text
$ python3 registros.py mostrar trabajo/ronda/dns.csv
id    hora           cliente     nombre             tipo  resultado  respuestas
D101  17:12:01.643Z  10.12.2.20  fuelles.example    A     NOERROR    192.0.2.35
D102  17:20:59.623Z  10.12.1.87  botoneras.example  A     NOERROR    203.0.113.186
```

```text
$ python3 registros.py mostrar trabajo/ronda/tls.csv
id    hora           origen      puerto_origen  destino        puerto_destino  version  server_name        ech  established  subject
T101  17:12:01.713Z  10.12.2.20  45813          192.0.2.35     443             TLSv13   fuelles.example    no   si           -
T102  17:15:55.851Z  10.12.1.57  50158          198.51.100.96  443             TLSv13   entrada.example    si   si           -
T103  17:20:59.723Z  10.12.1.87  47355          203.0.113.186  443             TLSv13   botoneras.example  no   si           -
```

```text
$ python3 registros.py mostrar trabajo/ronda/proxy.csv
id    hora_fin       cliente     cuenta  metodo   pedido               resultado  bytes_subida  bytes_bajada
X101  17:12:40.796Z  10.12.1.85  nelida  CONNECT  fuelles.example:443  200        1684656       5223
```

```text
$ python3 registros.py mostrar trabajo/ronda/equipo.csv
id    hora           equipo    programa  cuenta  evento            detalle
E101  17:15:55.706Z  embalaje  copiador  copias  subida-iniciada   archivo=facturas-10.zip bytes=4663850 destino=envios.example
E102  17:16:17.658Z  embalaje  copiador  copias  subida-terminada  archivo=facturas-10.zip bytes=4663850 destino=envios.example respuesta=201
```
