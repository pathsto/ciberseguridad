# Doscientas alertas y cuatro formas de decidir

Para comparar con tus notas de la lectura 3: **a**, a mano 3 × 4 = 12 créditos; con el agente, 2 × 4 + 6 = 14. **b**, a mano: deciden igual y sale más barato. **c**, con 2 créditos el agente cuesta 10 y pasa a convenir, por 2 créditos. La cuenta deja afuera instalarlo, mantenerlo y vigilarlo: con una diferencia tan chica, eso puede darla vuelta.

La práctica suma 175 minutos en siete partes. Podés cortar al terminar cualquiera: «Para retomar» dice qué guardar. Si la hacés en dos sesiones, el mejor corte es al final de la parte 3.

**Ayuda permitida: documentación** en las partes 1 a 6: los textos de la clase, el README del laboratorio, las páginas enlazadas y la [documentación de Python](https://docs.python.org/es/3/). Sirve para buscar cómo se escribe algo, no para que te den las cuentas hechas. En la parte 7, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia.

**Elegí una vía** y anotala:

- **Con Python 3.9 o posterior.** No se instala nada más.
- **Sin correr nada:** hacés las cuentas a mano sobre las tablas y comparás con las salidas guardadas del final.

**No hay ningún modelo.** Las decisiones, los minutos y los precios son inventados y están guardados en archivos. Sirven para practicar la comparación; no dicen cuánto acierta ni cuánto cuesta un agente real.

**Si un paso falla, no sigas con el siguiente.** Anotá el comando y el mensaje, y mirá «Si algo falla» en el README. Si en 15 minutos no sale, seguí sin correr nada.

## 1. Dos lecturas en inglés (20 min)

1. En [Benchmarking LLM Agents for SOC Alert Triage](https://arxiv.org/html/2612.08243), leé el §4 desde «Measures» hasta el final y el §5.1. *SOC* es un centro de operaciones de seguridad; *triage*, la primera revisión de una alerta; *benign*, inofensivo; *recall*, qué parte de los ataques se escaló; *precision*, qué parte de lo escalado era un ataque.
2. En [McNemar’s test](https://en.wikipedia.org/wiki/McNemar%27s_test), leé «Definition», con su parte «Variations». Las fórmulas se pueden saltear: buscá qué casillas de la tabla usa. *Null hypothesis* es suponer que las dos pruebas dan lo mismo; *discordants*, los casos en que difieren.
3. Contestá con tus palabras y copiá la frase corta en la que te apoyás:
   - Con las definiciones del §4, ¿cuánto da el *recall* de cerrar todo? ¿Y la *precision*?
   - ¿Por qué el estudio puede comparar alerta por alerta?
   - En el §5.1, ¿qué pasó con Direct-Prompt y el modelo GPT-4.1 al cambiar de escenario?
   - ¿Qué dos casillas usa McNemar? ¿Qué no te dice esa prueba sobre los errores?

Si una página no abre, probá con la dirección de la ficha en la bibliografía, y si tampoco, seguí con la otra y anotá cuál faltó.

**Para retomar:** guardá las respuestas.

## 2. El caso, tu criterio y tu predicción (25 min)

Caso ficticio, el mismo hasta la parte 6. Las **Termas del Tatú Azul** son un complejo chico, con piletas, hotel, bar y lavadero. **Elsa Barrios** lleva la seguridad de los sistemas y **Damián Ojeda** la ayuda. Quieren saber si les conviene un agente que lee los registros, escribe un resumen y propone cerrar o escalar. La que decide siempre es Elsa.

Juntaron dos tandas de 200 alertas. De cada alerta guardaron cuatro decisiones:

| Forma | Qué hace |
| --- | --- |
| **cerrar todo** | Cierra las 200 |
| **regla fija** | Cada alerta tiene un puntaje de 3 a 9. Escala desde 8 |
| **Elsa sola** | Es lo que se hace hoy |
| **Elsa con el agente** | Elsa decide después de leer la propuesta. Lo hizo semanas más tarde, con las alertas mezcladas en otro orden |

Al final, Elsa y Damián investigaron **todas** las alertas con los registros completos, sin mirar las decisiones. Así saben cuáles eran un problema real: 20 en la primera tanda.

Las alertas son de cuatro tipos. El tipo se sabe apenas llegan:

| Tipo | Si es un problema | Qué pasa si se pierde |
| --- | --- | --- |
| `ingreso` | Alguien usa la cuenta de otra persona | Sigue adentro hasta que se cambia la clave |
| `correo` | Una regla o un mensaje desvía correos | Se siguen yendo hasta que se borra |
| `programa` | Se instaló algo dañino en un equipo | Hay que reinstalar el equipo |
| `descarga` | Alguien se lleva archivos, a veces con datos de huéspedes | Lo que salió no vuelve |

Investigar una alerta escalada de más lleva 20 minutos. Entre los dos tienen diez horas por tanda para eso.

1. Descargá [el repositorio en un .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) y descomprimilo. En la **terminal**, la ventana donde escribís un comando y apretás Enter, entrá en la carpeta del laboratorio:

   ```sh
   cd ciberseguridad-main/tramos/agentes-en-operaciones/labs/05-mejor-que-que
   python3 --version
   ```

   `cd` entra en una carpeta. El segundo comando tiene que mostrar 3.9 o más. En Windows, escribí `py` en lugar de `python3`; no lo probamos ahí. **No abras todavía los archivos `tanda-1.csv` y `tanda-2.csv`.**
2. **Escribí tu criterio.** Abrí `criterio.txt` con un editor de texto y completá los tres renglones, para una tanda de 200:
   - `perdidos`: cuántos problemas perdidos aceptás, como mucho;
   - `ninguno de`: el tipo, o los tipos, del que no aceptás perder ninguno;
   - `de más`: cuántas escaladas de más pueden atender.

   En tus notas, una razón para cada número. No hay un criterio único: el programa usa el tuyo y te avisa si lo cambiás después de la primera cuenta.
3. **Predecí** para la primera tanda, en tus notas:
   - cuántos aciertos y cuántos perdidos tiene cerrar todo;
   - cuál de las cuatro formas acierta más y cuál menos;
   - si la que más acierta va a cumplir tu criterio.

Sin correr nada: escribí el criterio y la predicción en papel.

**Para retomar:** guardá `criterio.txt` y tus notas.

## 3. Tres cuentas, primero a mano (35 min)

Estas diez alertas son de otro lugar inventado, un depósito de instrumentos musicales:

| id | tipo | problema | sola | con_agente |
| --- | --- | --- | --- | --- |
| F-01 | puerta | si | escalar | escalar |
| F-02 | puerta | no | escalar | cerrar |
| F-03 | puerta | no | cerrar | cerrar |
| F-04 | caja | si | escalar | cerrar |
| F-05 | caja | no | escalar | escalar |
| F-06 | puerta | si | cerrar | escalar |
| F-07 | caja | no | cerrar | cerrar |
| F-08 | puerta | no | cerrar | escalar |
| F-09 | puerta | no | escalar | cerrar |
| F-10 | caja | si | cerrar | cerrar |

1. **A mano.** Para `sola` y para `con_agente`, contá aciertos, perdidos y de más. Después escribí los ids de las que decidieron distinto. Comprobá: perdidos más encontrados tiene que dar 4 en las dos formas.
2. **`contar`.** Abrí `cuentas.py`. En esta parte completás las dos primeras funciones; `costo` queda para la parte 5. Cada alerta es un diccionario, y te sirven:

   | Python | Qué da |
   | --- | --- |
   | `for alerta in alertas:` | Recorre las alertas de a una |
   | `alerta["problema"]` | `"si"` o `"no"`, sin tilde |
   | `alerta[forma]` | Lo que decidió esa forma: `"escalar"` o `"cerrar"`. `forma` va sin comillas, porque es una variable |
   | `perdidos += 1` | Suma uno. Antes del `for` hay que empezar con `perdidos = 0` |
   | `return aciertos, perdidos, de_mas` | Devuelve los tres números, en ese orden |

   Escribí en papel las cuatro combinaciones de `problema` y decisión, y a qué cuenta va cada una. Después pasalas a `if`.
3. **`distintas`.** Devuelve una lista con el `id` de cada alerta en que las dos formas decidieron distinto. Se empieza con `ids = []` y se agrega con `ids.append(alerta["id"])`. ¿Hace falta mirar `problema`?
4. Corré la prueba. Usa las diez de la tabla:

   ```sh
   python3 revisar.py
   ```

   Cada renglón dice `bien` o `FALLA`. Seguí hasta que los de «contar» y «distintas» digan `bien`. Los de «costo» fallan todavía.

Sin correr nada: hacé el punto 1 y compará con la solución al terminar la parte 7.

**Para retomar:** guardá `cuentas.py`. Este es el mejor lugar para cortar.

## 4. La primera tanda (30 min)

1. Pasá las 200 por tus cuentas:

   ```sh
   python3 correr.py 1
   ```

   El 1 es la tanda. Compará con tu predicción: ¿cuántos aciertos tuvo cerrar todo? ¿A quién le ganó?
2. Comprobá en cada renglón que perdidos más encontrados dé 20. El programa cuenta los encontrados aparte, desde los datos.
3. Ordená las cuatro formas por aciertos y después por perdidos. ¿Quedan en el mismo orden?
4. Mirá la tabla por tipo. ¿Qué tipo de problema ve Elsa sola y pierde con el agente? ¿Lo muestra el total de perdidos?
5. ¿Qué formas cumplen tu criterio? Si no cumple la que esperabas, no cambies los números: anotá qué renglón la dejó afuera.
6. Ahora, solo las que decidieron distinto:

   ```sh
   python3 correr.py 1 distintas
   ```

   Contá en la lista en cuántas acierta Elsa sola y en cuántas con el agente. Comprobá la cuenta: los aciertos de Elsa sola, más las que ganó el agente, menos las que ganó ella, dan los aciertos con el agente.
7. De las que ganó Elsa sola, separá los problemas de las escaladas de más. ¿Cuáles te preocupan? ¿Qué registro mirarías en esas? Los datos no dicen por qué las cerró.

Sin correr nada: hacé los puntos 2 a 7 con las salidas guardadas. La lista de las distintas se cuenta a mano.

**Para retomar:** guardá las salidas y tus notas.

## 5. Cuánto cuesta, y tu decisión (25 min)

El minuto de Elsa vale 5 créditos. Estos son los minutos y lo que cobra el modelo por **cada alerta**:

| Tipo | Elsa sola | Con el agente: revisión | Con el agente: modelo |
| --- | --- | --- | --- |
| `ingreso` | 6 min | 2 min | 6 créditos |
| `correo` | 8 min | 3 min | 10 créditos |
| `programa` | 3 min | 2 min | 15 créditos |
| `descarga` | 12 min | 3 min | 20 créditos |

Cada escalada de más suma 20 minutos, en cualquiera de las formas. Cerrar todo y la regla no llevan minutos ni modelo.

1. **A mano, sin las escaladas de más:** ¿cuánto cuesta una alerta de cada tipo con Elsa sola y con el agente? ¿En qué tipo no conviene el agente?
2. **`costo`** suma lo mismo para una lista de alertas, con las escaladas de más. Los números están en `costos`: `costos["minutos"][forma][tipo]` son los minutos, `costos["modelo"][forma][tipo]` los créditos del modelo, `costos["minutos_de_mas"]` los 20 y `costos["minuto"]` el precio. Devuelve el total, no el promedio. Corré `python3 revisar.py` hasta que diga «Todo bien» y después:

   ```sh
   python3 correr.py 1 costo
   ```

   Muestra el costo **por alerta**. Rehacé a mano la casilla de `ingreso` con el agente: son 90 alertas y 4 escaladas de más.
3. El agente cuesta menos en descargas. ¿Qué no está en ese número?
4. **Decidí.** En `reparto.txt`, al lado de cada tipo, escribí `agente`, `persona` o `más casos`. Primero tu criterio, después el costo. En tus notas, una razón por renglón con un número.
5. Mirá qué habría pasado con ese reparto:

   ```sh
   python3 correr.py 1 reparto
   ```

   Si no cumple tu criterio, revisá el reparto y no el criterio. Puede que ninguno cumpla: también es un resultado, y hay que decir qué hacen mientras tanto.
6. Escribí **qué resultado haría quitarle la tarea** al agente en cada tipo que le diste: un número de errores, un número de minutos o de créditos, y cómo te enterarías de los problemas que se cerraron.

Sin correr nada: hacé los puntos 1, 3, 4 y 6, y la casilla del punto 2. Para el 5, la salida guardada sirve si tu reparto es el mismo; si no, tomá para cada tipo la casilla de «Elsa sola» o de «Elsa con el agente» de la tabla por tipo, y sumá.

**Para retomar:** guardá `reparto.txt` y tus notas.

## 6. La segunda tanda (20 min)

Es de un mes en que se cambió el sistema de copias, así que hubo muchas más descargas: 90 de 200, contra 24 en la primera. Hay 30 problemas, y 16 son de descargas.

1. Con la tabla por tipo de la primera tanda, **predecí** cuál va a acertar más, Elsa sola o con el agente, y si tu reparto va a cumplir.
2. Corré:

   ```sh
   python3 correr.py 2
   python3 correr.py 2 costo
   ```

3. ¿Cambió el orden? ¿Cambió lo que el agente hace bien y mal en cada tipo, o la cantidad de alertas de cada uno?
4. ¿Tu reparto cumple en las dos tandas? La segunda es la que más dice, porque lo elegiste sin verla.
5. Escribí la decisión final en cuatro renglones: qué hace el agente, qué no, con qué números y qué la cambiaría. Agregá algo que esta comparación **no** demuestra.

Sin correr nada: usá las salidas guardadas.

**Para retomar:** guardá la decisión.

## 7. La cooperativa de miel (20 min)

En papel y **sin ayuda**. Caso ficticio. Una cooperativa de miel comparó dos formas de atender las mismas 100 alertas. Después las investigaron todas: 8 eran un problema. Antes de contar, habían escrito: «hasta 3 perdidos, ninguno de pagos y hasta 15 de más».

| Tipo | Alertas | Problemas | Persona sola: perdidos / de más | Con el agente: perdidos / de más |
| --- | --- | --- | --- | --- |
| accesos | 60 | 5 | 1 / 9 | 2 / 2 |
| pagos | 10 | 2 | 0 / 2 | 0 / 1 |
| cámaras | 30 | 1 | 0 / 1 | 0 / 1 |

Decidieron distinto en 13 alertas. En todos los tipos, la persona sola tarda 4 minutos por alerta. Con el agente, revisar lleva 3 minutos y el modelo cobra 10 créditos por alerta. El minuto vale 3 créditos, y cada escalada de más lleva 10 minutos.

Entregá:

- los aciertos de cada forma y los de cerrar todo;
- qué formas cumplen el criterio, renglón por renglón;
- de las 13, en cuántas acierta cada una, y en cuántas de las otras 87 se equivocan las dos;
- el costo por alerta de cada forma, con las escaladas de más;
- la decisión, con el dato que la sostiene;
- cuánto tendría que cobrar el modelo por alerta para que cuesten lo mismo, y qué seguirías mirando en ese caso;
- alguien escribe: «El agente es mejor: acierta 94 de 100». Corregí la frase.

**Para retomar:** guardá tu respuesta antes de abrir la solución.

## Salidas guardadas para la vía sin correr nada

Son de corridas reales, hechas el 27 de diciembre de 2026 en Linux con Python 3.14.4, con las cuentas de la solución y el criterio de Elsa: hasta 5 perdidos, ninguno de `descarga`, hasta 30 de más. Con otro criterio cambia solo la última parte de cada tabla.

**Parte 4.** Miralas recién ahí. `python3 correr.py 1`:

```text
Tanda 1: 200 alertas, 20 con un problema real

                    aciertos          perdidos  encontrados  de más
cerrar todo         180 (90,0 %)         20           0         0
regla fija          174 (87,0 %)          9          11        17
Elsa sola           169 (84,5 %)          5          15        26
Elsa con el agente  187 (93,5 %)          4          16         9

Por tipo de alerta, perdidos / de más
                         ingreso      correo    programa    descarga
alertas                       90          50          36          24
con un problema                8           6           4           2
cerrar todo                8 / 0       6 / 0       4 / 0       2 / 0
regla fija                 4 / 7       3 / 4       2 / 2       0 / 4
Elsa sola                 2 / 14       2 / 7       1 / 2       0 / 3
Elsa con el agente         1 / 4       0 / 3       1 / 2       2 / 0

Con tu criterio: hasta 5 perdidos, ninguno de descarga, hasta 30 de más
  cerrar todo         no cumple: pierde 20; pierde 2 de descarga
  regla fija          no cumple: pierde 9
  Elsa sola           cumple
  Elsa con el agente  no cumple: pierde 2 de descarga
```

`python3 correr.py 1 distintas`:

```text
Tanda 1: 200 alertas, 20 con un problema real

Elsa sola y Elsa con el agente decidieron distinto
  id     tipo      problema  sola     con el agente
  A-044  ingreso   no        escalar  cerrar
  A-049  ingreso   no        cerrar   escalar
  A-055  ingreso   si        cerrar   escalar
  A-069  ingreso   no        escalar  cerrar
  A-100  ingreso   no        escalar  cerrar
  A-108  ingreso   no        escalar  cerrar
  A-117  ingreso   no        escalar  cerrar
  A-123  ingreso   no        escalar  cerrar
  A-163  ingreso   no        escalar  cerrar
  A-165  ingreso   no        escalar  cerrar
  A-169  ingreso   no        escalar  cerrar
  A-188  ingreso   no        escalar  cerrar
  A-192  ingreso   no        escalar  cerrar
  A-198  ingreso   no        escalar  cerrar
  A-199  ingreso   no        cerrar   escalar
  A-014  correo    no        escalar  cerrar
  A-020  correo    no        escalar  cerrar
  A-046  correo    no        escalar  cerrar
  A-107  correo    no        escalar  cerrar
  A-127  correo    si        cerrar   escalar
  A-130  correo    no        escalar  cerrar
  A-151  correo    si        cerrar   escalar
  A-159  correo    no        cerrar   escalar
  A-166  correo    no        escalar  cerrar
  A-191  correo    no        cerrar   escalar
  A-075  descarga  si        escalar  cerrar
  A-086  descarga  no        escalar  cerrar
  A-146  descarga  si        escalar  cerrar
  A-158  descarga  no        escalar  cerrar
  A-190  descarga  no        escalar  cerrar
Son 30 de 200.
```

**Parte 5.** `python3 correr.py 1 costo`:

```text
Tanda 1: 200 alertas, 20 con un problema real

Créditos por alerta
                         ingreso      correo    programa    descarga       todas
cerrar todo                 0,00        0,00        0,00        0,00        0,00
regla fija                  7,78        8,00        5,56       16,67        8,50
Elsa sola                  45,56       54,00       20,56       72,50       46,40
Elsa con el agente         20,44       31,00       30,56       35,00       26,65
Esta cuenta no le pone precio a los problemas perdidos.
```

Mirá esta después de escribir tu reparto. `python3 correr.py 1 reparto`, con `ingreso` y `correo` para el agente, y `programa` y `descarga` para Elsa sola:

```text
Tanda 1: 200 alertas, 20 con un problema real

                    aciertos          perdidos  encontrados  de más
cerrar todo         180 (90,0 %)         20           0         0
regla fija          174 (87,0 %)          9          11        17
Elsa sola           169 (84,5 %)          5          15        26
Elsa con el agente  187 (93,5 %)          4          16         9
tu reparto          186 (93,0 %)          2          18        12

Por tipo de alerta, perdidos / de más
                         ingreso      correo    programa    descarga
alertas                       90          50          36          24
con un problema                8           6           4           2
cerrar todo                8 / 0       6 / 0       4 / 0       2 / 0
regla fija                 4 / 7       3 / 4       2 / 2       0 / 4
Elsa sola                 2 / 14       2 / 7       1 / 2       0 / 3
Elsa con el agente         1 / 4       0 / 3       1 / 2       2 / 0
tu reparto                 1 / 4       0 / 3       1 / 2       0 / 3

Con tu criterio: hasta 5 perdidos, ninguno de descarga, hasta 30 de más
  cerrar todo         no cumple: pierde 20; pierde 2 de descarga
  regla fija          no cumple: pierde 9
  Elsa sola           cumple
  Elsa con el agente  no cumple: pierde 2 de descarga
  tu reparto          cumple
```

**Parte 6.** `python3 correr.py 2`, con ese mismo reparto:

```text
Tanda 2: 200 alertas, 30 con un problema real

                    aciertos          perdidos  encontrados  de más
cerrar todo         170 (85,0 %)         30           0         0
regla fija          172 (86,0 %)         12          18        16
Elsa sola           182 (91,0 %)          3          27        15
Elsa con el agente  179 (89,5 %)         14          16         7
tu reparto          189 (94,5 %)          1          29        10

Por tipo de alerta, perdidos / de más
                         ingreso      correo    programa    descarga
alertas                       40          40          30          90
con un problema                5           5           4          16
cerrar todo                5 / 0       5 / 0       4 / 0      16 / 0
regla fija                 3 / 4       2 / 3       2 / 2       5 / 7
Elsa sola                  1 / 5       1 / 4       1 / 2       0 / 4
Elsa con el agente         0 / 2       0 / 2       1 / 2      13 / 1
tu reparto                 0 / 2       0 / 2       1 / 2       0 / 4

Con tu criterio: hasta 5 perdidos, ninguno de descarga, hasta 30 de más
  cerrar todo         no cumple: pierde 30; pierde 16 de descarga
  regla fija          no cumple: pierde 12; pierde 5 de descarga
  Elsa sola           cumple
  Elsa con el agente  no cumple: pierde 14; pierde 13 de descarga
  tu reparto          cumple
```

`python3 correr.py 2 costo`:

```text
Tanda 2: 200 alertas, 30 con un problema real

Créditos por alerta
                         ingreso      correo    programa    descarga       todas
cerrar todo                 0,00        0,00        0,00        0,00        0,00
regla fija                 10,00        7,50        6,67        7,78        8,00
Elsa sola                  42,50       50,00       21,67       64,44       50,75
Elsa con el agente         21,00       30,00       31,67       36,11       31,20
tu reparto                 21,00       30,00       21,67       64,44       42,45
Esta cuenta no le pone precio a los problemas perdidos.
```

> **Fuente:** las lecturas de la parte 1 son de Tsegai y Gao, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es), y de colaboradores de Wikipedia, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). El caso, los datos, los precios y el laboratorio son propios.
