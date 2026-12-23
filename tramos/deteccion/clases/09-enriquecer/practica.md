# Doce alertas de Amancay

La práctica suma 175 minutos en seis partes. Podés cortar al terminar cualquiera: la nota «Para retomar» dice qué guardar. Si la hacés en dos sesiones, el mejor corte es al final de la parte 3.

**Ayuda permitida: documentación** en las partes 1 a 5: los textos de la clase, el README del laboratorio y las páginas enlazadas. Sirve para buscar cómo se usa algo, no para que te den el resultado. En la parte 6, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

**Elegí una vía** y anotala:

- **Con Linux o macOS:** necesitás Bash y Python 3.9 o posterior, que ya trae SQLite. No se instala nada más. En Windows sirve WSL, el Linux que se instala dentro de Windows, o una máquina virtual con Linux.
- **Sin eso:** hacés el mismo trabajo en papel con las salidas guardadas del final, y te corregís con la solución. Junto a cada resultado anotá «leído», no «ejecutado».

Todos los datos son inventados, también la lista de direcciones. Los programas leen archivos de su carpeta: ninguno usa la red. No visites las direcciones de las alertas.

**Si algo falla, no sigas con el paso siguiente.** Anotá el comando y el mensaje, y mirá «Si algo falla» en el README.

## 1. La lectura y los papeles (30 min)

1. Conseguí el laboratorio, si no lo tenés: `git clone --depth 1 https://github.com/pathsto/ciberseguridad`. Sin `git`, en esa misma página, **Code** y **Download ZIP**. Si bajaste el ZIP, la primera carpeta se llama `ciberseguridad-main`. Después:

   ```sh
   cd ciberseguridad/tramos/deteccion/labs/09-enriquecer
   python3 --version
   bash preparar.sh
   ls trabajo
   ```

   `python3 --version` tiene que mostrar 3.9 o un número mayor. `preparar.sh` crea `trabajo/`, con la base ya cargada y tres archivos para completar.
2. Leé en inglés el [§3.2.7](https://www.rfc-editor.org/rfc/rfc9424.html#section-3.2.7) y el [§5.2](https://www.rfc-editor.org/rfc/rfc9424.html#section-5.2) del RFC 9424, con sus tres partes. *IoC* es un indicador de compromiso; *false positive*, un aviso sobre algo que no era un problema; *staging server*, un servidor desde el que un ataque baja lo que le falta; *TTPs*, los métodos de quien ataca; *PoP*, una pirámide que ordena los indicadores según cuánto le cuesta cambiarlos a quien ataca. Contestá con tus palabras:
   - Nombrá tres motivos por los que un indicador llega al final de su vida útil. ¿Alguno no depende de quien ataca ni de quien defiende?
   - ¿Qué recomienda hacer con el indicador entonces, y para qué?
   - Ordená estas tres direcciones, de la que señala con más precisión a la que señala con menos: la de un sitio legítimo que fue atacado, la de un servidor propio de quien ataca, la de un servicio en la nube que reasigna direcciones.
   - ¿Por qué hoy una dirección dice menos sobre un equipo que antes?

   Si la página no abre, usá el resumen de la segunda lectura y anotalo.
3. **El caso, ficticio.** La Biblioteca Rodante Amancay presta libros desde un ómnibus y tiene una sede. Trabajan Irene Paz, Tomás Luna y Rocío Vera. La cuenta `mostrador` la usan las tres personas; `copias` es el servicio de copias de seguridad y `asistente-catalogo`, un agente de IA. Es viernes 11 de diciembre de 2026. Hay doce alertas de la semana:

   ```sh
   python3 amancay.py mostrar datos/alertas.csv
   ```

   `direccion` es la dirección de internet que nombra la alerta. Algunas alertas no traen cuenta y otras no traen dirección, porque el registro del que salieron no la dice.
4. Mirá los cuatro papeles, y hasta qué día está al día cada uno:

   ```sh
   python3 amancay.py mostrar datos/inventario.csv
   python3 amancay.py mostrar datos/cuentas.csv
   python3 amancay.py mostrar datos/cambios.csv
   python3 amancay.py mostrar datos/sospechosas.csv
   python3 amancay.py mostrar datos/fuentes.csv
   ```

   Todas las horas van en UTC. Un guion es una celda vacía. En la lista de direcciones, «propia» quiere decir que la usa solo quien ataca, y «compartida», que la usan muchos sitios.
5. **Predecí**, sin mirar fila por fila: ¿qué papel te parece que va a dar más problemas al unirlo, y por qué?

**Para retomar:** guardá tus respuestas y tu predicción.

## 2. Seis alertas a mano (30 min)

En `trabajo/filas.csv` hay siete alertas. AL-02 está hecha:

```text
alerta,inventario,cuentas,cambios,sospechosas
AL-02,I1,K6,C1,ninguna
```

Son las filas que valían el 8 a las 05:20:00Z: `archivos` en el inventario (I1), `copias` en las cuentas (K6) y un cambio previsto en `archivos`, de 05:00 a 06:00 (C1). La alerta no trae dirección, así que en la última va `ninguna`.

1. Completá las otras seis. En cada celda va **el id de la fila que valía a la hora de la alerta**, o `ninguna`. En los cambios, buscá por equipo y por hora.
2. Al lado, en papel, anotá para cada una qué miraste para elegir, y en cuáles había más de una fila posible.
3. **Todavía no corras nada.** Escribí de cuál celda dudás más. Después:

   ```sh
   bash check.sh filas
   ```

   Dice qué celda revisar, no la respuesta. Si alguna no coincide, buscá qué regla de las lecturas no aplicaste, y anotala.
4. Contestá: ¿en qué alerta la celda «ninguna» te preocupa más que un id? ¿Por qué?

Sin Linux ni macOS: escribí la tabla en papel con las **salidas A**.

**Para retomar:** guardá `filas.csv` y las reglas que anotaste.

## 3. La consulta que heredaste (45 min)

`trabajo/contexto.sql` ya une las alertas con los cuatro papeles. La escribió alguien con apuro, y corre sin dar ningún error.

1. Mirá qué da. `ver` corre esa consulta y muestra los cinco datos, sin sus fuentes:

   ```sh
   python3 amancay.py ver
   ```

   Compará con tus filas de la parte 2 y con la cuenta que esperabas. Anotá todo lo que no coincide, antes de tocar nada.
2. Mirá una alerta con sus fuentes:

   ```sh
   python3 amancay.py ver AL-06
   ```

3. Abrí `trabajo/contexto.sql` con un editor de texto. Arriba están las columnas. `COALESCE(a, b)` da el primero de los dos que no es `NULL`, y `CASE` elige según la primera condición que se cumple. Abajo están las cuatro uniones: **la de `cuentas` está bien**, y te sirve de modelo. En lo demás hay **cuatro errores**: tres en las uniones y uno en las columnas.
4. Corregí **de a uno**. Antes de cada cambio, anotá qué alertas van a cambiar y cuántas filas van a salir. Después corré `python3 amancay.py ver` y compará. Donde falte un dato del inventario, el texto es `sin dato`.
5. Con los cuatro corregidos:

   ```sh
   python3 amancay.py ver
   bash check.sh contexto
   ```

   Prueba tu consulta con las alertas de Amancay y con otras 40 bases inventadas, que traen casos en los bordes. Si falla, dice en qué alerta y qué dato mirar.
6. Pedí las alertas a las que todavía les falta algo:

   ```sh
   python3 amancay.py consultar "SELECT id FROM contexto WHERE importancia = 'sin dato' OR cuenta = 'sin dato'"
   ```

   ¿Qué le pedirías a Irene que complete primero en sus papeles?
7. Contestá: ¿cuál de los cuatro errores **no** cambiaba la cantidad de filas, y cómo lo encontraste? ¿Había más de uno?

Sin Linux ni macOS: en las **salidas B** está lo que da la consulta heredada, y sus uniones. Escribí en papel las correcciones y el resultado que esperás.

**Para retomar:** guardá `contexto.sql` y tus notas. Este es un buen lugar para cortar.

## 4. Qué habría cambiado (25 min)

1. Guardá una copia con `cp trabajo/contexto.sql trabajo/contexto-bueno.sql`. En `trabajo/contexto.sql`, reemplazá las dos condiciones de fechas del inventario por una sola, `AND i.hasta IS NULL`. **Predecí** cuántas filas salen y qué dice AL-06. Después:

   ```sh
   python3 amancay.py ver
   python3 amancay.py ver AL-06
   ```

2. Volvé a la buena con `cp trabajo/contexto-bueno.sql trabajo/contexto.sql`. Ahora borrá solo la condición del vencimiento, en la unión con `sospechosas`, y repetí la predicción: cuántas filas salen y qué alertas cambian.
3. Volvé otra vez a la buena, y comprobalo con `bash check.sh contexto`.
4. Completá esta tabla para las cuatro trampas. En la última columna escribí la decisión que alguien habría tomado con el dato equivocado:

   | Trampa | Alerta | Con el error dice | Bien, dice | Qué se habría decidido mal |
   | --- | --- | --- | --- | --- |
   | Un equipo que cambió de dueño | … | … | … | … |
   | Un indicador vencido | … | … | … | … |
   | Una dirección que comparten muchos sitios | … | … | … | … |
   | Un cambio previsto para otro equipo | … | … | … | … |

   En la tercera, el error es leer «señalada» sin el resto.
5. Tres alertas que la consulta no termina de contestar. Para cada una, escribí en dos frases qué dice el contexto y qué falta mirar:
   - **AL-02 y AL-03.** Las dos encuentran C1. ¿Las explica igual?
   - **AL-04.** Mirala con `python3 amancay.py ver AL-04`. ¿Qué cuenta la fecha de la dirección?
   - **AL-10.** ¿Qué sabés y qué no de `tablet-1`? ¿La mandarías al final de la cola?

Sin Linux ni macOS: hacé las predicciones y la tabla con las **salidas A**. La fecha de cada dato es la columna `anotado`. Después compará con la solución.

**Para retomar:** guardá la tabla y tus frases.

## 5. Lo que no se pregunta afuera (15 min)

Alguien quiere averiguar más y propone estos ocho pedidos. En `trabajo/afuera.csv`, escribí `si` cuando se puede hacer así, `no` cuando no, y el motivo. Usá la regla de la tercera lectura: no se hace si el pedido lleva datos de la organización o de su gente, o si le llega a quien podría estar detrás del problema.

- **Q1.** Subir `socios.xlsx`, uno de los archivos de `archivos`, a un sitio gratuito que analiza archivos.
- **Q2.** Abrir `http://203.0.113.99/` desde `puesto-1`, para ver qué hay.
- **Q3.** Buscar `203.0.113.99` en la copia de la lista que Amancay ya tiene.
- **Q4.** Escribir en un buscador: «Irene Paz borrado de archivos Biblioteca Rodante Amancay».
- **Q5.** Bajar la lista completa de direcciones sospechosas, como todos los lunes, aunque hoy interese una sola.
- **Q6.** Pegar las doce alertas enriquecidas en un asistente de IA público, para que las resuma.
- **Q7.** Buscar en la web «RFC 9424 end of life».
- **Q8.** Preguntar por `http://amancay-rocio-vera.ingreso.example/`, que llegó en un correo, en un sitio que publica los enlaces que recibe.

Anotá cuál te hizo dudar. Después:

```sh
bash check.sh afuera
```

El programa compara el `si` o el `no`. Los motivos los comparás vos con la solución. Para cada `no`, escribí cómo averiguarías algo parecido sin ese pedido.

**Para retomar:** guardá `afuera.csv` y tus alternativas.

## 6. El jardín botánico (30 min)

Las dos vías hacen esta parte igual, en papel y **sin ayuda**. Caso ficticio.

En un jardín botánico trabajan Abel y Celia. Hoy es 20 de octubre de 2026, y todas las horas están en UTC. Estos son los papeles:

| Papel | id | Qué dice | Desde | Hasta o vence | Anotado |
| --- | --- | --- | --- | --- | --- |
| Inventario | I1 | `riego-1`, de Abel, importancia alta | 1/2 00:00 | 14/10 10:00 | 1/2 |
| Inventario | I2 | `riego-1`, de Celia, importancia alta | 14/10 10:00 | | 14/10 |
| Inventario | I3 | `vivero-pc`, de Celia, importancia en blanco | 1/5 00:00 | | 1/5 |
| Cuentas | K1 | `abel`: riego | 1/2 00:00 | 14/10 10:00 | 1/2 |
| Cuentas | K2 | `abel`: compras | 14/10 10:00 | | 14/10 |
| Cambios | C1 | `riego-1`: programar las válvulas, a cargo de `celia` | 14/10 09:00 | 14/10 11:00 | 12/10 |
| Cambios | C2 | `vivero-pc`: borrar fotos viejas, a cargo de `celia` | 16/10 15:00 | 16/10 16:00 | 17/10 |
| Direcciones | S1 | `198.51.100.9`, propia | 1/9 00:00 | 15/10 00:00 | 2/9 |
| Direcciones | S2 | `203.0.113.7`, propia | 13/10 00:00 | 13/11 00:00 | 18/10 |

Los cuatro papeles están al día hasta el 19 de octubre. Y estas son las alertas:

| | Hora | Equipo | Cuenta | Dirección | Qué pasó |
| --- | --- | --- | --- | --- | --- |
| 1 | 14/10 09:30 | `riego-1` | `abel` | | Cambió el programa de las válvulas |
| 2 | 14/10 10:00 | `riego-1` | `abel` | | Entró al equipo |
| 3 | 15/10 00:00 | `vivero-pc` | | `198.51.100.9` | Se conectó con esa dirección |
| 4 | 16/10 15:20 | `vivero-pc` | `celia` | | Borró 900 fotos |
| 5 | 17/10 22:10 | `dron-2` | | `203.0.113.7` | Se conectó con esa dirección |

Entregá:

1. para cada alerta, la fila que valía en cada papel, o «ninguna»;
2. la importancia que escribís en la 3 y en la 5, con su fuente y su fecha;
3. qué se puede escribir de C1 al lado de la alerta 1;
4. qué se puede escribir de C2 al lado de la alerta 4, y qué no;
5. tu respuesta a este comentario sobre la alerta 5: «El 17 la lista no tenía esa dirección, y el dron no está en el inventario. Va al final»;
6. sí o no, con el motivo: (a) subir algunas de las 900 fotos recuperadas a un sitio público que dice si un archivo es dañino; (b) buscar en los registros propios qué otros equipos se conectaron con `203.0.113.7`; (c) abrir `203.0.113.7` con un navegador.

**Para retomar:** guardá tu respuesta antes de abrir la solución.

## Salidas guardadas

Son salidas reales de este laboratorio, corrido el 23 de diciembre de 2026 en macOS con Python 3.14.3 y SQLite 3.53.4. `probar.sh` las compara con lo que sale en Ubuntu cada vez que cambia el laboratorio. Los datos son siempre los mismos, así que en tu máquina tienen que dar igual.

**Salidas A.** Las alertas y los papeles:

```text
$ python3 amancay.py mostrar datos/alertas.csv
id     hora                  regla                       equipo     actor               direccion      evento
AL-01  2026-12-07T14:20:00Z  dirección nueva             puesto-1   mostrador           203.0.113.50   flujos.csv:212
AL-02  2026-12-08T05:20:00Z  muchas lecturas             archivos   copias              -              ingresos.log:301
AL-03  2026-12-08T05:40:00Z  muchas lecturas             archivos   irene               -              ingresos.log:304
AL-04  2026-12-08T10:15:00Z  dirección nueva             agentes    -                   198.51.100.77  flujos.csv:240
AL-05  2026-12-08T14:05:00Z  dirección nueva             bibliobus  -                   198.51.100.20  flujos.csv:251
AL-06  2026-12-08T16:40:00Z  ingreso poco habitual       puesto-2   tomas               -              ingresos.log:338
AL-07  2026-12-08T21:30:00Z  borrado de muchos archivos  archivos   irene               -              ingresos.log:352
AL-08  2026-12-08T21:45:00Z  muchos cambios juntos       catalogo   irene               -              base.csv:118
AL-09  2026-12-09T15:00:00Z  ingreso poco habitual       puesto-2   tomas               -              ingresos.log:390
AL-10  2026-12-09T18:30:00Z  dirección nueva             tablet-1   -                   203.0.113.99   flujos.csv:297
AL-11  2026-12-10T13:30:00Z  muchas lecturas             agentes    asistente-catalogo  -              agente.jsonl:140
AL-12  2026-12-11T02:10:00Z  ingreso poco habitual       archivos   prueba              -              ingresos.log:447

$ python3 amancay.py mostrar datos/inventario.csv
id  equipo     dueno       importancia  desde                 hasta                 anotado
I1  archivos   Irene Paz   alta         2026-03-02T12:00:00Z  -                     2026-03-02
I2  catalogo   Irene Paz   alta         2026-03-02T12:00:00Z  -                     2026-03-02
I3  agentes    Tomás Luna  media        2026-10-01T12:00:00Z  -                     2026-10-01
I4  puesto-1   Irene Paz   media        2026-03-02T12:00:00Z  -                     2026-03-02
I5  puesto-2   Rocío Vera  baja         2026-03-02T12:00:00Z  2026-12-09T15:00:00Z  2026-03-02
I6  puesto-2   Tomás Luna  alta         2026-12-09T15:00:00Z  -                     2026-12-09
I7  bibliobus  Rocío Vera  -            2026-08-03T12:00:00Z  -                     2026-08-03

$ python3 amancay.py mostrar datos/cuentas.csv
id  cuenta              identidad               rol                     desde                 hasta                 anotado
K1  irene               irene-paz               administra los equipos  2026-03-02T12:00:00Z  -                     2026-03-02
K2  tomas               tomas-luna              préstamos               2026-03-02T12:00:00Z  2026-12-09T15:00:00Z  2026-03-02
K3  tomas               tomas-luna              datos de los socios     2026-12-09T15:00:00Z  -                     2026-12-09
K4  rocio               rocio-vera              recorridos              2026-03-02T12:00:00Z  -                     2026-03-02
K5  mostrador           mostrador (compartida)  préstamos               2026-03-02T12:00:00Z  -                     2026-03-02
K6  copias              copias                  servicio de copias      2026-03-02T12:00:00Z  -                     2026-03-02
K7  asistente-catalogo  asistente-catalogo      agente de IA            2026-10-01T12:00:00Z  -                     2026-10-01

$ python3 amancay.py mostrar datos/cambios.csv
id  equipo    que                      cuenta              desde                 hasta                 anotado
C1  archivos  copia semanal            copias              2026-12-08T05:00:00Z  2026-12-08T06:00:00Z  2026-12-01
C2  catalogo  actualizar la base       irene               2026-12-08T21:00:00Z  2026-12-08T22:00:00Z  2026-12-04
C3  puesto-2  pasar el equipo a Tomás  irene               2026-12-09T14:00:00Z  2026-12-09T16:00:00Z  2026-12-07
C4  agentes   revisar fichas viejas    asistente-catalogo  2026-12-10T13:00:00Z  2026-12-10T15:00:00Z  2026-12-09

$ python3 amancay.py mostrar datos/sospechosas.csv
id  direccion      uso         motivo                                        desde                 vence                 anotado
S1  203.0.113.50   propia      imitaba una página de ingreso                 2026-10-05T00:00:00Z  2026-12-01T00:00:00Z  2026-10-06
S2  198.51.100.20  compartida  uno de sus sitios repartía un archivo dañino  2026-11-20T00:00:00Z  2026-12-20T00:00:00Z  2026-11-21
S3  203.0.113.99   propia      recibía datos robados                         2026-09-01T00:00:00Z  2026-10-01T00:00:00Z  2026-09-02
S4  203.0.113.99   propia      recibía datos robados                         2026-12-05T00:00:00Z  2027-01-05T00:00:00Z  2026-12-06
S5  198.51.100.77  propia      repartía un archivo dañino                    2026-12-07T00:00:00Z  2027-01-07T00:00:00Z  2026-12-10

$ python3 amancay.py mostrar datos/fuentes.csv
fuente       que_es                                 al_dia
inventario   equipos con su dueño y su importancia  2026-12-11
cuentas      cuentas con su rol                     2026-12-11
cambios      cambios previstos                      2026-12-11
sospechosas  direcciones señaladas                  2026-12-11
```

**Salidas B.** La consulta heredada:

```text
$ python3 amancay.py ver
id     dueno       importancia  cuenta                             cambio                                      direccion
AL-01  Irene Paz   media        mostrador (compartida): préstamos  ninguno anotado                             señalada
AL-02  Irene Paz   alta         copias: servicio de copias         copia semanal (copias)                      no trae dirección
AL-03  Irene Paz   alta         irene-paz: administra los equipos  copia semanal (copias)                      no trae dirección
AL-04  Tomás Luna  media        no trae cuenta                     ninguno anotado                             señalada
AL-05  Rocío Vera  baja         no trae cuenta                     ninguno anotado                             señalada, pero compartida
AL-06  Rocío Vera  baja         tomas-luna: préstamos              ninguno anotado                             no trae dirección
AL-06  Tomás Luna  alta         tomas-luna: préstamos              ninguno anotado                             no trae dirección
AL-07  Irene Paz   alta         irene-paz: administra los equipos  actualizar la base (irene)                  no trae dirección
AL-08  Irene Paz   alta         irene-paz: administra los equipos  actualizar la base (irene)                  no trae dirección
AL-09  Rocío Vera  baja         tomas-luna: datos de los socios    pasar el equipo a Tomás (irene)             no trae dirección
AL-09  Tomás Luna  alta         tomas-luna: datos de los socios    pasar el equipo a Tomás (irene)             no trae dirección
AL-10  sin dato    baja         no trae cuenta                     ninguno anotado                             señalada
AL-10  sin dato    baja         no trae cuenta                     ninguno anotado                             señalada
AL-11  Tomás Luna  media        asistente-catalogo: agente de IA   revisar fichas viejas (asistente-catalogo)  no trae dirección
AL-12  Irene Paz   alta         sin dato                           ninguno anotado                             no trae dirección
(15 filas, 12 alertas distintas)
```

Sus uniones:

```sql
LEFT JOIN cuentas AS k
    ON k.cuenta = a.actor
    AND k.desde <= a.hora
    AND (k.hasta IS NULL OR a.hora < k.hasta)
LEFT JOIN inventario AS i
    ON i.equipo = a.equipo
LEFT JOIN cambios AS c
    ON c.desde <= a.hora
    AND a.hora < c.hasta
LEFT JOIN sospechosas AS s
    ON s.direccion = a.direccion
```

Y la columna de la importancia:

```sql
COALESCE(i.importancia, 'baja') AS importancia,
```
