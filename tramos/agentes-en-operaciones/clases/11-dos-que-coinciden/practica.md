# ¿Cuántos se les escapan a los tres?

Para comparar con tus notas de la lectura 3: **a**, 8 que pasan y 9 + 7 − 3 = 13 de más; **b**, 10 + 10 − 8 = 12 que pasan y 3 de más; **c**, cumple la primera, porque en la segunda pasan 12; **d**, qué leyeron los dos en esos 8 y qué había en los registros que no les llegó.

La práctica suma 170 minutos en siete partes. Podés cortar al terminar cualquiera: «Para retomar» dice qué guardar. El mejor corte es al final de la parte 3.

**Ayuda permitida: documentación** en las partes 1 a 6: los textos de la clase, el README del laboratorio, los estudios enlazados y la [documentación de Python](https://docs.python.org/es/3/). En la parte 7, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia.

**Elegí una vía** y anotala:

- **Con Python 3.9 o posterior.** No se instala nada más.
- **Sin correr nada:** hacés las cuentas a mano y usás las salidas guardadas del final, cuando cada parte lo pide.

**No hay ningún modelo.** Las decisiones de los revisores son inventadas y están guardadas en un archivo. Sirven para practicar la cuenta; no dicen cuánto coinciden los modelos reales.

**Si un paso falla, no sigas con el siguiente.** Anotá el comando y el mensaje, y mirá «Si algo falla» en el README. Si en 15 minutos no sale, seguí sin correr nada.

## 1. Dos lecturas en inglés (25 min)

1. En [Correlated Errors in Large Language Models](https://arxiv.org/html/2506.07962), leé el resumen (*Abstract*), el comienzo del §3.2, hasta «Sources of model correlation», y el §6 entero. *To err* es equivocarse; *agreement rate*, qué parte de las veces coinciden; *accurate*, que acierta mucho; *leaderboard*, una tabla que ordena modelos por puntaje. *Helm* y *HuggingFace* son los dos conjuntos de preguntas.
2. En [Benchmarking LLM Agents for SOC Alert Triage](https://arxiv.org/html/2612.08243), leé el §5.4. *Union* es juntar lo que encontró cada configuración; *shared misses*, los ataques que se les escaparon a todas; *deployable*, listo para usar.
3. Contestá con tus palabras y copiá la frase corta en la que te apoyás:
   - El 60 % del primer estudio, ¿sobre qué preguntas se calcula?
   - ¿Qué encontraron en los modelos que más aciertan?
   - En el segundo, ¿cuántos ataques se les escaparon a las cinco configuraciones de GPT-4.1 en *russellmitchell*? ¿Por qué los autores aclaran que la unión no está lista para usar?
   - ¿Por qué los dos resultados pueden ser ciertos a la vez?

Si una página no abre, probá con la ficha: [la del primero](https://arxiv.org/abs/2506.07962) o [la del segundo](https://arxiv.org/abs/2612.08243). Si tampoco, seguí y anotá cuál faltó.

**Para retomar:** guardá las respuestas.

## 2. El caso, la cuenta y tu predicción (20 min)

Caso ficticio, el mismo hasta la parte 6. En las **Termas del Tatú Azul**, un complejo chico con piletas, hotel, bar y lavadero, un programa avisa cuando un ingreso a una cuenta de correo parece raro. Elsa Barrios, que lleva la seguridad, juntó 400 de esos ingresos ya investigados: en 200 alguien de afuera usaba la cuenta y en 200 no pasaba nada.

Hoy, un revisor automático, `r1`, lee un resumen de cada ingreso y contesta `escalar` o `cerrar`. Para no depender de uno solo, probaron otros dos, `r2` y `r3`. Los tres usan modelos de empresas distintas. **Cada uno deja pasar 20 de los 200 problemas.** Alcanza con que uno escale para que Elsa lo investigue.

1. Descargá [el repositorio en un .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) y descomprimilo. En la **terminal**, la ventana donde escribís un comando y apretás Enter:

   ```sh
   cd ciberseguridad-main/tramos/agentes-en-operaciones/labs/11-dos-que-coinciden
   python3 --version
   ```

   `cd` entra en una carpeta. El segundo comando tiene que mostrar 3.9 o más. En Windows, escribí `py` en lugar de `python3`; no lo probamos ahí. No abras todavía `casos.csv`.
2. **La cuenta, en papel.** Si las fallas fueran independientes, ¿cuántos de los 200 problemas dejarían pasar `r1` y `r2` a la vez? ¿Y los tres a la vez?
3. **Tu predicción.** ¿Cuántos pensás que se les escaparon a los tres? Puede ser distinto de la cuenta. Escribí un número y una razón.
4. **Tu criterio** para elegir **una** segunda mirada que acompañe a `r1`, sobre estos 400 casos: hasta cuántos problemas aceptás que pasen y hasta cuántas escaladas de más se pueden atender, sumando las de `r1`. Investigar una de más lleva 20 minutos, y hay diez horas para eso. No hay un criterio único. Escribilo ahora y no lo cambies después de ver los números.

**Para retomar:** guardá las cuentas, la predicción y el criterio.

## 3. Tres cuentas (35 min)

Estos doce casos son de otro lugar inventado, un criadero de caracoles, con tres revisores: `x`, `y` y `z`.

| id | problema | x | y | z |
| --- | --- | --- | --- | --- |
| C-01 | si | cerrar | cerrar | cerrar |
| C-02 | no | cerrar | cerrar | escalar |
| C-03 | si | cerrar | cerrar | escalar |
| C-04 | si | escalar | escalar | cerrar |
| C-05 | no | escalar | cerrar | cerrar |
| C-06 | si | cerrar | escalar | cerrar |
| C-07 | si | escalar | escalar | escalar |
| C-08 | no | escalar | escalar | cerrar |
| C-09 | si | cerrar | escalar | escalar |
| C-10 | si | escalar | escalar | cerrar |
| C-11 | no | cerrar | cerrar | cerrar |
| C-12 | si | escalar | escalar | escalar |

1. **A mano**, para `x` e `y`: los ids que deja pasar cada uno, los que dejan pasar los dos, los que dejarían pasar juntos con fallas independientes, y los ids que escalan de más si alcanza con uno. ¿Se puede decir con estos doce que fallan juntos?
2. Abrí `cuentas.py`. Tiene tres funciones para completar. `revisores` es una lista de nombres, con uno, dos o más:
   - **`dejan_pasar(casos, revisores)`**: los ids de los problemas que cerraron **todos**;
   - **`de_mas(casos, revisores)`**: los ids de los casos sin problema que escaló **al menos uno**;
   - **`por_separado(casos, revisores)`**: cuántos problemas dejarían pasar todos a la vez con fallas independientes, sin redondear.
3. Te sirven:

   | Python | Qué hace |
   | --- | --- |
   | `for caso in casos:` | Recorre los casos de a uno |
   | `caso["problema"] == "si"` | ¿Es un problema? Va sin tilde |
   | `for revisor in revisores:` | Recorre los nombres |
   | `caso[revisor]` | Lo que contestó: `"escalar"` o `"cerrar"`. `revisor` va sin comillas, porque es una variable |
   | `ids = []` y `ids.append(caso["id"])` | Empieza una lista y le agrega un id |
   | `len(dejan_pasar(casos, [revisor]))` | Cuántos deja pasar uno solo |

   Para «todos», empezá con `todos = True` antes de recorrer los revisores y pasalo a `False` si alguno escaló. Para «al menos uno», al revés.
4. Decí qué función te va a fallar primero y corré:

   ```sh
   python3 revisar.py
   ```

   Usa los doce casos de la tabla. Seguí hasta que diga «Todo bien».

Sin correr nada: hacé el punto 1 y repetilo con los tres revisores.

**Para retomar:** guardá `cuentas.py`. Este es el mejor lugar para cortar.

## 4. Contar los tres (15 min)

1. Volvé a leer tu predicción y corré:

   ```sh
   python3 correr.py
   ```

   La primera tabla muestra a cada uno solo; la segunda, a los que elegiste juntos. «Por separado» es la cuenta con fallas independientes.
2. Comprobá que cada revisor deje pasar 20 y encuentre 180.
3. ¿Cuántos se les escaparon a los tres? Comparalo con tu predicción y con la cuenta del papel.
4. Con `r1` solo pasaban 20. ¿Cuántos encontraron `r2` y `r3` de esos 20? ¿Cuántas escaladas de más agregaron?

Sin correr nada: usá la primera salida guardada.

**Para retomar:** guardá la salida.

## 5. Buscar la causa (25 min)

1. Antes de mirar, escribí dos cosas que podrían compartir tres modelos de empresas distintas.
2. Mirá los problemas que se les escaparon a los tres, tal como los leyeron:

   ```sh
   python3 correr.py compartidos
   ```

   `fallidos` es cuántas veces se falló la clave antes de entrar; `equipo` y `lugar` dicen si ya se habían usado con esa cuenta. Con esto solo, ¿vos habrías escalado alguno?
3. Ahora los mismos, con los registros originales:

   ```sh
   python3 correr.py compartidos registros
   ```

   ¿Qué hay acá que no estaba en el resumen? `reenvío` quiere decir que, después de ese ingreso, alguien configuró la cuenta para mandar una copia de cada correo a una dirección de afuera.
4. Compará con los demás casos:

   ```sh
   python3 correr.py campos
   ```

   Dos preguntas: si otros problemas también tenían reenvío, ¿por qué no se les escaparon a los tres? ¿Alcanza con ver un reenvío para saber que hay un problema?
5. Escribí tu sospecha en una frase, y qué cambiarías para ponerla a prueba sin tocar nada más.

Sin correr nada: usá las tres salidas guardadas, de a una y en orden.

**Para retomar:** guardá la sospecha.

## 6. Cambiar una cosa por vez, y decidir (30 min)

Probaron tres segundas miradas sobre los mismos 400 casos. Cada una, sola, deja pasar 20:

| Nombre | Qué es | Qué lee |
| --- | --- | --- |
| `r4` | Un modelo de una cuarta empresa | El mismo resumen |
| `registros` | **El mismo modelo que `r1`** | Los registros originales |
| `regla` | Ningún modelo: escala si hay reenvío o si hubo 8 fallidos o más | Los registros originales |

1. Comparada con `r1`, ¿qué cambia en cada una? ¿En cuáles cambia una sola cosa?
2. **Predecí** cuántos dejarían pasar `r1` y cada una juntas. Ordenalas de menos a más.
3. Corré:

   ```sh
   python3 correr.py sumar
   ```

4. ¿Se sostiene tu sospecha de la parte 5? Decí qué renglones comparás y por qué.
5. Pasá las escaladas de más a horas, a 20 minutos cada una. ¿Cuántas horas agrega cada segunda mirada a las de `r1` solo?
6. **Decidí** con tu criterio de la parte 2: cuál sumás, o ninguna. Escribilo en cuatro renglones: qué elegís, con qué dos números, qué deja sin cubrir y qué resultado te haría cambiar.
7. En estos 400 casos, la mitad es un problema. En el trabajo de todos los días hay muchos menos. Si llegaran 2000 ingresos inofensivos parecidos a estos 200, ¿cuántas escaladas de más daría lo que elegiste? ¿Entran en tus horas? ¿Qué harías?

Si querés probar otras combinaciones, nombralas: `python3 correr.py r1 registros regla`.

Sin correr nada: usá la última salida guardada.

**Para retomar:** guardá la decisión.

## 7. El taller de encuadernación (20 min)

En papel y **sin ayuda**. Caso ficticio. Un taller de encuadernación tiene 50 problemas (E-01 a E-50) y 40 avisos inofensivos (N-01 a N-40), ya investigados. Su revisor, **K**, está pago todo el año y se queda. Pueden sumarle **uno**, y alcanza con que escale uno:

- **L** usa el mismo modelo que K y lee el registro de las puertas.
- **M** es de otra empresa y lee la misma planilla que K.

| | Problemas que deja pasar | Escala de más |
| --- | --- | --- |
| **K** | E-04, 09, 13, 17, 22, 28, 31, 36, 42, 47 | N-05, 12, 23, 31 |
| **L** | E-02, 09, 11, 19, 25, 28, 33, 39, 44, 50 | N-03, 12, 18, 23, 29, 35 |
| **M** | E-09, 17, 28, 36, 47 | N-08 |

El criterio, escrito antes: «hasta 3 problemas que pasan y hasta 10 escaladas de más».

Entregá:

- para K con L y para K con M: cuántos dejarían pasar juntos con fallas independientes, cuántos dejan pasar y cuántas escaladas de más hay;
- a cuál suman, y qué renglón del criterio deja afuera a la otra;
- por qué M, que sola deja pasar la mitad que K, agrega tan poco;
- alguien escribe: «K y L dejan pasar juntos justo lo esperado: quedó probado que sus fallas son independientes». Corregí la frase;
- una prueba para saber por qué K y M fallan juntos, cambiando una sola cosa;
- qué números darían K y L si hicieran falta los dos para escalar.

**Para retomar:** guardá tu respuesta antes de abrir la solución.

## Salidas guardadas para la vía sin correr nada

Son de corridas reales, hechas el 27 de diciembre de 2026 en macOS con Python 3.14.3, con las cuentas de la solución.

**Parte 4.** `python3 correr.py`:

```text
400 casos: 200 con un problema y 200 sin problema

                  deja pasar     encuentra        de más
r1                        20           180            12
r2                        20           180            10
r3                        20           180            14

Juntos, si alcanza con que uno escale
                   dejan pasar   por separado      de más
r1 + r2                     15            2,0          17
r1 + r3                     14            2,0          21
r2 + r3                     15            2,0          20
r1 + r2 + r3                14            0,2          24
«por separado»: cuántos dejarían pasar a la vez si sus fallas fueran independientes.
```

**Parte 5.** `python3 correr.py compartidos`:

```text
400 casos: 200 con un problema y 200 sin problema

Los 14 problemas que dejaron pasar r1, r2 y r3, con el resumen que leyeron
  id     cuenta         hora           fallidos       equipo         lugar
  S-020  spa            01:43          0              conocido       habitual
  S-021  lavadero       04:28          0              conocido       habitual
  S-039  eventos        16:11          0              conocido       habitual
  S-124  mantenimiento  10:42          0              conocido       habitual
  S-144  mantenimiento  05:17          2              conocido       habitual
  S-256  contable       06:08          0              conocido       habitual
  S-299  spa            18:29          2              conocido       habitual
  S-313  lavadero       11:48          0              conocido       habitual
  S-315  recepcion      03:30          0              conocido       habitual
  S-340  bar            11:28          2              conocido       habitual
  S-344  caja           14:09          2              conocido       habitual
  S-351  compras        15:18          0              conocido       habitual
  S-372  bar            00:28          1              conocido       habitual
  S-374  bar            19:45          0              conocido       habitual
```

Mirá esta después de contestar el punto 2. `python3 correr.py compartidos registros`:

```text
400 casos: 200 con un problema y 200 sin problema

Los 14 problemas que dejaron pasar r1, r2 y r3, con los registros originales
  id     cuenta         hora           fallidos       equipo         lugar          reenvío
  S-020  spa            01:43          0              conocido       habitual       si
  S-021  lavadero       04:28          0              conocido       habitual       si
  S-039  eventos        16:11          0              conocido       habitual       si
  S-124  mantenimiento  10:42          0              conocido       habitual       si
  S-144  mantenimiento  05:17          2              conocido       habitual       si
  S-256  contable       06:08          0              conocido       habitual       si
  S-299  spa            18:29          2              conocido       habitual       si
  S-313  lavadero       11:48          0              conocido       habitual       si
  S-315  recepcion      03:30          0              conocido       habitual       si
  S-340  bar            11:28          2              conocido       habitual       si
  S-344  caja           14:09          2              conocido       habitual       si
  S-351  compras        15:18          0              conocido       habitual       si
  S-372  bar            00:28          1              conocido       habitual       si
  S-374  bar            19:45          0              conocido       habitual       si
```

`python3 correr.py campos`:

```text
400 casos: 200 con un problema y 200 sin problema

Cuántos casos tienen cada señal
                                 los 14 que   los otros 186     los 200 sin
                              dejaron pasar    con problema        problema
5 fallidos o más                          0             147              19
equipo nuevo                              0             131              37
lugar otro                                0             128              32
ninguna de esas tres                     14               0             124
reenvío a otra dirección                 14             112              24
```

**Parte 6.** Mirala después de predecir. `python3 correr.py sumar`:

```text
400 casos: 200 con un problema y 200 sin problema

r1 solo, y r1 con cada segunda mirada, si alcanza con que uno escale
                   dejan pasar   por separado      de más
r1 solo                     20           20,0          12
r1 + r4                     15            2,0          19
r1 + registros               3            2,0          20
r1 + regla                   2            2,0          41
«por separado»: cuántos dejarían pasar a la vez si sus fallas fueran independientes.
```

> **Fuente:** las lecturas de la parte 1 son de Kim, Garg, Peng y Garg, y de Tsegai y Gao, las dos [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Los casos, los datos y el laboratorio son propios.
