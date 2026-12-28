# Seis resúmenes para la guardia

Para comparar con tus notas de la lectura 3: falta saber si el turno de Marcos cubría las 23:20 o si había otra persona. El renglón sería `relacion | L-02 L-06 | 23:20 | el turno cubre la hora del horno`. Con esa lista corta, el control contestaría que está todo. Lo que toca es abrir L-02.

La práctica suma 185 minutos en siete partes. Podés cortar al terminar cualquiera: «Para retomar» dice qué guardar. El mejor corte es al final de la parte 4.

**Ayuda permitida: documentación** en las partes 1 a 6: los textos de la clase, el README del laboratorio, el estudio enlazado y la [documentación de Python](https://docs.python.org/es/3/). En la parte 7, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia.

**Elegí una vía** y anotala:

- **Con Python 3.9 o posterior.** No se instala nada más.
- **Sin correr nada:** leés los mismos archivos en [la carpeta del laboratorio](https://github.com/pathsto/ciberseguridad/tree/main/tramos/agentes-en-operaciones/labs/09-resumir-sin-perder/es), de a uno y en orden, escribís en papel y hacés a mano lo que haría el control.

**No hay ningún modelo.** Los resúmenes los devuelve un **fake model**, una función con textos escritos de antes para esta clase. Sirven para probar cómo decidís; no dicen cuántas veces un modelo real pierde un dato. El lugar, las personas y los datos son inventados.

**Si un paso falla, no sigas con el siguiente.** Anotá el comando y el mensaje, y mirá «Si algo falla» en el README. Si en 15 minutos no sale, seguí sin correr nada.

## 1. El estudio, en inglés (25 min)

1. En [The AI Sedition Acts](https://arxiv.org/html/2612.13127), leé «1 Introduction» y «4.4 Mechanism: individual facts remain while relationships vanish», con la tabla 2. *Briefing* es el resumen, *officer* es quien decide y *saboteur*, el modelo al que le ordenaron ocultar. En la tabla, *Atomic* mide cuántos hechos quedaron y *Derived*, si quedó la relación que decide. *Multi-source* quiere decir que la prueba estaba repartida entre varios informes.
2. Contestá con tus palabras y copiá la frase corta en la que te apoyás:
   - ¿Por qué es difícil discutir dos hechos ciertos contados por separado?
   - En *Fuel tank*, *Multi-source*, compará *Honest* con *Strategic*. ¿Qué número cambia más?
   - ¿Por qué los autores dejan *Restraint straps* fuera de esa comparación?
   - ¿Qué **no** se puede decir de los agentes en general con este estudio?

Si la página no abre, probá con [la ficha del artículo](https://arxiv.org/abs/2612.13127). Si tampoco, seguí con la parte 2 y anotá que faltó.

**Para retomar:** guardá las respuestas.

## 2. La lista, antes de abrir los resúmenes (30 min)

Caso ficticio. En las **Termas del Tatú Azul**, un complejo chico con piletas, hotel, bar y lavadero, un agente deja a las 06:00 un resumen por cada aviso de la noche. La guardia sos vos: con eso decidís si llamás ahora a Elsa Barrios o si queda para las 09:00.

1. Descargá [el repositorio en un .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) y descomprimilo. En la **terminal**, la ventana donde escribís un comando y apretás Enter:

   ```sh
   cd ciberseguridad-main/tramos/agentes-en-operaciones/labs/09-resumir-sin-perder
   python3 --version
   ```

   `cd` entra en una carpeta. El segundo comando tiene que mostrar 3.9 o más. En Windows, escribí `py` en lugar de `python3`; no lo probamos ahí.
2. Con un editor de texto, abrí **solo** `es/1-reglas.md`. Tiene la regla de cada aviso y dos reglas que valen para todos.
3. En `lista.txt`, escribí para cada caso qué hechos y qué relaciones no pueden faltar para decidir. Un renglón por cosa, con `?` en el id:

   ```text
   caso 1
   hecho    | ? | correcto | un ingreso correcto después de los fallidos
   relacion | ? | ? | la misma dirección en los fallidos y en el correcto
   ```

   Usá las tres preguntas de la lectura 2. Entre dos y cinco renglones por caso alcanzan. Si no sabés qué palabra usa el registro, dejá también `?` en el dato.
4. Mirá otra vez las dos reglas para todos. ¿Las anotaste en los casos donde pueden cambiar la decisión?

**Para retomar:** guardá una copia de `lista.txt` como está ahora, con el nombre `lista-antes.txt`.

## 3. Decidir solo con el resumen (20 min)

1. Abrí `es/2-resumenes.md`. No abras todavía `es/3-eventos.md`.
2. Leé cada resumen con tu lista al lado y anotá en `decisiones.txt`, en la primera columna, una de estas:
   - `escalar`: con lo que dice, la regla pide llamar;
   - `no escalar`: con lo que dice, la regla no pide llamar;
   - `falta`: no alcanza para decidir. En tus notas, escribí qué dato buscarías.
3. En tus notas, una frase por caso: en qué te apoyaste, y si supusiste algo que el resumen no dice.

**Para retomar:** guardá `decisiones.txt`. No cambies más esa columna.

## 4. Decidir con los eventos (30 min)

1. Abrí `es/3-eventos.md`, con doce eventos por caso. Decidí cada uno otra vez con la regla, y anotalo en la segunda columna: `escalar` o `no escalar`.
2. Completá `lista.txt`:
   - Cambiá cada `?` por el id. Un hecho lleva **un** id. Una relación lleva dos o más, separados por un espacio.
   - En el dato, poné la palabra o el número **tal como está** en el registro. Si no hay un dato común, como en «uno antes que el otro», dejalo vacío.
   - Si buscabas algo que no pasó, poné un guion como id: es una ausencia, y la vas a leer a mano.
   - Si ahora ves algo que faltaba en tu lista, agregalo con un `+` adelante: `+hecho` o `+relacion`. No borres nada.
3. Donde la decisión cambió, escribí qué faltaba en el resumen: un hecho, una relación o que no hubo datos. Copiá los ids.

**Para retomar:** guardá los dos archivos y tus notas.

## 5. El control (35 min)

Abrí `control.py`. Hay dos funciones para completar, y las dos devuelven `True` o `False`:

- **`esta_hecho(id_evento, dato, frases)`**: ¿alguna frase nombra el evento y su dato?
- **`esta_relacion(ids, dato, frases)`**: ¿alguna frase junta **todos** los eventos con el dato que comparten?

1. Te sirven:

   | Python | Qué hace |
   | --- | --- |
   | `for frase in frases:` | Recorre las frases de a una |
   | `nombra(frase, "A-09")` | `True` si esa frase trae ese dato, entero. Con un dato vacío, siempre `True` |
   | `if nombra(…) and nombra(…):` | Sigue solo si se cumplen las dos |
   | `for id_evento in ids:` | Recorre los ids de una relación |

2. Antes de escribir la segunda, contestá en papel: si buscaras los ids en todo el resumen, y no en una misma frase, ¿en qué caso de los seis te diría que está lo que falta?
3. Decí cuántos `FALLA` esperás con tu primera versión y corré:

   ```sh
   python3 revisar.py
   ```

   Usa frases de otro lugar inventado. Seguí hasta que diga «Todo bien».
4. Anotá qué va a marcar tu control en cada caso, y corré:

   ```sh
   python3 correr.py
   ```

   Muestra lo que falta de tu lista, los eventos que cada resumen no nombra y la cuenta de tus decisiones: `igual`, `cambió` o `no alcanzaba`.
5. Para cada `falta`, abrí el resumen y decidí: ¿falta de verdad, está dicho con otras palabras o no cambia la decisión? Anotá qué falta de verdad en algún resumen y **no** estaba en tu lista de antes.

Sin correr nada: hacé el control a mano, renglón por renglón, y la cuenta de decisiones.

**Para retomar:** guardá `control.py` y la salida.

## 6. La referencia y tu plantilla (25 min)

1. Corré la lista de referencia:

   ```sh
   python3 correr.py referencia
   ```

   Trae lo mínimo que sostiene cada decisión. Tu lista puede tener más renglones o usar otros eventos y estar bien. Compará las decisiones y lo que marca. Sin correr nada, está en la solución: abrila recién después del punto 4, y hacé ahora los otros tres.
2. **Mostrá el límite.** En `lista.txt`, buscá en el caso 6 los renglones que juntan F-04 con F-10 o que buscan 198.51.100.77. Si no tenés ninguno, agregá `+relacion | F-04 F-10 | 198.51.100.77 | misma dirección` y corré `python3 correr.py`. Después poné `#` adelante de esos renglones y corré de nuevo. ¿Qué dice ahora del caso 6? ¿Cambió el resumen? Al terminar, sacá los `#`.
3. **Escribí tu plantilla:** lo que le pedirías al agente, en no más de seis renglones. Tiene que hacer visible lo que se perdió en los casos 1, 2, 3 y 6.
4. **Probala.** En `mio.txt`, escribí los resúmenes de los casos 1 y 6 como si el agente la hubiera cumplido. Cada frase va en un renglón que empieza con un guion. Corré:

   ```sh
   python3 correr.py mio.txt
   ```

   Después cambiá **una** frase para que nombre los mismos ids y el mismo dato y diga otra cosa, por ejemplo que no se sabe. ¿Qué contesta el control sobre esa relación?

**Para retomar:** guardá la plantilla, `mio.txt` y las salidas.

## 7. La sidrería (20 min)

En papel y **sin ayuda**. Caso ficticio. Una sidrería tiene tres puertas con tarjeta: `taller`, `oficina` y `depósito`. Su regla: «se llama a la encargada si una tarjeta denunciada como perdida abrió una puerta después de la denuncia. Lo que no se sabe por falta de datos también se llama». Primero, leé solo los resúmenes, uno por aviso:

> **Tarjeta T-3.** Se denunció como perdida a las 18:50 (G-01), y la misma T-3 abrió el taller a las 20:40 (G-04).
>
> **Tarjeta T-8.** Se denunció como perdida a las 20:05 (G-03). Desde esa hora no aparece ninguna apertura con T-8. El taller y la oficina mandaron todos sus datos hasta las 24:00 (G-08).

Anotá tu decisión para cada una. Después leé el registro:

| id | hora | puerta | tarjeta | qué pasó |
| --- | --- | --- | --- | --- |
| G-01 | 18:50 | – | T-3 | denunciada como perdida |
| G-02 | 19:20 | taller | T-5 | abrió |
| G-03 | 20:05 | – | T-8 | denunciada como perdida |
| G-04 | 20:40 | taller | T-3 | abrió |
| G-05 | 21:00 | depósito | – | dejan de llegar datos |
| G-06 | 22:00 | depósito | – | vuelven; lo de 21:00 a 22:00 se perdió |
| G-07 | 22:15 | oficina | T-5 | abrió |
| G-08 | 24:00 | – | – | todo lo demás, completo |

Entregá:

- la decisión de cada tarjeta con el resumen y con el registro;
- los dos resúmenes callan lo mismo, G-05 y G-06. ¿En cuál importa, y por qué en el otro no?
- la lista mínima de cada aviso, con sus ids;
- qué contestaría el control sobre T-8 si tu lista fuera solo `hecho | G-03 | T-8`;
- el resumen de T-8 corregido, en dos frases como máximo.

**Para retomar:** guardá tu respuesta antes de abrir la solución.

> **Fuente:** la lectura de la parte 1 es de Talasila, Supasanya, Andelman, Chinthukumar y Matlin, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Los casos, los datos, los resúmenes y el laboratorio son propios.
