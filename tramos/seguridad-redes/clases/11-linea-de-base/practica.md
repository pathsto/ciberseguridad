# Catorce días, un día quince y tres trampas

La práctica suma 170 minutos en seis partes. Podés cortar al terminar cualquiera: la nota «Para retomar» dice qué guardar. Si la hacés en dos sesiones, el mejor corte es al final de la parte 3.

**Ayuda permitida: documentación** en las partes 1 a 5: los textos de la clase, el README del laboratorio, la documentación de Python y las páginas enlazadas. Sirve para buscar cómo se usa algo, no para que te den el resultado. En la parte 6, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

**Elegí una vía** y anotala:

- **Con Linux o macOS:** necesitás Bash y Python 3.9 o posterior. No se instala nada más. En Windows sirve una máquina virtual con Linux o WSL, el Linux que se instala dentro de Windows.
- **Sin eso:** hacés el mismo trabajo en papel o en una planilla de cálculo y usás las salidas guardadas del final. Junto a cada resultado anotá «leído», no «ejecutado».

Todos los datos son inventados. Los programas leen archivos: ninguno captura tráfico ni mira tu red, y nada usa la red después de bajar el laboratorio.

**Si algo falla, no sigas con el paso siguiente.** Anotá el comando y el mensaje, y mirá «Si algo falla» en el README.

## El caso

**Caso ficticio.** Un taller fabrica cajas de música. Está tres horas detrás de UTC y abre todos los días; la oficina trabaja de lunes a viernes. Un sensor en el router anota los flujos que salen de cinco equipos:

| Equipo | Dirección | Qué hace |
| --- | --- | --- |
| `mostrador` | 10.9.1.11 | Carga pedidos y cobra |
| `oficina` | 10.9.1.12 | Correo y documentos |
| `grabadora` | 10.9.1.21 | Guarda las tandas de melodías que se graban en los cilindros |
| `secado` | 10.9.1.31 | Mide temperatura y humedad donde se seca el barniz |
| `agente` | 10.9.1.40 | Ahí trabaja un agente de IA que resume pedidos |

Los servidores son `pedidos` (10.9.2.10), `archivo` (10.9.2.20), `copias` (10.9.2.30) y el de nombres, o DNS (10.9.2.53). Las direcciones que empiezan con `203.0.113` y `198.51.100` son de internet, de rangos reservados para ejemplos.

La historia va del martes 17 al lunes 30 de noviembre de 2026. El día 15 es el martes 1 de diciembre. Los archivos traen solo la ida, lo que mandó cada equipo, y los días se cortan a la medianoche UTC.

## 1. La guía y la tabla de un equipo (20 min)

1. Conseguí el laboratorio, si no lo tenés: `git clone --depth 1 https://github.com/pathsto/ciberseguridad`. Sin `git`, en esa misma página, **Code** y **Download ZIP**. Si bajaste el ZIP, la primera carpeta se llama `ciberseguridad-main`. Después:

   ```sh
   cd ciberseguridad/tramos/seguridad-redes/labs/11-linea-de-base
   python3 --version
   bash preparar.sh
   ls trabajo
   ```

   `python3 --version` tiene que mostrar 3.9 o un número mayor. `preparar.sh` crea `trabajo/`, donde vas a escribir. No abras todavía la carpeta `registros/`: es para la parte 4.
2. Leé en inglés, en la [guía SP 800-94 del NIST](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-94.pdf), el §2.3.2, «Anomaly-Based Detection», páginas 2-4 y 2-5. Contestá con tus palabras y copiá la frase corta en la que te apoyás:
   - ¿Qué ventaja le reconoce a comparar con lo habitual?
   - ¿Qué dos cosas pueden salir mal **mientras se arma** el perfil?
   - ¿Por qué un perfil fijo termina siendo inexacto, y qué riesgo tiene uno que se ajusta solo?
3. Mirá la tabla de `oficina`. `dias` junta los flujos de un equipo en un renglón por día:

   ```sh
   python3 linea.py dias datos/historia.csv oficina
   ```

   Las horas seguidas van con guion: `12-20` son las 12, las 13 y así hasta las 20. Dicen a qué hora **empezó** algún flujo.
4. **La predicción.** Sin ordenar nada, ¿cuánto creés que da la mediana de los bytes? ¿Y el promedio, más arriba o más abajo? ¿Qué días lo mueven?

Sin Linux ni macOS: **salidas A**.

**Para retomar:** guardá tus respuestas y la predicción.

## 2. La línea de base, a mano (40 min)

Acá no uses todavía `linea.py linea` ni `comparar`.

1. Para `oficina`, ordená los catorce valores de bytes de menor a mayor. La mediana es el promedio del séptimo y el octavo. Anotá también el mínimo y el máximo.
2. Hacé lo mismo con la columna `destinos`.
3. Anotá las horas habituales: las que aparecen en la mitad de los días o más. Con catorce días, son 7.
4. Repetí los tres pasos con `grabadora`:

   ```sh
   python3 linea.py dias datos/historia.csv grabadora
   ```

5. Escribí los seis renglones en `trabajo/respuestas.txt`, con un editor de texto. En bytes y destinos van la mediana, el mínimo y el máximo, en ese orden.
6. Antes de comprobar, anotá en qué número confiás menos. Después:

   ```sh
   bash check.sh mano
   ```

   Dice qué renglón y qué número revisar, no la respuesta.

Sin Linux ni macOS: **salidas A**. Compará con las salidas B recién cuando termines los dos equipos.

**Para retomar:** guardá `respuestas.txt` y qué corregiste.

## 3. La misma cuenta con Python, y el día 15 (25 min)

1. `statistics` es un módulo que ya viene con Python. Abrí el intérprete con `python3` y escribí, con los catorce valores de bytes de `oficina` en lugar de los puntos:

   ```python
   import statistics
   valores = [2889294, 2445118, ...]
   len(valores)
   statistics.median(valores)
   statistics.mean(valores)
   min(valores), max(valores)
   exit()
   ```

   `len` cuenta los valores: tiene que dar 14. `median` es la mediana y `mean`, el promedio. ¿Coinciden con tu cuenta y con tu predicción?
2. `linea.py` usa las mismas funciones para los cuatro equipos que tienen historia. Abrilo y leé `linea_de_base`. ¿Qué renglón decide que una hora es habitual? Después:

   ```sh
   python3 linea.py linea datos/historia.csv
   ```

3. El mínimo de bytes de `oficina` sale de un sábado o un domingo. **Predecí** qué números cambian si dejás solo los días de lunes a viernes, y comprobalo:

   ```sh
   python3 linea.py linea datos/historia.csv --habiles
   ```

   Si un martes `oficina` mandara un millón de bytes, ¿qué diría cada línea? ¿Cuál usarías para comparar un martes?
4. **Predecí** qué equipos van a quedar fuera el día 15 y en qué medida. Después:

   ```sh
   python3 linea.py comparar datos/historia.csv datos/dia-15.csv
   ```

   `faltan` nombra las horas que aparecían los catorce días y hoy no.

Sin Linux ni macOS: hacé la cuenta del punto 1 en una planilla de cálculo, que tiene funciones de mediana y promedio, y seguí con las **salidas B**.

**Para retomar:** guardá qué equipos quedaron fuera, dentro o sin línea. Este es un buen lugar para cortar.

## 4. De un desvío a una pregunta (40 min)

1. **Sin abrir `registros/`**, escribí las tres cosas para cada desvío de `grabadora`, `oficina` y `secado`: qué cambió, qué explicación habitual hay que descartar y qué registro lo haría. Ayudate con esta vista, que muestra a qué direcciones y puertos mandó algo un equipo:

   ```sh
   python3 linea.py destinos datos/dia-15.csv grabadora
   python3 linea.py destinos datos/dia-15.csv oficina
   ```

2. Ahora abrí los cuatro archivos de `registros/`: `tareas.txt`, `copias.log`, `actualizaciones.txt` y `destinos.txt`. Para cada desvío, decidí si queda **explicado**, **no deseado** o **abierto**, y copiá la línea en la que te apoyás. Fijate que la explicación cubra **todo** lo que cambió. Que un destino falte en `destinos.txt` es motivo para averiguar. Para llamarlo no deseado hace falta, además, un registro que muestre que no tenía que pasar.
3. **`agente`** no tiene línea. ¿Con qué lo podés comparar hoy? Hacelo:

   ```sh
   python3 linea.py destinos datos/dia-15.csv agente
   ```

4. **Lo que nadie marcó.** Compará los destinos de los catorce días de `mostrador` con `destinos.txt`:

   ```sh
   python3 linea.py destinos datos/historia.csv mostrador
   ```

   ¿Hay algo que no tendría que estar? ¿Por qué la comparación del día 15 no lo mostró?
5. **Nombrá las tres trampas** de estos datos, una por renglón: qué equipo, qué parecía y qué era. Una es algo previsto que parece un problema; otra, un problema que parece normal; la tercera no se puede medir contra nada.
6. **El arreglo.** Escribí:
   - cuándo volverías a calcular la línea de cada equipo y con qué días, y si sumarías el día 15;
   - quién decide que cada destino de `mostrador` está bien, y qué tendría que quedar escrito;
   - cómo harías para que la copia del mes que viene no sorprenda a nadie, sin dejar de mirar a `grabadora`.

Sin Linux ni macOS: **salidas C** para los puntos 1, 3 y 4, y **salidas D**, que son los registros, para el punto 2.

**Para retomar:** guardá las tres columnas de cada desvío, cómo quedó cada uno y las tres trampas.

## 5. Una ronda nueva (15 min)

`trabajo/` trae otros cuatro equipos, de la A a la D, con sus catorce días y su día 15. Los números cambian en cada ronda.

1. Mirá cada uno. Por ejemplo, para el A:

   ```sh
   python3 linea.py dias trabajo/historia.csv A
   python3 linea.py dias trabajo/dia-15.csv A
   ```

   Si el primer comando dice que A no aparece, eso también es un dato.
2. En `trabajo/respuestas.txt`, al lado de la letra, escribí **todo** lo que quedó fuera: `bytes`, `destinos`, `horas`. Si no quedó nada fuera va `dentro`, y si no hay con qué comparar, `sin-historia`. Acá alcanza con el mínimo, el máximo y las horas: no hace falta la mediana.
3. Anotá cuál te da más dudas y corré `bash check.sh ronda`. Si algo no coincide, volvé a mirar esa letra antes de usar `linea.py comparar trabajo/historia.csv trabajo/dia-15.csv`.

Sin Linux ni macOS: **salidas E**, que traen la ronda 5.

**Para retomar:** guardá tus respuestas y el número de ronda, que está en `trabajo/numero.txt`.

## 6. La fábrica de paraguas (30 min)

Las dos vías hacen esta parte igual, en papel y **sin ayuda**. Caso ficticio. Las tablas se escribieron para la clase; no son la salida de un programa.

El sensor está en el router y ve solo lo que pasa de una subred a otra o a internet. Las horas van en UTC. La historia es del 3 al 16 de noviembre; el día 15 es el 17. Los bytes están en MB. Las horas de `corte`, `ventas` y `camara` fueron las de siempre.

**A.** La línea y el día 15:

| Equipo | Medida | Mediana | Mínimo | Máximo | 17 de noviembre |
| --- | --- | --- | --- | --- | --- |
| `corte` | bytes | 120 | 96 | 1.400 | 1.150 |
| `corte` | destinos | 3 | 3 | 3 | 3 |
| `ventas` | bytes | 35 | 28 | 44 | 46 |
| `ventas` | destinos | 6 | 5 | 8 | 7 |
| `deposito` | bytes | 12 | 10 | 14 | ningún flujo |
| `camara` | bytes | 8 | 8 | 9 | 8 |
| `camara` | destinos | 2 | 2 | 2 | 2 |
| `corte-2` | bytes | sin historia | | | 300 |
| `corte-2` | destinos | sin historia | | | 5 |

**B.** Lo que dicen otros registros:

- Tareas: el 9 de noviembre `corte` mandó, por única vez, el catálogo completo a la imprenta: 1.280 MB. Para el 17 no hay nada anotado.
- Cambios: el 16 de noviembre a las 22:00, `deposito` pasó a la misma subred que el servidor de existencias.
- Servidor de existencias: el 17 recibió de `deposito` las cargas de las 13:00 y las 16:00, completas.
- Destinos que necesita cada equipo: `camara`, uno solo, el grabador de video (10.4.2.9). `corte-2`, tres.
- Los dos destinos de `camara`, en los catorce días y el 17, son 10.4.2.9 y 192.0.2.50, que es de internet.
- `corte-2` se instaló el 17.

Este es el informe que te pasan:

1. «`corte` quedó dentro del rango: no hay nada que averiguar.»
2. «`ventas` mandó más que en cualquiera de los catorce días.»
3. «A `ventas` le pasa algo malo.»
4. «`deposito` dejó de trabajar el 17.»
5. «En bytes, destinos y horas, `camara` hizo lo mismo que siempre.»
6. «Los dos destinos de `camara` son necesarios: están desde el primer día.»
7. «`corte-2` habló con más destinos que los que necesita.»

Entregá:

- un dictamen de cada punto: se sostiene, está equivocado o falta evidencia para decidir, y con qué dato;
- las tres cosas (qué cambió, qué hay que descartar, qué registro lo hace) para `corte`;
- qué harías con la línea de `deposito` y por qué recalcularla no alcanza;
- el orden en que averiguarías lo que queda abierto, con el motivo del primero.

**Para retomar:** guardá tu dictamen antes de abrir la solución.

## Salidas guardadas

Son salidas reales de este laboratorio, corrido por su `probar.sh` en Ubuntu 24.04, con Python 3.12.3. Los datos de las partes 1 a 4 son siempre los mismos, así que en tu máquina tienen que dar igual.

**Salidas A.** `linea.py dias datos/historia.csv oficina`:

```text
fecha       día       bytes  destinos  horas UTC
2026-11-17  mar     2889294         4  12-20
2026-11-18  mié     2445118         5  12-20
2026-11-19  jue     2755944         4  12-20
2026-11-20  vie     2708106         4  12-20
2026-11-21  sáb        7210         1  12
2026-11-22  dom        7172         1  12
2026-11-23  lun     2405500         4  12-20
2026-11-24  mar     2573428         4  12-20
2026-11-25  mié     2334938         5  12-20
2026-11-26  jue     2655062         4  12-20
2026-11-27  vie     2914946         4  12-20
2026-11-28  sáb        7256         1  12
2026-11-29  dom       10766         1  12
2026-11-30  lun     2416694         4  12-20
```

`linea.py dias datos/historia.csv grabadora`:

```text
fecha       día       bytes  destinos  horas UTC
2026-11-17  mar   209192040         2  13-20
2026-11-18  mié   201288270         2  13-20
2026-11-19  jue   220360744         2  13-20
2026-11-20  vie   206459018         2  13-20
2026-11-21  sáb   204829256         2  13-20
2026-11-22  dom   205908490         2  13-20
2026-11-23  lun   209182052         2  13-20
2026-11-24  mar   223487264         2  13-20
2026-11-25  mié   193133726         2  13-20
2026-11-26  jue   208323014         2  13-20
2026-11-27  vie   194286760         2  13-20
2026-11-28  sáb   214151488         2  13-20
2026-11-29  dom   194500716         2  13-20
2026-11-30  lun   199326436         2  13-20
```

**Salidas B.** `linea.py linea datos/historia.csv`:

```text
equipo     medida    días     mediana      mínimo      máximo
mostrador  bytes       14      559081      490640      640992
mostrador  destinos    14           4           4           5
mostrador  horas       14  06 12-21
oficina    bytes       14     2430906        7172     2914946
oficina    destinos    14           4           1           5
oficina    horas       14  12-20
grabadora  bytes       14   206183754   193133726   223487264
grabadora  destinos    14           2           2           2
grabadora  horas       14  13-20
secado     bytes       14        8505        8050        8680
secado     destinos    14           1           1           1
secado     horas       14  00 03 06 09 12 15 18 21
```

`linea.py linea datos/historia.csv --habiles`:

```text
equipo     medida    días     mediana      mínimo      máximo
mostrador  bytes       10      558500      490640      640992
mostrador  destinos    10           4           4           5
mostrador  horas       10  06 12-21
oficina    bytes       10     2614245     2334938     2914946
oficina    destinos    10           4           4           5
oficina    horas       10  12-20
grabadora  bytes       10   207391016   193133726   223487264
grabadora  destinos    10           2           2           2
grabadora  horas       10  13-20
secado     bytes       10        8540        8050        8680
secado     destinos    10           1           1           1
secado     horas       10  00 03 06 09 12 15 18 21
```

`linea.py comparar datos/historia.csv datos/dia-15.csv`:

```text
mostrador
  bytes         542086  dentro         mediana 559081, rango 490640 a 640992
  destinos           4  dentro         mediana 4, rango 4 a 5
  horas     dentro
oficina
  bytes        2670632  dentro         mediana 2430906, rango 7172 a 2914946
  destinos          16  FUERA, arriba  mediana 4, rango 1 a 5
  horas     dentro
grabadora
  bytes     6428759884  FUERA, arriba  mediana 206183754, rango 193133726 a 223487264
  destinos           3  FUERA, arriba  mediana 2, rango 2 a 2
  horas     FUERA, nuevas: 05
secado
  bytes           6580  FUERA, abajo   mediana 8505, rango 8050 a 8680
  destinos           1  dentro         mediana 1, rango 1 a 1
  horas     dentro; faltan: 15 18
agente
  sin historia: no hay con qué comparar. Mandó 4834448 bytes a 4 destinos, horas 11-19
```

**Salidas C.** `linea.py destinos datos/dia-15.csv grabadora`:

```text
destino                  prot  días  flujos       bytes  horas UTC
10.9.2.20:445            tcp      1       8   214251214  13-20
10.9.2.30:445            tcp      1       1  6214508320  05
10.9.2.53:53             udp      1       1         350  13
```

`linea.py destinos datos/dia-15.csv oficina`:

```text
destino                  prot  días  flujos       bytes  horas UTC
10.9.2.10:443            tcp      1       3      832482  13 16 19
10.9.2.20:445            tcp      1       3      831338  14 17 20
10.9.2.53:53             udp      1       1         980  12
203.0.113.140:443        tcp      1       1        1802  14
203.0.113.147:443        tcp      1       1        2382  14
203.0.113.154:443        tcp      1       1        1662  14
203.0.113.161:443        tcp      1       1        2218  14
203.0.113.168:443        tcp      1       1        2402  14
203.0.113.175:443        tcp      1       1        1884  14
203.0.113.182:443        tcp      1       1        2226  14
203.0.113.189:443        tcp      1       1        2202  14
203.0.113.196:443        tcp      1       1        2508  14
203.0.113.203:443        tcp      1       1        1662  14
203.0.113.210:443        tcp      1       1        1832  14
203.0.113.217:443        tcp      1       1        2314  14
203.0.113.25:443         tcp      1       3      980738  12 15 18
```

`linea.py destinos datos/dia-15.csv agente`:

```text
destino                  prot  días  flujos       bytes  horas UTC
10.9.2.10:443            tcp      1       3       91130  12 15 18
10.9.2.30:445            tcp      1       1        1240  13
10.9.2.53:53             udp      1       1         980  11
203.0.113.80:443         tcp      1       9     4741098  11-19
```

`linea.py destinos datos/historia.csv mostrador`:

```text
destino                  prot  días  flujos       bytes  horas UTC
10.9.2.10:443            tcp     14     140     6536024  12-21
10.9.2.53:53             udp     14      14        7980  12
198.51.100.77:443        tcp     14      14      580906  06
203.0.113.20:443         tcp     14      54      481806  13-21
10.9.2.20:445            tcp      3       3      253920  17
```

**Salidas D.** Los archivos de `registros/`. Abrilos recién en el punto 2 de la parte 4.

`tareas.txt`:

```text
# Tareas programadas del taller. Horas UTC. Datos inventados.
cuándo                               | equipo    | tarea                                                     | responde
todos los días, 13:00 a 21:00        | grabadora | guarda cada tanda en archivo (10.9.2.20:445)              | Irma
día 1 de cada mes, 05:00             | grabadora | copia completa en copias (10.9.2.30:445)                  | Irma
todos los días, cada 3 horas         | secado    | manda temperatura y humedad a archivo (10.9.2.20:9125)    | Tadeo
martes 1 de diciembre, 14:00 a 20:00 | secado    | apagado para cambiar el filtro                            | Tadeo
miércoles, 18:00                     | oficina   | actualiza los programas desde 203.0.113.60:443            | Nadia
```

`copias.log`:

```text
# Lo escribe el servidor de copias. Horas UTC. Datos inventados. «bytes» cuenta los archivos, no los paquetes.
2026-11-01T05:00:21Z inicio  origen=10.9.1.21 tipo=completa
2026-11-01T05:38:52Z fin     origen=10.9.1.21 tipo=completa bytes=5810226114 estado=bien
2026-12-01T05:00:47Z inicio  origen=10.9.1.21 tipo=completa
2026-12-01T05:40:41Z fin     origen=10.9.1.21 tipo=completa bytes=5978204160 estado=bien
2026-12-01T13:05:53Z rechazo origen=10.9.1.40 motivo=sin-permiso
```

`actualizaciones.txt`:

```text
# Lo escribe cada equipo al actualizar sus programas. Horas UTC. Datos inventados.
2026-11-18T18:02 oficina desde=203.0.113.60 instaladas=3
2026-11-25T18:02 oficina desde=203.0.113.60 instaladas=1
```

`destinos.txt`:

```text
# Qué necesita alcanzar cada equipo para trabajar. Lo mantiene quien responde por el equipo. Datos inventados.
equipo    | destino            | para qué                                  | responde
mostrador | 10.9.2.53:53       | consultar nombres                         | Nadia
mostrador | 10.9.2.10:443      | cargar pedidos                            | Nadia
mostrador | 203.0.113.20:443   | cobrar con tarjeta                        | Nadia
mostrador | 10.9.2.20:445      | mirar fotos de cajas terminadas           | Nadia
oficina   | 10.9.2.53:53       | consultar nombres                         | Nadia
oficina   | 10.9.2.10:443      | ver pedidos                               | Nadia
oficina   | 10.9.2.20:445      | guardar documentos                        | Nadia
oficina   | 203.0.113.25:443   | correo                                    | Nadia
oficina   | 203.0.113.60:443   | actualizar programas                      | Nadia
grabadora | 10.9.2.53:53       | consultar nombres                         | Irma
grabadora | 10.9.2.20:445      | guardar las tandas                        | Irma
grabadora | 10.9.2.30:445      | copia completa de cada mes                | Irma
secado    | 10.9.2.20:9125     | mandar temperatura y humedad              | Tadeo
agente    | 10.9.2.53:53       | consultar nombres (alta: 1 de diciembre)  | Irma
agente    | 10.9.2.10:443      | leer pedidos (alta: 1 de diciembre)       | Irma
agente    | 203.0.113.80:443   | usar el modelo (alta: 1 de diciembre)     | Irma

# Dados de baja: ya no tienen que verse
mostrador | 198.51.100.77:443  | ayuda remota del proveedor anterior; el contrato terminó el 31 de agosto y falta quitar el programa | Nadia
```

**Salidas E.** La ronda 5. En cada tabla, el último renglón es el día 15, que en el laboratorio está en el otro archivo. Para A, `trabajo/historia.csv` no tiene ningún renglón.

A:

```text
fecha       día       bytes  destinos  horas UTC
2026-12-01  mar     7986430         6  13-17
```

B:

```text
fecha       día       bytes  destinos  horas UTC
2026-11-17  mar     7758084         3  01 13-18
2026-11-18  mié     8127648         4  01 13-18
2026-11-19  jue     8053524         4  01 13-18 22
2026-11-20  vie     7684422         4  01 13-18
2026-11-21  sáb     8127410         4  01 13-18
2026-11-22  dom     8201708         3  01 13-18
2026-11-23  lun     7832380         3  01 13-18 22
2026-11-24  mar     8423076         3  01 13-18
2026-11-25  mié     7462314         4  01 13-18
2026-11-26  jue     8127880         3  01 13-18
2026-11-27  vie     7314970         4  01 13-18
2026-11-28  sáb     7906064         4  01 13-18 22
2026-11-29  dom     6650094         3  01 13-18
2026-11-30  lun     7610480         3  01 13-18
2026-12-01  mar     3325046         4  01 07 13-18
```

C:

```text
fecha       día       bytes  destinos  horas UTC
2026-11-17  mar    42948176         5  05 09-12
2026-11-18  mié    53217504         6  05 09-12
2026-11-19  jue    42014144         5  05 09-12 22
2026-11-20  vie    43414864         6  05 09-12
2026-11-21  sáb    44815340         5  05 09-12
2026-11-22  dom    41547394         6  05 09-12
2026-11-23  lun    53684862         6  05 09-12 22
2026-11-24  mar    40613428         6  05 09-12
2026-11-25  mié    48549580         5  05 09-12
2026-11-26  jue    44815102         6  05 09-12
2026-11-27  vie    48083234         5  05 09-12
2026-11-28  sáb    42947896         5  05 09-12 22
2026-11-29  dom    43414696         5  05 09-12
2026-11-30  lun    49949846         5  05 09-12
2026-12-01  mar    45515704         6  05 09-12
```

D:

```text
fecha       día       bytes  destinos  horas UTC
2026-11-17  mar    83994322         4  09-13
2026-11-18  mié    66724394         4  09-13
2026-11-19  jue    87134572         4  09-13
2026-11-20  vie    83994516         3  09-13
2026-11-21  sáb    88704316         3  09-13
2026-11-22  dom    75359498         3  09-13
2026-11-23  lun    73004098         4  09-13
2026-11-24  mar    73004436         3  09-13
2026-11-25  mié    69079184         3  09-13
2026-11-26  jue    72219374         3  09-13
2026-11-27  vie    89489250         3  09-13
2026-11-28  sáb    86349496         3  09-13
2026-11-29  dom    80854228         4  09-13
2026-11-30  lun    76144284         4  09-13
2026-12-01  mar   304263450        10  09-13
```
