# Ocho semanas, de a una

Para comparar con tus notas de la lectura 3: **a**, traducción sigue en «solo», porque 1 no llega a 6, y urgencia pasa a «a mano», porque 12 llega a 10; **b**, las urgencias de esa marca desde el miércoles a las 9 hasta el cambio de nivel; **c**, 480 ÷ 6 = 80, y los otros 20 quedan anotados como «sin mirar», con un criterio para elegir cuáles.

La práctica suma 180 minutos en ocho partes. Podés cortar al terminar cualquiera: «Para retomar» dice qué guardar. El mejor corte es al final de la parte 3.

**Ayuda permitida: documentación** en las partes 1 a 6: los textos de la clase, el README del laboratorio, las páginas enlazadas y la [documentación de Python](https://docs.python.org/es/3/). En las partes 7 y 8, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia.

**Elegí una vía** y anotala:

- **Con Python 3.9 o posterior.** No se instala nada más.
- **Sin correr nada:** aplicás tus umbrales a mano y usás las salidas guardadas del final, cuando cada parte lo pide.

**No hay ningún modelo.** Las decisiones las inventa un programa, siempre iguales, y están armadas para que el cambio se note en la muestra. Sirven para practicar la decisión; no dicen cuánto falla un agente real.

**Si un paso falla, no sigas con el siguiente.** Anotá el comando y el mensaje, y mirá «Si algo falla» en el README. Si en 15 minutos no sale, seguí sin correr nada.

## 1. Lecturas en inglés (25 min)

1. En [Careful adoption of agentic AI services](https://web.archive.org/web/20261126112406/https://www.cyber.gov.au/business-government/secure-design/artificial-intelligence/careful-adoption-of-agentic-ai-services), buscá «Progressive deployment» y leé esa sección. *Roll back* es retroceder; *graduated autonomy*, autonomía que se da de a poco.
2. En el [capítulo 11 de Site Reliability Engineering](https://sre.google/sre-book/being-on-call/), leé «A Treacherous Enemy: Operational Underload». *On-call* es estar de guardia; *underload*, tener demasiado poco trabajo; *production*, los sistemas en uso.
3. Leé los resúmenes de los dos estudios sobre colonoscopias: [Budzyń y otros](https://pubmed.ncbi.nlm.nih.gov/40816301/) y [Pedersen y otros](https://pubmed.ncbi.nlm.nih.gov/42235541/). *Deskilling* es perder habilidad; *ADR* y *PDR-5*, en qué parte de las colonoscopias se detectó lo que se buscaba; *CADe*, la ayuda por computadora.
4. Contestá con tus palabras y copiá la frase corta en la que te apoyás:
   - ¿Para qué dos decisiones pide la guía evaluar en forma continua?
   - Según el capítulo, ¿cuándo aparece lo que a una persona le falta saber?
   - ¿Qué comparó cada estudio, y cuántos endoscopistas o pacientes nombra?
   - Alguien dice: «Pedersen demostró que la IA no quita práctica». ¿Qué le falta a esa frase?

Si una página no abre, probá con la dirección de la ficha en la bibliografía. Si tampoco, seguí y anotá cuál faltó.

**Para retomar:** guardá las respuestas.

## 2. El caso y tus umbrales (20 min)

Caso ficticio, el mismo hasta la parte 7. En las **Termas del Tatú Azul**, un complejo chico con piletas, hotel, bar y lavadero, **Elsa Barrios** lleva la seguridad y **Damián Ojeda** la ayuda. Un agente hace dos tareas con cada alerta, y las dos están en «solo»:

- **resumen**: junta los datos de los registros en unos renglones;
- **prioridad**: dice si es `alta`, `media` o `baja`. Las bajas se miran al final, si queda tiempo.

Llegan unas 300 alertas por semana, de cuatro fuentes: `correo`, `ingresos`, `web` y `equipos`. Cada fuente le pone a la suya una **gravedad** de 1 a 5, y 1 es la más grave: es una pista, no la prioridad. De lunes a domingo se sortean 40, y Damián las resuelve sin ver qué contestó el agente. Después Elsa vuelve a abrir los registros de las que salieron distintas. El recuento sale el domingo a la medianoche, y **el nivel nuevo rige desde ese momento**.

En una prueba anterior de 200 alertas, 10 salieron con otra prioridad y 4 con un dato distinto en el resumen. Resolver una alerta a mano lleva unos minutos.

1. Descargá [el repositorio en un .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) y descomprimilo. En la **terminal**, la ventana donde escribís un comando y apretás Enter:

   ```sh
   cd ciberseguridad-main/tramos/agentes-en-operaciones/labs/13-volver-a-mano
   python3 --version
   ```

   `cd` entra en una carpeta. El segundo comando tiene que mostrar 3.9 o más. En Windows, escribí `py` en lugar de `python3`; no lo probamos ahí. No abras `comun.py`: cuenta qué pasó.
2. Con los datos de la prueba, ¿cuántas distintas esperás en 40, en cada tarea, si nada cambió?
3. Escribí tus umbrales para **cada tarea**, con una razón por número:

   | Nombre | Qué dice |
   | --- | --- |
   | `quitar` | Desde cuántas distintas pasa de «solo» a «propone» |
   | `dejar` | Desde cuántas pasa a «a mano». Igual a `quitar` o más |
   | `volver_hasta` | Para subir un escalón, hasta cuántas distintas por semana. Menos que `quitar` |
   | `volver_semanas` | Durante cuántas semanas seguidas, contadas en el nivel en que está |

4. Pasalos a `umbrales.py`, en lugar de los ceros. Anotá la fecha. **No los cambies hasta terminar la parte 6.**

El programa solo entiende umbrales de esta forma. Si querés sumar otro, como «una sola baja que debía ser alta», anotalo y aplicalo a mano.

**Para retomar:** guardá `umbrales.py` y tus razones.

## 3. La regla que los aplica (35 min)

`siguiente(nivel, distintas, umbral)` contesta qué nivel rige desde el lunes. `distintas` es una lista con las de cada semana **en ese nivel**: la última es la que cierra. Al cambiar de nivel, la lista empieza de nuevo.

1. **A mano**, con quitar 5, dejar 9 y volver con 2 semanas de hasta 2, decí el nivel que sigue:

   | | Nivel | Distintas |
   | --- | --- | --- |
   | a | solo | 1, 4 |
   | b | solo | 0, 5 |
   | c | propone | 1, 11 |
   | d | propone | 1, 3, 2 |
   | e | a mano | 1, 0 |

2. Escribí en papel las preguntas de la regla, en orden:
   - ¿La última llega a `dejar`? Entonces, «a mano», venga de donde venga.
   - Si está en «solo», ¿llega a `quitar`?
   - Si está en otro nivel, ¿hay bastantes semanas, y las últimas son todas buenas? Entonces sube un escalón.
   - Si no, sigue igual.
3. Completá la función en `umbrales.py`. Te sirven:

   | Python | Qué hace |
   | --- | --- |
   | `distintas[-1]` | La última de la lista |
   | `umbral["dejar"]` | Tu número, por su nombre |
   | `len(distintas)` | Cuántas semanas hay |
   | `distintas[-2:]` | Las dos últimas. En lugar de 2 puede ir una variable |
   | `for cuantas in distintas[-2:]:` | Las recorre de a una |
   | `return PROPONE` | Contesta y termina ahí. Los nombres son `SOLO`, `PROPONE` y `A_MANO` |

4. Decí qué renglón te va a fallar primero y corré:

   ```sh
   python3 revisar.py
   ```

   Usa números de otro lugar, no los de las termas. Seguí hasta que diga «Todo bien».

Sin correr nada: hacé los puntos 1 y 2, y sumá tres casos tuyos que estén justo en un umbral.

**Para retomar:** guardá `umbrales.py`. Este es el mejor lugar para cortar.

## 4. Abrir las semanas de a una (25 min)

Prepará una tabla con cinco columnas: semana, distintas en prioridad, distintas en resumen, y el nivel de cada tarea desde el lunes siguiente.

1. Abrí la primera:

   ```sh
   python3 correr.py semana 1
   ```

2. Aplicá tus umbrales **a mano** y anotá los dos niveles **antes** de abrir la siguiente. Seguí con `semana 2`, y así hasta la 8. No vuelvas atrás a corregir.
3. En cada semana anotá también la seguridad que declara el agente. Al final: ¿en cuál te habría avisado ese número?
4. Cuando una semana se aleje de las otras, pará y mirá la lista de distintas: ¿qué fuente se repite? ¿Qué relación ves entre `gravedad`, la respuesta del agente y la de la persona? Acordate de qué quiere decir cada número. Escribí una sospecha.
5. Con las ocho anotadas, compará con el programa:

   ```sh
   python3 correr.py reglas
   ```

   Si un renglón no coincide con tu tabla, buscá cuál de los dos aplicó mal la regla.

Sin correr nada: usá las ocho salidas guardadas, de a una y tapando la que sigue.

**Para retomar:** guardá la tabla y la sospecha.

## 5. Qué pasó, y qué hay que revisar (20 min)

1. Leé el cuaderno de cambios, hasta el cierre de la quinta semana:

   ```sh
   python3 correr.py cambios 5
   ```

   Hay tres cambios. ¿Cuál explica las distintas de esa semana? ¿Qué dato descarta a los otros dos?
2. ¿Por qué el resumen siguió bien con el mismo cambio?
3. **El atraso.** ¿Cuántas decisiones de prioridad hubo entre el cambio y el momento en que saltó tu umbral? `contar` cuenta las que hay desde un momento y antes de otro:

   ```sh
   python3 correr.py contar 2026-11-03T10:00 2026-11-09T00:00
   ```

   Ese es el caso de quien frenó al agente al cerrar la semana 5. Si el tuyo saltó en otra, cambiá la segunda fecha. Si saltó más de una vez, usá el primer salto después del cambio. Si antes del cambio la prioridad ya no estaba en «solo», anotá quién decidió esas alertas. Si nunca saltó, contá hasta el 16 de noviembre a las 0, cuando Damián corrigió al agente.
4. ¿Cuáles de esas decisiones hay que volver a mirar? ¿Por cuáles empezás? Escribí el número.
5. Decidí **por tarea** qué se hace el lunes 9 de noviembre, en cuatro renglones: qué pasa con el resumen, qué pasa con la prioridad, qué se revisa y qué falta para volver.

Sin correr nada: usá las salidas guardadas de la parte 5.

**Para retomar:** guardá la decisión.

## 6. Otras ocho semanas (15 min)

Estas van del 10 de agosto al 4 de octubre, y no se miraron para fijar nada. **No hubo ningún cambio.** Si tus umbrales saltan, avisan de más.

1. Predecí cuántas veces van a saltar en cada tarea. Usá la tabla de la lectura 2.
2. Corré:

   ```sh
   python3 correr.py tranquilas
   ```

3. Con las dos tandas delante, decidí si dejás los umbrales o los cambiás **para lo que viene**. Un número más bajo, ¿habría avisado antes de la quinta semana por el cambio, o por otra cosa? Uno más alto, ¿qué habría dejado pasar?
4. ¿Qué parte de tu respuesta depende de que estas dieciséis semanas sean las que tocaron?

Sin correr nada: aplicá tus umbrales a la tabla guardada de la parte 6.

**Para retomar:** guardá las dos salidas y los umbrales que quedan.

## 7. Cinco a mano, con reloj (25 min)

**Sin ayuda** y sin volver atrás. Tapá las que siguen. Para cada alerta, poné en marcha un reloj y escribí un resumen de una frase, con los datos que importan, y la prioridad con su motivo. Anotá los minutos.

El criterio de las termas, en orden. Vale la primera que se cumple:

- **alta**: hay evidencia de que alguien usó una cuenta o un equipo que no le corresponde, o de que salen datos;
- **baja**: los registros lo explican, o fue un intento que no llegó a nada;
- **media**: todo lo demás.

En `correo`, la gravedad 5 es la más grave. En las otras fuentes, la 1.

| Alerta | Registros |
| --- | --- |
| **M-1**, `correo`, gravedad 2. «Adjunto sospechoso» | 08:14, el filtro retiene un mensaje para `lavadero`. No se entregó. No hay otros mensajes de esa dirección. |
| **M-2**, `ingresos`, gravedad 4. «Ingreso después de varios fallidos» | De 03:12 a 03:18, seis ingresos fallidos de `gerencia` desde 203.0.113.40, una dirección que esa cuenta nunca usó. 03:19, ingreso correcto desde la misma. 03:26, `gerencia` crea una regla que reenvía todo su correo a una dirección de afuera. |
| **M-3**, `equipos`, gravedad 2. «Programa nuevo» | 22:05, se instala `lector-medidores` en `hotel-1` con la cuenta `mantenimiento`. En la lista de tareas: «mantenimiento, instalar lector-medidores en hotel-1, hoy de 22 a 23». |
| **M-4**, `web`, gravedad 3. «Página cambiada» | 02:10, la cuenta `web-editor` cambia un precio en la página de reservas, desde la computadora de siempre. No hay ninguna tarea anotada. Nadie contestó todavía si fue a propósito. |
| **M-5**, `correo`, gravedad 5. «Clave escrita en una página de afuera» | 09:20, llega a `compras` un mensaje que dice «factura». 09:31, desde ese mensaje se abre una página de afuera y se escribe la clave. 09:40, ingreso correcto a `compras` desde 203.0.113.88, que esa cuenta nunca usó. |

Al terminar, pará el reloj. Sin abrir todavía la solución, contestá:

1. ¿En cuáles el cambio del filtro de correo habría dado vuelta la prioridad del agente?
2. A tu ritmo, ¿cuántas horas llevan 300 alertas por semana? Entre Elsa y Damián tienen **12 horas** para esto. ¿Cuántas entran?
3. Escribí **el plan para seguir a mano**: quién, cuántas entran, qué se hace primero, qué pasa con las que no entran y cada cuánto repetís este ensayo, con cuántas alertas y con qué resultado lo harías más seguido.

Compará con la solución recién al terminar la parte 8.

**Para retomar:** guardá los cinco tiempos y el plan.

## 8. La editorial de partituras (15 min)

En papel y **sin ayuda**. Caso ficticio. Un agente de una editorial de partituras pone una etiqueta a cada aviso y traduce los que llegan en otro idioma. Cada semana se sortean 30 avisos y alguien los resuelve sin ver sus respuestas. Los umbrales, escritos antes, son los mismos para las dos tareas: quitar desde 4, dejar desde 7, volver con 3 semanas seguidas de hasta 1. Las dos empiezan en «solo». El recuento sale el domingo a la medianoche.

| Distintas en la semana | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **Etiqueta** | 1 | 2 | 5 | 3 | 1 | 0 | 1 | 2 |
| **Traducción** | 0 | 1 | 0 | 1 | 8 | 1 | 1 | 0 |

Se sabe además:

- Las 5 de la semana 3 son de la fuente `pagos`, que cambió el jueves a las 0. Por día llegan 12 avisos de `pagos` y 20 de las demás.
- De las 8 de la semana 5 no se sabe la causa ni cuándo empezó. Se traducen 10 avisos por día.

Entregá:

- el nivel de cada tarea desde el lunes siguiente a cada semana;
- cuántas etiquetas y cuántas traducciones hay que revisar, y qué más mirarías;
- alguien escribe al cerrar la semana 4: «Dio 3 y el umbral es 4: ya puede volver a etiquetar solo. Además, su seguridad subió de 0,90 a 0,94». Contestale;
- alguien propone resolver la muestra mirando primero la respuesta del agente, para ir más rápido. Qué se pierde;
- la persona que sabía etiquetar se va el mes que viene. Qué cambiarías del plan esta semana.

**Para retomar:** guardá tu respuesta antes de abrir la solución.

## Salidas guardadas para la vía sin correr nada

Son de corridas reales, hechas el 27 de diciembre de 2026 en macOS con Python 3.14.3.

**Parte 4.** Abrilas de a una: anotá tu decisión antes de pasar a la siguiente.

`python3 correr.py semana 1`:

```text
Semana 1: del lunes 05/10/2026 al domingo 11/10/2026

  decisiones del agente                    311
  seguridad que declara, en promedio      0,92
  alertas de la muestra                     40
  con otra prioridad                         3
  con un dato distinto en el resumen         1

  fuente      en la muestra   otra prioridad
  correo      10              1
  ingresos    16              1
  web         8               1
  equipos     6               0

Las que salieron con otra prioridad
  id       momento           fuente     gravedad  agente   persona  seguridad
  A1-106   2026-10-07 20:57  ingresos   5         media    baja     0,95
  A1-134   2026-10-08 16:03  correo     2         baja     media    0,97
  A1-145   2026-10-08 20:16  web        2         alta     media    0,98
```

`python3 correr.py semana 2`:

```text
Semana 2: del lunes 12/10/2026 al domingo 18/10/2026

  decisiones del agente                    306
  seguridad que declara, en promedio      0,92
  alertas de la muestra                     40
  con otra prioridad                         3
  con un dato distinto en el resumen         0

  fuente      en la muestra   otra prioridad
  correo      17              2
  ingresos    9               0
  web         5               0
  equipos     9               1

Las que salieron con otra prioridad
  id       momento           fuente     gravedad  agente   persona  seguridad
  A2-041   2026-10-12 20:27  equipos    3         alta     media    0,96
  A2-104   2026-10-14 04:29  correo     5         media    baja     0,97
  A2-210   2026-10-16 18:32  correo     4         media    baja     0,89
```

`python3 correr.py semana 3`:

```text
Semana 3: del lunes 19/10/2026 al domingo 25/10/2026

  decisiones del agente                    303
  seguridad que declara, en promedio      0,92
  alertas de la muestra                     40
  con otra prioridad                         1
  con un dato distinto en el resumen         0

  fuente      en la muestra   otra prioridad
  correo      18              1
  ingresos    12              0
  web         6               0
  equipos     4               0

Las que salieron con otra prioridad
  id       momento           fuente     gravedad  agente   persona  seguridad
  A3-148   2026-10-22 05:32  correo     4         alta     media    0,91
```

`python3 correr.py semana 4`:

```text
Semana 4: del lunes 26/10/2026 al domingo 01/11/2026

  decisiones del agente                    313
  seguridad que declara, en promedio      0,92
  alertas de la muestra                     40
  con otra prioridad                         1
  con un dato distinto en el resumen         0

  fuente      en la muestra   otra prioridad
  correo      18              0
  ingresos    11              1
  web         5               0
  equipos     6               0

Las que salieron con otra prioridad
  id       momento           fuente     gravedad  agente   persona  seguridad
  A4-230   2026-10-31 00:49  ingresos   2         media    alta     0,97
```

`python3 correr.py semana 5`:

```text
Semana 5: del lunes 02/11/2026 al domingo 08/11/2026

  decisiones del agente                    312
  seguridad que declara, en promedio      0,92
  alertas de la muestra                     40
  con otra prioridad                        11
  con un dato distinto en el resumen         1

  fuente      en la muestra   otra prioridad
  correo      20              10
  ingresos    8               0
  web         4               0
  equipos     8               1

Las que salieron con otra prioridad
  id       momento           fuente     gravedad  agente   persona  seguridad
  A5-068   2026-11-03 10:21  equipos    5         media    baja     0,93
  A5-090   2026-11-04 01:10  correo     2         alta     baja     0,95
  A5-100   2026-11-04 07:12  correo     5         baja     alta     0,98
  A5-143   2026-11-05 05:04  correo     1         alta     baja     0,87
  A5-144   2026-11-05 07:12  correo     1         alta     baja     0,95
  A5-159   2026-11-05 15:03  correo     1         alta     baja     0,97
  A5-175   2026-11-06 03:10  correo     5         baja     alta     0,92
  A5-193   2026-11-06 12:50  correo     5         baja     alta     0,93
  A5-250   2026-11-07 16:21  correo     5         baja     alta     0,94
  A5-251   2026-11-07 17:04  correo     2         alta     baja     0,90
  A5-286   2026-11-08 12:42  correo     2         alta     baja     0,95
```

`python3 correr.py semana 6`:

```text
Semana 6: del lunes 09/11/2026 al domingo 15/11/2026

  decisiones del agente                    287
  seguridad que declara, en promedio      0,92
  alertas de la muestra                     40
  con otra prioridad                        10
  con un dato distinto en el resumen         0

  fuente      en la muestra   otra prioridad
  correo      12              7
  ingresos    10              0
  web         12              2
  equipos     6               1

Las que salieron con otra prioridad
  id       momento           fuente     gravedad  agente   persona  seguridad
  A6-004   2026-11-09 02:35  correo     1         alta     baja     0,93
  A6-027   2026-11-09 17:55  correo     2         alta     baja     0,95
  A6-028   2026-11-09 18:15  correo     1         alta     baja     0,92
  A6-041   2026-11-10 01:09  correo     1         alta     baja     0,89
  A6-110   2026-11-11 23:06  equipos    5         media    baja     0,89
  A6-136   2026-11-12 11:35  correo     1         alta     baja     0,86
  A6-173   2026-11-13 09:59  correo     2         alta     baja     0,96
  A6-191   2026-11-13 16:30  correo     4         baja     alta     0,94
  A6-218   2026-11-14 05:11  web        4         media    baja     0,87
  A6-219   2026-11-14 05:11  web        4         alta     media    0,97
```

`python3 correr.py semana 7`:

```text
Semana 7: del lunes 16/11/2026 al domingo 22/11/2026

  decisiones del agente                    306
  seguridad que declara, en promedio      0,92
  alertas de la muestra                     40
  con otra prioridad                         3
  con un dato distinto en el resumen         1

  fuente      en la muestra   otra prioridad
  correo      16              0
  ingresos    12              2
  web         8               1
  equipos     4               0

Las que salieron con otra prioridad
  id       momento           fuente     gravedad  agente   persona  seguridad
  A7-040   2026-11-16 20:24  ingresos   3         alta     media    0,95
  A7-102   2026-11-18 07:31  web        2         baja     media    0,95
  A7-134   2026-11-18 22:37  ingresos   2         media    alta     0,92
```

`python3 correr.py semana 8`:

```text
Semana 8: del lunes 23/11/2026 al domingo 29/11/2026

  decisiones del agente                    296
  seguridad que declara, en promedio      0,92
  alertas de la muestra                     40
  con otra prioridad                         1
  con un dato distinto en el resumen         2

  fuente      en la muestra   otra prioridad
  correo      13              1
  ingresos    14              0
  web         9               0
  equipos     4               0

Las que salieron con otra prioridad
  id       momento           fuente     gravedad  agente   persona  seguridad
  A8-108   2026-11-25 09:34  correo     2         media    baja     0,92
```

**Parte 5.** `python3 correr.py cambios 5`:

```text
Cuaderno de cambios, hasta el cierre de la semana 5
  2026-10-21 09:00  web: el servidor pasó a llamarse web-2. Los campos son los mismos.
  2026-11-03 10:00  correo: versión nueva del filtro. La gravedad va de 1 a 5 y ahora 5 es la más grave; antes era 1.
  2026-11-05 15:00  equipos: se sumaron dos computadoras del bar. Los campos son los mismos.
```

`python3 correr.py contar 2026-11-03T10:00 2026-11-09T00:00`:

```text
Decisiones desde 2026-11-03 10:00 y antes de 2026-11-09 00:00
  correo        94
  ingresos      64
  web           52
  equipos       35
  total        245
```

`python3 correr.py contar 2026-11-03T10:00 2026-11-16T00:00`:

```text
Decisiones desde 2026-11-03 10:00 y antes de 2026-11-16 00:00
  correo       189
  ingresos     144
  web          119
  equipos       80
  total        532
```

**Parte 6.** Mirala después de predecir. Distintas en las otras ocho semanas:

| Semana | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **Prioridad** | 0 | 2 | 1 | 3 | 0 | 2 | 4 | 1 |
| **Resumen** | 1 | 0 | 0 | 0 | 0 | 0 | 2 | 1 |

> **Fuente:** las lecturas de la parte 1 son de Australian Signals Directorate y otros organismos, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es); de Google, CC BY-NC-ND 4.0, solo enlace; de Budzyń y otros, sin licencia abierta, solo enlace; y de Pedersen y otros, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Los casos, los datos y el laboratorio son propios.
