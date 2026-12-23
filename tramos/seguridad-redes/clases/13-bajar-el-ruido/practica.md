# Una regla ruidosa y cuatro maneras de callarla

La práctica suma 190 minutos en seis partes. Podés cortar al terminar cualquiera: la nota «Para retomar» dice qué guardar. Si la hacés en dos sesiones, el mejor corte es al final de la parte 3.

**Ayuda permitida: documentación** en las partes 1 a 5: los textos de la clase, el README del laboratorio, los manuales y las páginas enlazadas. Sirve para buscar cómo se usa algo, no para que te den el resultado. En la parte 6, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

**Elegí una vía** y anotala:

- **Con Linux o macOS:** necesitás Bash y Python 3.9 o posterior. No se instala nada más. En Windows sirve una máquina virtual con Linux o WSL, el Linux que se instala dentro de Windows.
- **Sin eso:** hacés el mismo trabajo en papel o en una planilla y usás las salidas guardadas del final. Junto a cada resultado anotá «leído», no «ejecutado».

Todos los datos son inventados. Los programas leen archivos: ninguno captura tráfico ni mira tu red, y nada usa la red después de bajar el laboratorio. Suricata no hace falta.

**Si algo falla, no sigas con el paso siguiente.** Anotá el comando y el mensaje, y mirá «Si algo falla» en el README.

## 1. La guía y la cuenta (35 min)

1. Conseguí el laboratorio, si no lo tenés: `git clone --depth 1 https://github.com/pathsto/ciberseguridad`. Sin `git`, en esa misma página, **Code** y **Download ZIP**. Si bajaste el ZIP, la primera carpeta se llama `ciberseguridad-main`. Después:

   ```sh
   cd ciberseguridad/tramos/seguridad-redes/labs/13-bajar-el-ruido
   python3 --version
   bash preparar.sh
   ls trabajo
   ```

   `python3 --version` tiene que mostrar 3.9 o un número mayor. `preparar.sh` crea `trabajo/`, donde vas a escribir.
2. Leé en inglés el §3.2.3, «Detection Capabilities», de la [guía SP 800-94 del NIST](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-94.pdf). Son menos de dos páginas. Contestá con tus palabras y copiá la frase corta en la que te apoyás:
   - De las cuatro capacidades que nombra, ¿con cuál se hace cada cambio de esta clase: más precisa, un aviso por hora, exceptuar un equipo y apagarla?
   - ¿Qué dos cosas distintas puede querer decir «apagar una alerta»? Está en la nota al pie.
   - ¿Qué pide revisar cada tanto, y por qué?
3. Rehacé la cuenta de la lectura: 10.000 conexiones, 10 problemas, la regla detecta 9 y avisa en el 1 % de las otras. Después cambiá **una cosa por vez** y calculá cuántos avisos hay y qué parte sirve:
   - a) la regla detecta los 10 problemas, y sigue avisando en el 1 % del resto;
   - b) detecta 9, y avisa en el 0,1 % del resto;
   - c) detecta 9 de cada 10, avisa en el 1 % del resto, pero hay 100 problemas.
4. **Antes de calcular**, anotá cuál de las tres creés que mejora más la cola. Después compará. ¿Cuál de las tres no se consigue tocando la regla?

**Para retomar:** guardá tus respuestas y las tres cuentas.

## 2. Leer la cola (25 min)

**Caso ficticio.** Una fábrica de caleidoscopios tiene un servidor interno, `pedidos`. Una parte de su página, la que empieza con `/admin/`, sirve para administrarlo: usuarios, permisos y precios. La regla 1000013, «Pedido a la administración», avisa cada vez que un pedido HTTP sin cifrar a ese servidor lleva el texto `admin` en cualquier lugar de la ruta. La ruta es lo que va después del nombre del servidor: en `http://pedidos/admin/precios`, es `/admin/precios`.

1. Mirá los avisos de la semana del 9 al 13 de noviembre de 2026, uno por renglón:

   ```sh
   python3 contar.py ver datos/semana-1.csv
   ```

   Ya están etiquetados: alguien los revisó uno por uno. Si la columna `caso` dice `P1`, ese aviso habla del problema P1. Si tiene un guion, no habla de ningún problema.
2. Leé quién puede pedir qué, y la lista de problemas de esa semana:

   ```sh
   cat datos/permitido.txt
   cat datos/semana-1-problemas.csv
   ```

   ¿Qué problema no tiene ningún aviso? ¿Cómo se supo?
3. Contá los tres números **antes** de tocar nada: útiles, inútiles y casos perdidos.
4. Hacé una tabla con los avisos inútiles, agrupados por equipo y ruta. Para cada grupo contestá: ¿pasó lo que dice el aviso? Si pasó, ¿estaba permitido? Escribí al lado **se equivocó** o **permitido**, y cuántos avisos son.
5. Mirá el 28 y el 35: el mismo equipo y la misma ruta. ¿Por qué uno es un problema y el otro no?

Sin Linux ni macOS: **salidas A**.

**Para retomar:** guardá los tres números y la tabla.

## 3. Cuatro cambios (40 min)

En `cambios/` hay cuatro archivos, de un renglón cada uno:

| Archivo | Qué dice | Qué hace |
| --- | --- | --- |
| `a-precisa.txt` | `cambio: ruta empieza /admin/` | Avisa solo si la ruta empieza así |
| `b-limite.txt` | `cambio: limite 1 cada 60` | Después de un aviso, calla a ese equipo durante 60 minutos. A los 60 justos ya puede avisar |
| `c-excepto.txt` | `cambio: excepto respaldos` | No avisa de nada que haga `respaldos` |
| `d-apagar.txt` | `cambio: apagar` | No avisa nunca |

Cada uno se aplica solo, sobre los 44 avisos.

1. **Predecí** cuál quita más ruido y cuál pierde más casos, sin contar la de apagar.
2. Con la lista de la parte 2, calculá **a mano** los tres números de cada cambio. En `b`, los 60 minutos corren desde el último aviso que **salió** de ese equipo.
3. Comprobalo:

   ```sh
   python3 contar.py aplicar cambios/a-precisa.txt datos/semana-1.csv
   python3 contar.py aplicar cambios/b-limite.txt datos/semana-1.csv
   python3 contar.py aplicar cambios/c-excepto.txt datos/semana-1.csv
   python3 contar.py aplicar cambios/d-apagar.txt datos/semana-1.csv
   ```

   Da los tres números, dice qué casos quedaron perdidos y qué avisos útiles se callaron.
4. El límite calla cuatro avisos útiles y pierde un solo caso más. ¿Cuál, y qué aviso anterior lo tapó?
5. ¿Qué caso pierde `a-precisa`, y qué dice eso sobre «más precisa»?
6. De los avisos inútiles que quitan `a` y `c`, ¿cuáles eran errores de la regla y cuáles permitidos? ¿Se pisan?
7. ¿Por qué P5 sigue perdido en los cuatro?

Sin Linux ni macOS: **salidas B**, después de contar a mano.

**Para retomar:** guardá la tabla con los tres números de cada cambio. Este es un buen lugar para cortar.

## 4. Una ronda nueva (25 min)

`trabajo/ronda.csv` tiene los avisos de otro día en la misma fábrica, y `trabajo/ronda-problemas.csv`, sus problemas. Cambian cada vez que alguien prepara el laboratorio. Vale el mismo `permitido.txt`.

1. Miralos:

   ```sh
   python3 contar.py ver trabajo/ronda.csv
   cat trabajo/ronda-problemas.csv
   ```

2. En `trabajo/respuestas.txt`, escribí a mano los tres números de `antes` y de cada cambio, de la A a la D. Después, en `equivocada`, los números de los avisos en que la **regla se equivocó**. No uses `contar.py aplicar` todavía.
3. Anotá en qué renglón confiás menos y comprobá:

   ```sh
   bash check.sh ronda
   ```

   Dice qué renglón y cuál de los tres números revisar, no la respuesta.
4. ¿El cambio que más te convenía en la semana 1 sigue siendo el mejor en la ronda? ¿Qué cambió?

Sin Linux ni macOS: **salidas C**, que traen la ronda 5. Se compara con la solución.

**Para retomar:** guardá tus respuestas y el número de ronda, que está en `trabajo/numero.txt`.

## 5. Tu cambio, y la semana siguiente (40 min)

Es el lunes 23 de noviembre de 2026. Quien lee la cola tiene un rato por semana para esta regla, y alcanza para **12 avisos**. El cambio tiene que cumplir dos cosas, en cada semana que lo pruebes:

- quedan 12 avisos o menos;
- ningún problema que la regla ya veía se queda sin aviso.

1. Diseñalo con la semana 1. Podés juntar varios renglones `cambio:`. Además de los que ya viste, hay estas formas:

   ```text
   cambio: ruta contiene /precios
   cambio: excepto gestion ruta /admin/usuarios
   cambio: excepto ventas desde 12:00 hasta 14:00
   ```

   Son ejemplos de cómo se escribe, no una propuesta. `ruta` en una excepción es la ruta exacta. `hasta` no incluye esa hora. Siempre se aplica primero la regla, después las excepciones y al final el límite.
2. Escribilo en `trabajo/cambio.txt`, con el motivo, el alcance, la fecha de revisión, los tres números de la semana 1 antes y después, y, en `no ve`, algo que la regla no va a ver con tu cambio. La fecha va como `2027-02-01`: tiene que ser posterior al 23 de noviembre de 2026 y no pasar del 23 de mayo de 2027. Medilo así:

   ```sh
   python3 contar.py aplicar trabajo/cambio.txt datos/semana-1.csv
   ```

3. Llegaron los avisos de la semana del 16 al 20. **Antes de abrirlos**, anotá: ¿va a cumplir tu cambio? ¿Qué tendría que pasar para que no?

   ```sh
   python3 contar.py aplicar trabajo/cambio.txt datos/semana-2.csv
   python3 contar.py ver datos/semana-2.csv
   cat datos/semana-2-problemas.csv
   ```

4. Probá también `cambios/c-excepto.txt` con la semana 2. En la semana 1 no perdía ningún caso más. ¿Qué pasó ahora?
5. Si tu cambio no cumple, corregilo y anotá qué te lo mostró. Desde ahí la semana 2 también sirvió para elegir: que ahora cumpla no es una prueba aparte. Anotá con qué avisos lo medirías después. Si cumple, buscá en la semana 2 un aviso inútil nuevo que tu cambio deje pasar, o explicá por qué no hay ninguno. Después:

   ```sh
   bash check.sh cambio
   ```

   Revisa los números, la fecha y que no falte nada. Hay varios cambios que cumplen. El motivo y el alcance los juzgás vos: ¿alguien que no estuvo acá entendería qué se calla y por qué?

Sin Linux ni macOS: aplicá tu cambio a mano sobre las salidas A y, después de anotar tu predicción, sobre las **salidas D**.

**Para retomar:** guardá las dos versiones de tu ficha, si la corregiste.

## 6. Las cajas de música (25 min)

Las dos vías hacen esta parte igual, en papel y **sin ayuda**. Caso ficticio; las horas están en UTC.

Un taller fabrica cajas de música. La regla «Un equipo subió más de 500 MB a internet» suma lo que el equipo sube y lo que baja en una conexión, y avisa si pasa de 500 MB. Estos son los avisos de una semana:

| n | cuándo | equipo | destino | subió | bajó | qué se averiguó |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | lun 02:00 | `camaras` | `copias.example` | 2.100 MB | 10 MB | La copia de todas las noches, prevista |
| 2 | mar 02:00 | `camaras` | `copias.example` | 2.050 MB | 10 MB | La copia, prevista |
| 3 | mar 13:05 | `sonido` | `partituras.example` | 8 MB | 900 MB | Bajó las melodías de la semana |
| 4 | mié 02:00 | `camaras` | `copias.example` | 2.200 MB | 10 MB | La copia, prevista |
| 5 | mié 03:20 | `caja` | `203.0.113.40` | 620 MB | 4 MB | Nadie lo pidió: caso M1 |
| 6 | jue 02:00 | `camaras` | `copias.example` | 2.080 MB | 10 MB | La copia, prevista |
| 7 | jue 13:10 | `sonido` | `partituras.example` | 6 MB | 850 MB | Bajó las melodías de la semana |
| 8 | jue 14:20 | `camaras` | `203.0.113.77` | 900 MB | 5 MB | Nadie lo pidió: caso M2 |
| 9 | vie 02:00 | `camaras` | `copias.example` | 2.120 MB | 10 MB | La copia, prevista |

El viernes, por otro lado, se supo del caso M3: `oficina` subió 300 MB a `203.0.113.40` y nadie lo había pedido. La regla no avisó.

Este es el informe que te pasan:

1. «De los siete avisos inútiles, siete son errores de la regla.»
2. «Si el umbral pasa de 500 a 1.000 MB, quedan cinco avisos y ninguno sirve.»
3. «Exceptuar a `camaras` no pierde ningún caso: sus avisos son la copia de la noche.»
4. «Con un solo aviso por equipo y por día se pierde un caso más.»
5. «Si la regla cuenta solo lo que sube, se van dos avisos y no se pierde ningún caso más.»
6. «Si el umbral baja a 250 MB y se cuenta solo lo que sube, M3 deja de perderse, y el único aviso que se suma es el suyo.»

Entregá:

- los tres números de hoy;
- un dictamen de cada punto: se sostiene o no, y con qué fila o qué dato que falta;
- el cambio que harías vos, con sus tres números, motivo, alcance y fecha de revisión;
- qué dato pedirías antes de tocar el umbral, y qué cambiaría según lo que encuentres.

**Para retomar:** guardá tu dictamen antes de abrir la solución.

## Salidas guardadas

Son salidas reales de este laboratorio, corrido por su `probar.sh` el 23 de diciembre de 2026 en Ubuntu 24.04, con Python 3.12.3. Los datos son siempre los mismos, así que en tu máquina tienen que dar igual.

**Salidas A.** Los avisos de la semana 1, quién puede pedir qué y los problemas:

```text
$ python3 contar.py ver datos/semana-1.csv
 n  hora UTC          equipo     ruta                        caso
 1  lun 09/11 00:15   respaldos  /admin/respaldo             -
 2  lun 09/11 06:15   respaldos  /admin/respaldo             -
 3  lun 09/11 12:15   respaldos  /admin/respaldo             -
 4  lun 09/11 13:05   ventas     /ayuda/administrar-envios   -
 5  lun 09/11 13:20   ventas     /ayuda/administrar-envios   -
 6  lun 09/11 14:10   gestion    /admin/usuarios             -
 7  lun 09/11 14:30   gestion    /admin/permisos             -
 8  lun 09/11 17:40   taller     /ayuda/administrar-colores  -
 9  lun 09/11 18:15   respaldos  /admin/respaldo             -
10  mar 10/11 00:15   respaldos  /admin/respaldo             -
11  mar 10/11 06:15   respaldos  /admin/respaldo             -
12  mar 10/11 12:15   respaldos  /admin/respaldo             -
13  mar 10/11 12:30   ventas     /ayuda/administrar-envios   -
14  mar 10/11 14:02   taller     /admin/usuarios             P1
15  mar 10/11 14:03   taller     /admin/usuarios             P1
16  mar 10/11 14:05   taller     /admin/permisos             P1
17  mar 10/11 18:05   deposito   /fotos/equipo-admin.jpg     -
18  mar 10/11 18:15   respaldos  /admin/respaldo             -
19  mié 11/11 00:15   respaldos  /admin/respaldo             -
20  mié 11/11 06:15   respaldos  /admin/respaldo             -
21  mié 11/11 12:15   respaldos  /admin/respaldo             -
22  mié 11/11 13:00   gestion    /admin/precios              -
23  mié 11/11 15:10   deposito   /ayuda/administrar-envios   -
24  mié 11/11 15:32   deposito   /admin/precios              P2
25  mié 11/11 18:15   respaldos  /admin/respaldo             -
26  mié 11/11 19:20   ventas     /ayuda/administrar-envios   -
27  jue 12/11 00:15   respaldos  /admin/respaldo             -
28  jue 12/11 04:40   gestion    /admin/usuarios             P3
29  jue 12/11 04:41   gestion    /admin/usuarios             P3
30  jue 12/11 06:15   respaldos  /admin/respaldo             -
31  jue 12/11 12:15   respaldos  /admin/respaldo             -
32  jue 12/11 12:45   taller     /ayuda/administrar-colores  -
33  jue 12/11 13:10   taller     /ayuda/administrar-colores  -
34  jue 12/11 16:00   ventas     /fotos/equipo-admin.jpg     -
35  jue 12/11 17:15   gestion    /admin/usuarios             -
36  jue 12/11 18:15   respaldos  /admin/respaldo             -
37  vie 13/11 00:15   respaldos  /admin/respaldo             -
38  vie 13/11 06:15   respaldos  /admin/respaldo             -
39  vie 13/11 12:15   respaldos  /admin/respaldo             -
40  vie 13/11 14:25   deposito   /ayuda/administrar-envios   -
41  vie 13/11 15:05   gestion    /admin/precios              -
42  vie 13/11 17:50   ventas     /ayuda/administrar-envios   -
43  vie 13/11 18:15   respaldos  /admin/respaldo             -
44  vie 13/11 19:30   ventas     /viejo/admin/usuarios       P4
$ cat datos/permitido.txt
Fábrica de caleidoscopios (caso ficticio). Quién puede pedir la administración del servidor `pedidos`.
Horas en UTC. La fábrica está tres horas atrás.

equipo      qué puede pedir                       cuándo
respaldos   /admin/respaldo                       a toda hora; lo hace cada seis horas
gestion     todo lo que empieza con /admin/       de lunes a viernes, de 11:00 a 20:00

Cualquier otro pedido a la administración es un problema: hay que averiguar qué pasó.
La copia vieja, /viejo/admin/, también es administración, y nadie tiene permiso para usarla.
$ cat datos/semana-1-problemas.csv
caso,como_se_supo,que_paso
P1,por un aviso,"taller pidió los usuarios y los permisos, el martes a la mañana"
P2,por un aviso,"deposito pidió los precios de la administración, el miércoles"
P3,por un aviso,"gestion pidió los usuarios el jueves a las 04:40, fuera de su horario"
P4,por un aviso,"ventas pidió los usuarios en la copia vieja, el viernes"
P5,por el registro del servidor,"visitas pidió los usuarios por HTTPS: la regla mira HTTP sin cifrar"
```

**Salidas B.** Los cuatro cambios sobre la semana 1. Abrilas después de contar a mano:

```text
$ python3 contar.py aplicar cambios/a-precisa.txt datos/semana-1.csv
          útiles  inútiles  perdidos   cuáles
antes          7        37         1   P5
después        6        25         2   P4 P5
avisos útiles que se callan: 44
$ python3 contar.py aplicar cambios/b-limite.txt datos/semana-1.csv
          útiles  inútiles  perdidos   cuáles
antes          7        37         1   P5
después        3        34         2   P2 P5
avisos útiles que se callan: 15 16 24 29
$ python3 contar.py aplicar cambios/c-excepto.txt datos/semana-1.csv
          útiles  inútiles  perdidos   cuáles
antes          7        37         1   P5
después        7        17         1   P5
avisos útiles que se callan: ninguno
$ python3 contar.py aplicar cambios/d-apagar.txt datos/semana-1.csv
          útiles  inútiles  perdidos   cuáles
antes          7        37         1   P5
después        0         0         5   P1 P2 P3 P4 P5
avisos útiles que se callan: 14 15 16 24 28 29 44
```

**Salidas C.** La ronda 5:

```text
$ python3 contar.py ver trabajo/ronda.csv
 n  hora UTC          equipo     ruta                        caso
 1  mié 18/11 00:15   respaldos  /admin/respaldo             -
 2  mié 18/11 04:56   gestion    /admin/permisos             R3
 3  mié 18/11 06:15   respaldos  /admin/respaldo             -
 4  mié 18/11 12:15   respaldos  /admin/respaldo             -
 5  mié 18/11 14:17   deposito   /ayuda/administrar-envios   -
 6  mié 18/11 14:26   gestion    /admin/permisos             -
 7  mié 18/11 14:54   taller     /viejo/admin/precios        R2
 8  mié 18/11 14:57   deposito   /admin/usuarios             R1
 9  mié 18/11 15:00   ventas     /fotos/equipo-admin.jpg     -
10  mié 18/11 18:15   respaldos  /admin/respaldo             -
11  mié 18/11 18:21   respaldos  /admin/usuarios             R4
$ cat trabajo/ronda-problemas.csv
caso,como_se_supo
R1,por un aviso
R2,por un aviso
R3,por un aviso
R4,por un aviso
```

**Salidas D.** La semana 2. Abrilas recién en el punto 3 de la parte 5:

```text
$ python3 contar.py ver datos/semana-2.csv
 n  hora UTC          equipo     ruta                        caso
 1  lun 16/11 00:15   respaldos  /admin/respaldo             -
 2  lun 16/11 06:15   respaldos  /admin/respaldo             -
 3  lun 16/11 12:15   respaldos  /admin/respaldo             -
 4  lun 16/11 13:15   ventas     /ayuda/administrar-envios   -
 5  lun 16/11 14:20   gestion    /admin/usuarios             -
 6  lun 16/11 16:40   taller     /ayuda/administrar-colores  -
 7  lun 16/11 18:15   respaldos  /admin/respaldo             -
 8  mar 17/11 00:15   respaldos  /admin/respaldo             -
 9  mar 17/11 06:15   respaldos  /admin/respaldo             -
10  mar 17/11 12:15   respaldos  /admin/respaldo             -
11  mar 17/11 12:20   deposito   /ayuda/administrar-envios   -
12  mar 17/11 15:10   gestion    /admin/precios              -
13  mar 17/11 18:15   respaldos  /admin/respaldo             -
14  mié 18/11 00:15   respaldos  /admin/respaldo             -
15  mié 18/11 06:15   respaldos  /admin/respaldo             -
16  mié 18/11 06:22   respaldos  /admin/usuarios             P6
17  mié 18/11 06:24   respaldos  /admin/permisos             P6
18  mié 18/11 12:15   respaldos  /admin/respaldo             -
19  mié 18/11 13:40   gestion    /admin/permisos             -
20  mié 18/11 14:05   ventas     /ayuda/admin/envios         -
21  mié 18/11 18:15   respaldos  /admin/respaldo             -
22  jue 19/11 00:15   respaldos  /admin/respaldo             -
23  jue 19/11 06:15   respaldos  /admin/respaldo             -
24  jue 19/11 12:15   respaldos  /admin/respaldo             -
25  jue 19/11 13:30   ventas     /ayuda/admin/envios         -
26  jue 19/11 15:18   taller     /admin/precios              P7
27  jue 19/11 18:10   taller     /ayuda/administrar-colores  -
28  jue 19/11 18:15   respaldos  /admin/respaldo             -
29  vie 20/11 00:15   respaldos  /admin/respaldo             -
30  vie 20/11 06:15   respaldos  /admin/respaldo             -
31  vie 20/11 12:15   respaldos  /admin/respaldo             -
32  vie 20/11 12:50   deposito   /ayuda/admin/envios         -
33  vie 20/11 14:45   gestion    /admin/precios              -
34  vie 20/11 16:25   ventas     /fotos/equipo-admin.jpg     -
35  vie 20/11 18:15   respaldos  /admin/respaldo             -
$ cat datos/semana-2-problemas.csv
caso,como_se_supo,que_paso
P6,por un aviso,"respaldos pidió los usuarios y los permisos, que no necesita para copiar"
P7,por un aviso,"taller pidió los precios de la administración, el jueves"
$ python3 contar.py aplicar cambios/a-precisa.txt datos/semana-2.csv
          útiles  inútiles  perdidos   cuáles
antes          3        32         0   -
después        3        24         0   -
avisos útiles que se callan: ninguno
$ python3 contar.py aplicar cambios/b-limite.txt datos/semana-2.csv
          útiles  inútiles  perdidos   cuáles
antes          3        32         0   -
después        1        32         1   P6
avisos útiles que se callan: 16 17
$ python3 contar.py aplicar cambios/c-excepto.txt datos/semana-2.csv
          útiles  inútiles  perdidos   cuáles
antes          3        32         0   -
después        1        12         1   P6
avisos útiles que se callan: 16 17
$ python3 contar.py aplicar cambios/d-apagar.txt datos/semana-2.csv
          útiles  inútiles  perdidos   cuáles
antes          3        32         0   -
después        0         0         2   P6 P7
avisos útiles que se callan: 16 17 26
```
