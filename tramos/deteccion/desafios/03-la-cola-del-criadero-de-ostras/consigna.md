En un criadero de ostras sonaron 26 alertas en tres días, y quien atiende ya no las mira. Les sumás contexto, las juntás en casos, las ordenás y decidís qué hace cada regla para que nadie reciba más de dos por turno. Después comprobás que los cuatro casos que importaban no se hayan perdido.

<!-- con-niveles
**Si hiciste solo las clases esenciales, hay una versión más corta.** La parte 1 usa la clase 9, y la 3 y la 4 usan la 11. Son para profundizar: podés saltearlas. Hacé la 2, que es la del objetivo 2, y sacá los datos del equipo y de los cambios de los papeles del caso.
-->

- **Qué bajás.** Cuatro archivos. **No abras `despues.csv` hasta la parte 3:** cuenta lo que se supo una semana más tarde.<!-- con-niveles  Para la versión esencial alcanza con `alertas.csv` y `papeles.txt`.-->
- **Ayuda permitida: documentación.** Valen las lecturas de las clases y la documentación de [Python](https://docs.python.org/es/3/howto/sorting.html). El asistente es optativo y entra recién cuando terminaste.
- **Dónde se hace.** En papel, en una planilla o con Python 3.9 o posterior. No se instala nada.
- **A tu ritmo.** Podés cortar al terminar cualquier parte y no hay límite de intentos.

## El caso

Caso ficticio. En el criadero trabajan Casilda, Evaristo y Wanda, con las cuentas `casilda`, `evaristo` y `wanda`. Hay tres programas: `respaldo`, que manda la copia de cada noche; `control`, que vigila las bombas de agua, y `vendedor`, un agente de IA que carga los precios y contesta a los clientes. Las piletas de las ostras necesitan agua en movimiento todo el tiempo.

Se miran tres días: del 6 de septiembre de 2027 a las 08:00 al 9 de septiembre a las 08:00. Todas las horas están en UTC, y el criadero usa esa misma hora. Hay seis turnos: el de día va de 08:00 a 20:00 y el de noche, de 20:00 a 08:00. La hora en que empieza un turno es de ese turno.

Hay seis reglas:

| Regla | Avisa cuando |
| --- | --- |
| `bomba-muda` | Una bomba no contesta. Vuelve a sonar cada 20 minutos mientras siga así |
| `fuera-de-hora` | Alguien entra a un equipo entre las 20:00 y las 08:00 |
| `envio-grande` | Un equipo manda más de 500 MB a una dirección de internet |
| `direccion-señalada` | Un equipo se conecta con una dirección que está en la lista de señaladas. No mira si venció |
| `cambio-de-precios` | Una cuenta cambia más de 10 precios en 5 minutos |
| `admin-nuevo` | Se crea una cuenta administradora |

**Los archivos.** Bajalos a una misma carpeta, desde acá o desde «Archivos de trabajo», más arriba:

- [`alertas.csv`](alertas.csv): las 26, de A01 a A26. `gravedad` la puso la herramienta.
- [`papeles.txt`](papeles.txt): el inventario (N), los cambios previstos (C) y las direcciones señaladas (L).
- [`despues.csv`](despues.csv): lo que se supo una semana más tarde. **No lo abras hasta la parte 3.**
- [`repasar.py`](repasar.py): vuelve a pasar los tres días con tus decisiones. Se usa en la parte 3.

## Qué hay que hacer

**1. El contexto.** Para **A01, A02, A05, A15, A16, A18, A23 y A24**, completá una tabla con:

- el dueño y la importancia del equipo;
- si un cambio previsto la explica. Si hay uno que se le parece y no la explica, decí cuál y por qué;
- si la lista de señaladas dice algo de la dirección, cuando la alerta trae una.

Cada dato va con el renglón de donde sale y con la fecha en que se anotó; si el renglón se repite, alcanza con una vez. De un cambio que no la explica, o de un renglón vencido de la lista, alcanza con el renglón y el motivo. Es el que valía **a la hora de la alerta**. Lo que no está se escribe «sin dato».

**2. Los casos y su orden.**

- **Juntalas.** Dos alertas van en un mismo caso si tienen la misma identidad, y se sabe cuál es, el mismo equipo y hasta 20 minutos desde la anterior de ese caso. Los 20 justos entran. Escribí cuántos casos salen de las 26 y cuáles tienen más de una alerta.
- **Ordená los once casos** que empiezan desde el 7 de septiembre a las 20:00. Primero escribí tu criterio: qué factores mirás, qué valores puede tener cada uno, cuánto pesa y cómo se desempata. Tiene que tener en cuenta qué está en juego, qué tan firme es la evidencia y si esperar empeora las cosas. Después poné los valores de cada caso, su puntaje y el orden.
- **Mové un peso** en un punto y anotá qué cambia entre los cinco primeros.

El orden tiene que cumplir cuatro cosas:

1. Otra persona, con tu criterio y tus valores, llega al mismo orden.
2. No depende de la gravedad que puso la herramienta ni de cuántas alertas tiene el caso.
3. Un dato que falta se ve y no cuenta como el valor más bajo.
4. Un caso que un cambio previsto explica entero va después de los demás. Y uno que muestra algo **hecho** sin explicación, en un equipo de importancia alta, no queda debajo de uno que solo tiene un **indicio**. Conectarse con una dirección señalada es un indicio.

**3. Qué hace cada regla.** El límite es de **dos interrupciones por turno**.

- **La carga de hoy.** Si las 26 interrumpen, ¿cuántas hubo en cada turno? ¿Cuál es el promedio y qué esconde?
- **Tus decisiones.** Para cada una de las seis reglas, elegí:
  - **el aviso:** `interrumpir`, `horario`, que la manda a una lista que alguien lee todos los días a las 10:00 y a las 17:00, o `retirar`;
  - **si agrupa:** cuando agrupa, solo suena la primera alerta de esa regla, con la misma identidad y el mismo equipo, en cada turno;
  - **si la corregís:** una condición que deja callado algo permitido o que ya no vale. Escribila en palabras, acotada, y anotá qué alertas calla.
- **Guardalas** en `decisiones.csv`, con un renglón por regla. Los títulos y un renglón de ejemplo, que no es una respuesta:

  ```text
  regla,aviso,agrupa,calla
  direccion-señalada,interrumpir,no,A02 A03
  ```

- **Recién entonces abrí `despues.csv`.** Trae los cuatro casos reales y antes de qué hora había que ver cada uno. Corré `python3 repasar.py decisiones.csv` o hacé la cuenta a mano. Ningún turno puede pasar de dos, y los cuatro casos tienen que verse a tiempo. **Si no cumple, corregí** y anotá qué cambiaste y por qué.

**4. La firma.** Para cada regla que cambia, incluso si solo agrupa:

- el motivo, un responsable con nombre y una fecha de revisión, antes de fin de octubre de 2027;
- qué se deja de ver, o qué se ve más tarde.

Al final, en pocas líneas: dos cosas que **no** demuestra haber vuelto a pasar los tres días, y qué contarías dentro de un mes para saber si el cambio anduvo bien. No vale el tiempo que se tarda en cerrar una alerta: explicá por qué.

## Qué entregás

Un solo texto con las cuatro partes. En la 3, los seis renglones de `decisiones.csv` y las condiciones en palabras.<!-- con-niveles  En la versión esencial, solo la parte 2.-->

## Comprobá tu trabajo

Usá «Compará tu solución», más abajo en esta página. Alcanza sola, sin asistente: trae el contexto, los casos, un orden posible, tres juegos de decisiones, dos que cumplen y uno que no, y una firma posible.

1. **Abrila cuando tengas tu trabajo terminado:** contiene la solución. Si querés que un asistente lo revise, hacelo antes.
2. **Compará una parte por vez.** Va en el mismo orden que la consigna, y cada parte dice qué hace falta para que su objetivo quede en **«logrado»**.
3. **Buscá en tu trabajo el dato que lo muestra** y comprobalo:
   - **Un dato:** buscá su renglón en `papeles.txt` y mirá si valía a la hora de la alerta.
   - **Tu orden:** hacé de nuevo un puntaje y buscá un par de casos que rompa alguna de las cuatro condiciones.
   - **Tus decisiones:** corré `repasar.py`, o hacé a mano el turno más cargado.
   - **Una corrección:** buscá una alerta que quedaría callada y no debería.
   - **Tu firma:** en cada regla que cambia, marcá la frase que dice qué se pierde.
4. **Si uno queda en «todavía no»,** corregí esa parte y volvé a comparar. No se promedia.

Está cumplido cuando **los cuatro objetivos quedan en «logrado»** y comprobaste un dato concreto de cada uno.<!-- con-niveles  En la versión esencial cuenta solo el objetivo 2.--> Lo decidís vos.

### Si querés una revisión de tu asistente

Es optativa. Te da pistas, y no decide si lo lograste ni aprueba el tramo. El texto para copiar está en «Pedile una revisión a tu asistente». Usalo con tu trabajo terminado, porque trae los resultados adentro, y antes de abrir la solución. Sirve uno gratuito.

<!-- con-niveles
- **Completá la línea «Versión que hice»,** cerca del comienzo del texto, con «esencial» o «completa».
-->
- **Cuando te pida el trabajo,** pegá tus cuatro partes en un solo mensaje, sin datos personales.<!-- con-niveles  En la esencial, solo la parte 2.-->
- **Por cada objetivo contesta** «logrado» o «todavía no»<!-- con-niveles  (o «no corresponde», si hiciste la esencial)-->, con un dato concreto. Si falta algo, te da una pista y no la solución. Corregí y volvé a pegar tu trabajo entero.

**Puede equivocarse**, también cuando suena seguro: puede contar mal un turno, preferir su propio orden o dar por logrado algo que no lo está. No le creas sin mirar:

- **Si discute un dato,** pedile el renglón de `papeles.txt` y mirá las fechas.
- **Si no le gusta tu orden,** pedile cuál de las cuatro condiciones rompe y con qué par de casos.
- **Si dice que un turno se pasa o que un caso llega tarde,** corré `repasar.py`. Vale lo que sale ahí.
- **Si dice que una corrección calla de más,** pedile una alerta que quedaría callada y no debería.
- **Si dice «logrado»,** comprobá vos un dato, como en el paso 3 de arriba.
- Si no coincide con lo que dijo, vale lo que comprobaste. Mostráselo y pedile que revise.
- Si inventa requisitos, te da la solución o sigue confundido, empezá un chat nuevo o seguí sin él.

## Si te trabás

- **Un equipo tiene dos dueños.** Fijate cuál valía a la hora de la alerta. Volvé a la [lectura 1 de la clase 9](../../clases/09-enriquecer/lectura-1.md).
- **Un cambio previsto coincide en la hora.** Mirá también el equipo, la cuenta y lo que se hizo. Volvé a la [lectura 2 de la clase 9](../../clases/09-enriquecer/lectura-2.md).
- **No sabés qué peso poner.** Elegí uno, escribilo y seguí. Lo que importa es que se pueda discutir. Volvé a la [lectura 2 de la clase 10](../../clases/10-cola-de-casos/lectura-2.md).
- **Un turno se sigue pasando.** Mirá qué ids suenan ahí y preguntate de a uno: ¿repite una causa, es algo permitido o puede esperar? Volvé a la [lectura 2 de la clase 11](../../clases/11-turnos-y-alertas/lectura-2.md).
- **Un caso real se pierde.** Buscá qué decisión lo dejó callado: puede ser una corrección, o que ya había sonado otra alerta parecida en ese turno.
- **`repasar.py` dice que falta una regla.** Los nombres van iguales a los de la tabla, con la `ñ`, y el archivo se guarda como UTF-8.
- **Pasaron veinte minutos y no avanzás.** Dejalo y volvé otro día, o abrí «Compará tu solución» y leé solo la parte en la que estás.

> **Fuente:** el caso, las alertas y los papeles son propios. Que un modelo puede presentar con seguridad algo falso está en [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), sección 2.2, en inglés.
