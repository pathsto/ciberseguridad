# Un aviso, tres registros y un equipo mal acusado

La práctica suma 190 minutos en seis partes. Podés cortar al terminar cualquiera: la nota «Para retomar» dice qué guardar. Si la hacés en dos sesiones, el mejor corte es al final de la parte 3.

**Ayuda permitida: documentación** en las partes 1 a 5: los textos de la clase, el README del laboratorio y las páginas enlazadas. Sirve para buscar cómo se usa algo, no para que te den el resultado. En la parte 6, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

**Elegí una vía** y anotala:

- **Con Linux o macOS:** necesitás Bash y Python 3.9 o posterior. No se instala nada más. En Windows sirve una máquina virtual con Linux o WSL, el Linux que se instala dentro de Windows.
- **Sin eso:** hacés el mismo trabajo en papel o en una planilla con las salidas guardadas del final, y te corregís con la solución. Junto a cada resultado anotá «leído», no «ejecutado».

Todos los datos son inventados. Los programas leen archivos: ninguno pregunta nombres, captura tráfico ni mira tu red, y nada usa la red después de bajar el laboratorio.

**Si algo falla, no sigas con el paso siguiente.** Anotá el comando y el mensaje, y mirá «Si algo falla» en el README.

## 1. Qué pide la guía y qué hay en los archivos (25 min)

1. Conseguí el laboratorio, si no lo tenés: `git clone --depth 1 https://github.com/pathsto/ciberseguridad`. Sin `git`, en esa misma página, **Code** y **Download ZIP**. Si bajaste el ZIP, la primera carpeta se llama `ciberseguridad-main`. Después:

   ```sh
   cd ciberseguridad/tramos/seguridad-redes/labs/09-consultas-de-nombres
   python3 --version
   bash preparar.sh
   ls trabajo
   ```

   `python3 --version` tiene que mostrar 3.9 o un número mayor. `preparar.sh` crea `trabajo/`, donde vas a escribir.
2. Leé en inglés el §2.1.3 de la guía [SP 800-81r3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-81r3.pdf) del NIST, «DNS for Digital Forensics and Incident Response». Es menos de una página: empieza en la que lleva el número 8 al pie. Contestá con tus palabras y copiá la frase corta en la que te apoyás:
   - ¿Alcanza con registrar las consultas de ahora?
   - ¿Con qué otro registro hay que cruzarlas para saber de qué equipo era una dirección, y qué tiene que guardar ese registro?
   - Guardar todo cuesta. ¿Qué dice la guía que se registre **siempre**?
3. Mirá los tres archivos del día:

   ```sh
   python3 registros.py mostrar datos/consultas.csv
   python3 registros.py mostrar datos/prestamos.csv
   python3 registros.py mostrar datos/flujos.csv
   ```

   **Caso ficticio.** Una sodería llena sifones y los reparte en camión. Es el 18 de noviembre de 2026. Sus equipos están en `10.7.1.0/24` y sus servidores, en `10.7.2.0/24`.

   | Archivo | Qué trae | Hora |
   | --- | --- | --- |
   | `consultas.csv` | Todo lo que le preguntaron al resolver de la sodería desde las 00:00 UTC, salvo las dos series de la parte 5 | UTC |
   | `prestamos.csv` | Los préstamos de DHCP. Cada renglón junta la entrega y sus renovaciones | Local, `-03:00` |
   | `flujos.csv` | Lo que pasó por el router, antes de que cambie las direcciones para salir a internet. No perdió paquetes. Las conversaciones con el resolver propio se sacaron, porque ya están en `consultas.csv` | UTC |

   La columna `id` está para poder citar: `C05` es una consulta, `P3` un préstamo y `F07` un flujo. En los flujos, `paq` es la cantidad de paquetes. En `agente` trabaja un agente de IA.
4. **Buscá a mano** dos cosas, sin sacar conclusiones todavía: una dirección que haya tenido más de un equipo, y un equipo que haya tenido más de una dirección. ¿Qué columna te lo dice en cada caso?
5. **La predicción.** A las 16:00, hora local, llega un aviso: el nombre `premio-sifones.example` se usó en correos engañosos. La encargada busca en las consultas, encuentra `10.7.1.34` y dice: «Es la tablet de ventas. Entró al sitio: la formateo». Escribí qué comprobarías antes de darle la razón y qué esperás encontrar.

Sin Linux ni macOS: **salidas A**.

**Para retomar:** guardá tus respuestas y tu predicción.

## 2. Siete cruces y una ronda (60 min)

Para cada consulta se averiguan cuatro cosas: el **préstamo** que dice qué equipo era, la **dirección** que recibió, el **flujo de ida** hacia ella y si hay **vuelta**.

1. **El primero, paso a paso.** Tomá `C05`, la consulta por el nombre del aviso:
   - ¿Qué `cliente` preguntó, y a qué hora UTC?
   - Mirá sus préstamos y sus flujos. El último dato filtra los renglones que traen esa dirección:

     ```sh
     python3 registros.py mostrar datos/prestamos.csv 10.7.1.34
     python3 registros.py mostrar datos/flujos.csv 10.7.1.34
     ```

   - Pasá las horas de los préstamos a UTC, sumando tres. ¿En cuál cae la consulta?
   - ¿Hay un flujo de ida del mismo equipo, posterior a la consulta y hacia la dirección recibida? ¿Y su vuelta?
2. Abrí `trabajo/respuestas.txt` con un editor de texto y completá el renglón `C05`. Va así, con otros números:

   ```text
   C99 P9 192.0.2.200 F98 con
   ```

   Se lee: préstamo, dirección, flujo de ida, y `con` o `sin` vuelta. Si no hay flujo, después de la dirección va `ninguno`. Si la consulta no recibió una dirección, va `ninguna ninguno`.
3. Hacé lo mismo con `C01`, `C07`, `C09`, `C10`, `C11` y `C14`. Si hay más de un flujo posible, citá el primero después de la consulta. Antes de comprobar, anotá cuál te da más dudas.

   ```sh
   bash check.sh cruces
   ```

   Dice qué dato revisar, no la respuesta. «Todo coincide» quiere decir que los cruces están bien; no que hayas entendido por qué.
4. Escribí una frase para `C07`, otra para `C09` y otra para `C14`: qué se puede afirmar y qué no. Las tres se parecen. ¿En qué se distinguen?
5. **Una ronda nueva.** `trabajo/ronda/` trae los registros de otro día, con otros equipos. Al final de la parte 2 de `respuestas.txt` hay cinco consultas para cruzar igual que antes:

   ```sh
   python3 registros.py mostrar trabajo/ronda/consultas.csv
   python3 registros.py mostrar trabajo/ronda/prestamos.csv
   python3 registros.py mostrar trabajo/ronda/flujos.csv
   bash check.sh ronda
   ```

   Por lo menos una trae la trampa de la dirección que cambió de equipo. ¿Cuál es, y cómo te diste cuenta?

Sin Linux ni macOS: **salidas A** para los siete cruces y **salidas B**, que traen la ronda 3.

**Para retomar:** guardá `respuestas.txt`, tus tres frases y el número de ronda, que está en `trabajo/numero.txt`.

## 3. La línea de tiempo del aviso (30 min)

La encargada necesita algo que pueda leer en dos minutos y que se pueda comprobar.

1. **Predecí** cuántos pasos hacen falta para contestar estas tres preguntas, con un registro que sostenga cada paso:
   - ¿Qué equipos preguntaron por `premio-sifones.example`?
   - ¿Cuál se conectó después con la dirección recibida, y volvió algo?
   - ¿De quién era `10.7.1.34` cuando se hizo la consulta, y de quién cuando llegó el aviso?
2. Escribí la línea en `trabajo/linea.csv`, un renglón por paso y en orden: hora en UTC, registro y qué muestra. Por ejemplo, con un paso que no es de este caso:

   ```text
   10:42:03,C01,"oficina pregunta por correo.nube.example"
   ```

   La hora es la del registro. En un préstamo o en un flujo podés usar la de inicio o la de fin. Los préstamos están en hora local: pasalos a UTC. Ojo con el que empezó el día anterior.
3. Comprobá:

   ```sh
   bash check.sh linea
   ```

   Revisa horas, orden y que no falte un registro necesario. **No lee tus frases:** esas las revisás vos con el punto que sigue.
4. Releé cada frase y tachá lo que su registro no muestra. Buscá sobre todo: nombres de personas, «entró al sitio», «vio la página», «descargó» y «fue engañada».
5. Escribile a la encargada un párrafo: qué está probado, qué no, qué equipo hay que revisar primero y qué pasa con la tablet.

**Para retomar:** guardá `linea.csv` y tu párrafo. Este es un buen lugar para cortar.

## 4. Conexiones sin pregunta (20 min)

1. Buscá los flujos **de ida** cuyo equipo no tiene, en `consultas.csv`, una consulta anterior que le haya dado esa dirección. Empezá por predecir cuántos hay. Cuidado con los que sí tienen una consulta, pero de un rato antes.
2. Anotalos en el renglón `sueltos` de `respuestas.txt`, por ejemplo `sueltos F98 F99`, y comprobá:

   ```sh
   bash check.sh sueltos
   ```

3. Para cada uno escribí dos explicaciones que sigan en pie y un dato que las separaría, con dónde lo buscarías. Mirá los puertos de destino.
4. `F09` no está en la lista. ¿Por qué el equipo se conectó sin volver a preguntar? ¿Qué número de `C01` lo permite?
5. `F15` va a la misma dirección que `premio-sifones.example`. ¿Se puede decir que ese equipo entró al sitio del aviso? Fijate qué otro nombre recibió esa dirección.
6. Anotá qué se ve y qué no se ve en estos registros en dos casos: si la respuesta estaba en la **caché** del equipo, y si el equipo usó **DNS cifrado** con otro servidor.

Sin Linux ni macOS: **salidas A**.

**Para retomar:** guardá tus explicaciones.

## 5. Una ráfaga y una serie de nombres largos (25 min)

El mismo día hubo dos series que se guardaron aparte. No están en `consultas.csv`, y en `flujos.csv` no hay ninguna conexión que salga de ellas.

1. Miralas y resumilas:

   ```sh
   python3 registros.py mostrar datos/rafaga.csv
   python3 registros.py resumir datos/rafaga.csv
   python3 registros.py mostrar datos/largos.csv
   python3 registros.py resumir datos/largos.csv
   ```

   Una **etiqueta** es cada parte del nombre entre puntos.
2. ¿De qué equipo salió cada serie? Escribí el préstamo en los renglones `rafaga` y `largos`, y comprobá con `bash check.sh series`.
3. Para cada serie completá:

   | | Ráfaga | Nombres largos |
   | --- | --- | --- |
   | Qué tiene de raro, con números | | |
   | Una causa común | | |
   | Una causa preocupante | | |
   | El primer dato que las separaría, y dónde está | | |
   | Qué encontrarías si fuera la común | | |
   | Qué encontrarías si fuera la preocupante | | |

4. En la serie larga, dos nombres recibieron `127.0.0.2`, una dirección que siempre es «este mismo equipo» y no lleva a ningún sitio. ¿Qué puede estar contestando ese servidor, si no es una dirección para conectarse?
5. Alguien dice: «En las dos series no hubo conexiones, así que en las dos no salió nada». ¿Vale para las dos? ¿Qué recibió el dueño de `fichas.example`?

Sin Linux ni macOS: **salidas C**.

**Para retomar:** guardá la tabla.

## 6. El criadero de caracoles (30 min)

Las dos vías hacen esta parte igual, en papel y **sin ayuda**. Caso ficticio.

Un criadero de caracoles está tres horas detrás de UTC. Sus equipos están en `10.4.1.0/24`. Es el 25 de noviembre de 2026. El sensor está en el router, ve todo lo que sale y todo lo que entra, y no perdió paquetes. Las tablas se escribieron para la clase; no son la salida de un programa.

**A.** Las consultas que recibió el resolver propio desde las 11:00 UTC. Las anteriores se borraron:

| | hora UTC | cliente | nombre | resultado | respuesta | TTL |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 11:58:40 | 10.4.1.15 | `recetas-mar.example` | NOERROR | 192.0.2.120 | 60 |
| 2 | 12:10:05 | 10.4.1.15 | `clima-valle.example` | NOERROR | 198.51.100.7 | 86400 |
| 3 | 15:20:30 | 10.4.1.15 | `recetas-mar.example` | NOERROR | 192.0.2.120 | 60 |
| 4 a 43 | de 15:21:00 a 15:40:30, cada 30 s | 10.4.1.18 | `humedad.criadero.test` | NXDOMAIN | | |

**B.** Los préstamos, en hora local (`-03:00`):

| | inicio | fin | dirección | equipo |
| --- | --- | --- | --- | --- |
| a | 08:30:00 | 11:30:00 | 10.4.1.15 | `empaque` |
| b | 12:05:00 | 17:00:00 | 10.4.1.15 | `notebook-visita` |
| c | 08:00:00 | 18:00:00 | 10.4.1.18 | `sala-cria` |

**C.** Los flujos del día, en UTC, que van a las dos direcciones recibidas o vienen de ellas. Los demás no te los pasaron:

| | inicio | fin | origen | destino | paquetes |
| --- | --- | --- | --- | --- | --- |
| i | 12:10:06 | 12:10:09 | 10.4.1.15:44120 | 198.51.100.7:443 | 12 |
| ii | 12:10:06 | 12:10:09 | 198.51.100.7:443 | 10.4.1.15:44120 | 14 |
| iii | 15:20:31 | 15:20:34 | 10.4.1.15:51904 | 192.0.2.120:443 | 3 |
| iv | 16:40:02 | 16:40:05 | 10.4.1.18:39011 | 198.51.100.7:443 | 11 |
| v | 16:40:02 | 16:40:05 | 198.51.100.7:443 | 10.4.1.18:39011 | 13 |

Este es el informe que te pasan:

1. «`empaque` se conectó por esta red con la dirección de `recetas-mar.example`.»
2. «`notebook-visita` preguntó por `recetas-mar.example`, y el resolver le contestó `192.0.2.120`.»
3. «A las 15:20, `notebook-visita` descargó algo desde `192.0.2.120`.»
4. «`sala-cria` usa DNS cifrado: a las 16:40 se conectó con una dirección sin haberla preguntado.»
5. «Las cuarenta consultas de `sala-cria` las hizo un programa malicioso.»
6. «En todo el día, solo `empaque` y `notebook-visita` preguntaron por `recetas-mar.example`.»
7. «A las 12:10, hora local, `10.4.1.15` se conectó con `198.51.100.7`.»
8. «`empaque` se conectó con `198.51.100.7` un segundo después de preguntar por `clima-valle.example`.»

Entregá:

- un dictamen de cada punto, y con qué renglón o dato: **se sostiene** si los registros lo muestran, **está equivocado** si un registro lo contradice, o si tendría que figurar en una tabla completa y no figura, y **falta evidencia** si ninguno lo muestra ni lo contradice;
- para el punto 4, dos explicaciones más y el dato que las separaría;
- para el punto 5, qué tiene esta serie que no se parece a la ráfaga de la parte 5;
- el punto 1, reescrito para que se sostenga.

**Para retomar:** guardá tu dictamen antes de abrir la solución.

## Salidas guardadas

Son salidas reales de este laboratorio, corrido el 23 de diciembre de 2026 en macOS con Python 3.14.3. `probar.sh` las compara en cada cambio con lo que sale en Ubuntu 24.04. Los datos son siempre los mismos, así que en tu máquina tienen que dar igual.

**Salidas A.** Los tres archivos del día:

```text
$ python3 registros.py mostrar datos/consultas.csv
id   hora UTC      cliente    nombre                   tipo  resultado  respuestas                   ttl
C01  10:42:03.120  10.7.1.21  correo.nube.example      A     NOERROR    198.51.100.20 198.51.100.21  3600
C02  10:53:10.408  10.7.1.34  mapas.rutas.example      A     NOERROR    192.0.2.44                   300
C03  11:05:41.002  10.7.1.22  pedidos.soderia.test     A     NOERROR    10.7.2.20                    600
C04  11:05:41.003  10.7.1.22  pedidos.soderia.test     AAAA  NOERROR    -                            -
C05  11:20:02.317  10.7.1.34  premio-sifones.example   A     NOERROR    203.0.113.80                 300
C06  12:02:30.644  10.7.1.21  catalogo-vidrio.example  A     NOERROR    203.0.113.80                 3600
C07  12:40:15.090  10.7.1.40  premio-sifones.example   A     NOERROR    203.0.113.80                 300
C08  12:41:07.551  10.7.1.40  correo.nube.example      A     NOERROR    198.51.100.20 198.51.100.21  3600
C09  13:15:22.876  10.7.1.22  turnos-camion.example    A     NOERROR    192.0.2.77                   120
C10  14:50:09.233  10.7.1.34  balanza.soderia.test     A     NXDOMAIN   -                            -
C11  16:12:40.700  10.7.1.34  mapas.rutas.example      A     NOERROR    192.0.2.44                   300
C12  17:05:50.015  10.7.1.35  correo.nube.example      A     NOERROR    198.51.100.20 198.51.100.21  3600
C13  18:29:58.460  10.7.1.22  hielo-seco.example       A     NOERROR    198.51.100.90                60
C14  18:30:06.112  10.7.1.21  hielo-seco.example       A     NOERROR    198.51.100.90                60
$ python3 registros.py mostrar datos/prestamos.csv
id  inicio                     fin                        direccion  mac                equipo
P1  2026-11-17T22:10:04-03:00  2026-11-18T22:10:04-03:00  10.7.1.40  00:00:5e:00:53:40  agente
P2  2026-11-18T07:41:20-03:00  2026-11-18T18:06:02-03:00  10.7.1.21  00:00:5e:00:53:21  oficina
P3  2026-11-18T07:52:48-03:00  2026-11-18T12:31:05-03:00  10.7.1.34  00:00:5e:00:53:0a  reparto
P4  2026-11-18T08:03:10-03:00  2026-11-18T18:20:41-03:00  10.7.1.22  00:00:5e:00:53:22  despacho
P5  2026-11-18T09:31:00-03:00  2026-11-18T11:31:00-03:00  10.7.1.51  00:00:5e:00:53:7c  visita
P6  2026-11-18T13:10:12-03:00  2026-11-18T17:40:30-03:00  10.7.1.34  00:00:5e:00:53:1b  tablet-ventas
P7  2026-11-18T14:05:33-03:00  2026-11-18T18:05:33-03:00  10.7.1.35  00:00:5e:00:53:0a  reparto
$ python3 registros.py mostrar datos/flujos.csv
id   inicio UTC    fin UTC       origen             destino            prot  paq  bytes
F01  10:42:04.010  10:42:09.480  10.7.1.21:50122    198.51.100.21:443  tcp   21   4380
F02  10:42:04.052  10:42:09.471  198.51.100.21:443  10.7.1.21:50122    tcp   25   18720
F03  10:53:11.002  10:53:14.770  10.7.1.34:41210    192.0.2.44:443     tcp   16   2950
F04  10:53:11.040  10:53:14.761  192.0.2.44:443     10.7.1.34:41210    tcp   19   15210
F05  11:05:41.200  11:05:43.905  10.7.1.22:49810    10.7.2.20:8443     tcp   12   2210
F06  11:05:41.201  11:05:43.904  10.7.2.20:8443     10.7.1.22:49810    tcp   11   6040
F07  11:20:03.105  11:20:41.330  10.7.1.34:41388    203.0.113.80:443   tcp   18   3912
F08  11:20:03.149  11:20:41.322  203.0.113.80:443   10.7.1.34:41388    tcp   22   21480
F09  11:25:10.640  11:25:12.118  10.7.1.21:50186    198.51.100.20:443  tcp   11   2004
F10  11:25:10.682  11:25:12.110  198.51.100.20:443  10.7.1.21:50186    tcp   10   3377
F11  12:02:31.077  12:02:52.900  10.7.1.21:50390    203.0.113.80:443   tcp   40   6120
F12  12:02:31.120  12:02:52.893  203.0.113.80:443   10.7.1.21:50390    tcp   57   61044
F13  12:33:05.300  12:35:40.018  10.7.1.51:60112    192.0.2.53:853     tcp   26   3480
F14  12:33:05.338  12:35:40.010  192.0.2.53:853     10.7.1.51:60112    tcp   24   7215
F15  12:33:09.410  12:33:30.722  10.7.1.51:60120    203.0.113.80:443   tcp   15   2875
F16  12:33:09.455  12:33:30.715  203.0.113.80:443   10.7.1.51:60120    tcp   17   14902
F17  12:41:08.200  12:41:12.006  10.7.1.40:45502    198.51.100.20:443  tcp   19   3166
F18  12:41:08.243  12:41:12.001  198.51.100.20:443  10.7.1.40:45502    tcp   23   20418
F19  13:15:23.100  13:15:26.130  10.7.1.22:50044    192.0.2.77:443     tcp   3    180
F20  13:40:00.515  13:40:06.283  10.7.1.22:50071    198.51.100.44:443  tcp   14   2540
F21  13:40:00.560  13:40:06.275  198.51.100.44:443  10.7.1.22:50071    tcp   13   9022
F22  16:12:41.330  16:12:47.012  10.7.1.34:52011    192.0.2.44:443     tcp   17   3075
F23  16:12:41.371  16:12:47.003  192.0.2.44:443     10.7.1.34:52011    tcp   20   16100
F24  17:05:51.220  17:05:58.640  10.7.1.35:41920    198.51.100.21:443  tcp   20   4102
F25  17:05:51.263  17:05:58.633  198.51.100.21:443  10.7.1.35:41920    tcp   24   17850
F26  18:29:59.080  18:30:20.415  10.7.1.22:50233    198.51.100.90:443  tcp   22   3950
F27  18:29:59.126  18:30:20.407  198.51.100.90:443  10.7.1.22:50233    tcp   29   30266
```

**Salidas B.** La ronda 3, que se arma con `bash preparar.sh 3`. Hay que cruzar `C104`, `C106`, `C107`, `C108` y `C109`:

```text
$ python3 registros.py mostrar trabajo/ronda/consultas.csv
id    hora UTC      cliente    nombre                     tipo  resultado  respuestas                ttl
C101  12:00:54.596  10.7.1.86  cajones.example            A     NOERROR    192.0.2.78                60
C102  12:17:31.613  10.7.1.39  banco.example              A     NOERROR    198.51.100.207            60
C103  12:19:17.066  10.7.1.86  avisos.example             A     NOERROR    198.51.100.190            3600
C104  13:05:00.829  10.7.1.70  fotos.example              A     NOERROR    192.0.2.131               3600
C105  13:05:30.996  10.7.1.86  fotos.example              A     NOERROR    192.0.2.131               3600
C106  13:37:46.023  10.7.1.80  turnos-viejo.soderia.test  A     NXDOMAIN   -                         -
C107  18:25:57.632  10.7.1.70  gas.example                A     NOERROR    192.0.2.55 203.0.113.149  300
C108  18:29:55.251  10.7.1.80  envases.example            A     NOERROR    192.0.2.56                3600
C109  18:49:21.760  10.7.1.39  banco.example              A     NOERROR    198.51.100.207            300
$ python3 registros.py mostrar trabajo/ronda/prestamos.csv
id    inicio                     fin                        direccion  mac                equipo
P101  2026-11-19T07:41:50-03:00  2026-11-19T11:38:42-03:00  10.7.1.70  00:00:5e:00:53:88  deposito
P102  2026-11-19T07:43:03-03:00  2026-11-19T11:45:06-03:00  10.7.1.49  00:00:5e:00:53:41  taller
P103  2026-11-19T07:49:33-03:00  2026-11-19T17:55:36-03:00  10.7.1.86  00:00:5e:00:53:9a  archivo
P104  2026-11-19T07:51:41-03:00  2026-11-19T11:50:12-03:00  10.7.1.80  00:00:5e:00:53:f8  camion
P105  2026-11-19T08:08:02-03:00  2026-11-19T11:52:26-03:00  10.7.1.39  00:00:5e:00:53:9d  laboratorio
P106  2026-11-19T12:45:23-03:00  2026-11-19T17:32:06-03:00  10.7.1.80  00:00:5e:00:53:e6  tablet-2
P107  2026-11-19T12:54:19-03:00  2026-11-19T17:34:24-03:00  10.7.1.39  00:00:5e:00:53:4b  notebook-3
P108  2026-11-19T13:02:29-03:00  2026-11-19T17:42:27-03:00  10.7.1.70  00:00:5e:00:53:52  lavado
P109  2026-11-19T13:09:24-03:00  2026-11-19T17:54:16-03:00  10.7.1.49  00:00:5e:00:53:c7  caja
$ python3 registros.py mostrar trabajo/ronda/flujos.csv
id    inicio UTC    fin UTC       origen              destino             prot  paq  bytes
F101  12:00:57.479  12:01:36.085  10.7.1.86:33464     192.0.2.78:443      tcp   28   6608
F102  12:00:57.518  12:01:36.077  192.0.2.78:443      10.7.1.86:33464     tcp   32   26464
F103  12:17:32.684  12:17:50.462  10.7.1.39:58602     198.51.100.207:443  tcp   49   9800
F104  12:17:32.705  12:17:50.454  198.51.100.207:443  10.7.1.39:58602     tcp   53   46905
F105  12:19:18.330  12:19:46.143  10.7.1.86:44332     198.51.100.190:443  tcp   34   6494
F106  12:19:18.397  12:19:46.135  198.51.100.190:443  10.7.1.86:44332     tcp   38   38038
F107  13:05:33.650  13:05:54.917  10.7.1.86:59359     192.0.2.131:443     tcp   39   7020
F108  13:05:33.729  13:05:54.909  192.0.2.131:443     10.7.1.86:59359     tcp   43   34744
F109  18:25:58.142  18:26:36.571  10.7.1.70:44570     203.0.113.149:443   tcp   36   7776
F110  18:25:58.191  18:26:36.563  203.0.113.149:443   10.7.1.70:44570     tcp   40   41280
F111  18:29:55.851  18:29:59.044  10.7.1.80:50317     192.0.2.56:443      tcp   24   5376
F112  18:29:55.889  18:29:59.036  192.0.2.56:443      10.7.1.80:50317     tcp   28   21532
```

**Salidas C.** Los primeros cuatro renglones de cada serie y su resumen:

```text
$ python3 registros.py mostrar datos/rafaga.csv | head -5
id   hora UTC      cliente    nombre                  tipo  resultado  respuestas  ttl
R01  17:12:05.218  10.7.1.34  tliefvakqotc.example    A     NXDOMAIN   -           -
R02  17:12:07.152  10.7.1.34  wbxmfwoxnffhb.example   A     NXDOMAIN   -           -
R03  17:12:08.596  10.7.1.34  scywmzxdjgvhx.example   A     NXDOMAIN   -           -
R04  17:12:11.541  10.7.1.34  yigmikzbg.example       A     NXDOMAIN   -           -
$ python3 registros.py resumir datos/rafaga.csv
consultas          36, de 17:12:05 a 17:13:29 UTC
clientes           10.7.1.34
nombres distintos  36, en 36 dominios
etiqueta más larga de 9 a 14 caracteres
NXDOMAIN           36
$ python3 registros.py mostrar datos/largos.csv | head -5
id   hora UTC      cliente    nombre                                                   tipo  resultado  respuestas  ttl
L01  15:02:11.640  10.7.1.40  6270a124a53ccc4bb86ac5550908fd2894ef75a4.fichas.example  A     NXDOMAIN   -           -
L02  15:02:25.121  10.7.1.40  b18b053e4a64d66d01bfb1bced6352b87f50a750.fichas.example  A     NXDOMAIN   -           -
L03  15:02:31.686  10.7.1.40  6a94a9c12c7ee1a546c4c1c49df53f88bb061e93.fichas.example  A     NXDOMAIN   -           -
L04  15:02:39.748  10.7.1.40  06e3899705d8bba504621608ebb23dd5174db6bd.fichas.example  A     NXDOMAIN   -           -
$ python3 registros.py resumir datos/largos.csv
consultas          24, de 15:02:11 a 15:06:32 UTC
clientes           10.7.1.40
nombres distintos  24, en 1 dominio
etiqueta más larga de 40 a 40 caracteres
NXDOMAIN           22
NOERROR            2
```
