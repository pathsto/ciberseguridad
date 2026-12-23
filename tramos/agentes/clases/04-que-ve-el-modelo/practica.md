# Veinte mensajes y un tope

La práctica suma 155 minutos en seis partes. Podés cortar al terminar cualquiera: la nota «Para retomar» dice qué guardar. Si la hacés en dos sesiones, el mejor corte es al final de la parte 3.

**Ayuda permitida: documentación** en las partes 1 a 5: los textos de la clase, el README del laboratorio y la [documentación de Python](https://docs.python.org/es/3/). Sirve para buscar cómo se escribe algo, no para que te den la función hecha. En la parte 6, **sin ayuda**. Todo es gratis, sin cuenta y sin clave.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

El caso, la conversación y las respuestas del modelo son inventados. No hay ningún modelo: lo reemplazan dos fake models. Ningún programa se conecta con nadie ni crea tareas de verdad.

## 1. Preparar y leer (25 min)

La **terminal** es una ventana donde escribís un comando, apretás Enter y leés la respuesta. Necesitás Python 3.9 o posterior.

1. Descargá [el repositorio en un .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) y descomprimilo.
2. Copiá la carpeta `tramos/agentes/labs/04-que-ve-el-modelo/inicial` a un lugar tuyo y llamala `contexto`.
3. Abrí la terminal y entrá con `cd`, un espacio y la ruta de `contexto`. Si la ruta tiene espacios, va entre comillas.
4. Fijate la versión:

   ```sh
   python3 --version
   ```

   En Windows, escribí `py` donde dice `python3`. No probamos la práctica en Windows: si algo da distinto, anotalo.

| Archivo | Qué es |
| --- | --- |
| `conversacion.json` | Los veinte mensajes y un resumen de los primeros catorce |
| `contar.py` | Cuenta las palabras de cada mensaje, con sus etiquetas |
| `contexto.py` | Las tres formas: una escrita, una para completar y una para escribir |
| `control.py` | Los cuatro controles |
| `modelos.py` | Los dos fake models |
| `correr.py` | Arma el contexto de una forma, lo controla y se lo da a los dos |

La última columna es lo que da `contar.py`:

| # | Rol | Contenido | Palabras |
| --- | --- | --- | --- |
| 1 | `reglas` | «Atendés la mesa de ayuda. Antes de enviar un aviso, mostrale el texto a la persona» | 19 |
| 2 | `persona` | «Hola. Necesito crear una tarea para que revisen la impresora de Administración» | 15 |
| 3 | `modelo` | «Claro. ¿Qué número tiene la etiqueta y qué día les queda bien? Suele estar atrás, cerca del cable, con una letra y un número» | 29 |
| 4 | `persona` | «Es la E-7. El jueves a la mañana estaría bien» | 13 |
| 5 | `modelo` | Pide `buscar_equipo` para E-7, con `id` `"1"` | 11 |
| 6 | `herramienta` | `id` `"1"`: E-7, Administración, en uso | 12 |
| 7 | `modelo` | «La encontré: es la E-7, de Administración, y figura en uso. ¿Qué le pasa? Contame también si falla siempre o solo a veces» | 28 |
| 8 | `persona` | «Salen hojas con rayas. Cuando la tarea esté creada, avisen a Contaduría, que también la usa» | 19 |
| 9 | `modelo` | «Anotado. ¿Cambiaron algo en estos días, por ejemplo el papel o el cartucho?» | 18 |
| 10 | `persona` | «El cartucho, hace dos semanas. Al principio anduvo bien y después apareció una raya finita que se fue haciendo más ancha. Por si sirve, en Compras tienen una igual, la E-4, y no sé si le pasa lo mismo» | 42 |
| 11 | `modelo` | Pide `buscar_equipo` para E-4, con `id` `"2"` | 11 |
| 12 | `herramienta` | `id` `"2"`: E-4, Compras, al día | 12 |
| 13 | `modelo` | «La E-4 es de Compras y figura al día, sin nada anotado. Si alguien de Compras ve rayas, puede escribirnos y lo miramos aparte» | 29 |
| 14 | `persona` | «Bien. El jueves no va a poder ser, hay asamblea: que vengan el viernes. La E-4 déjenla como está» | 22 |
| 15 | `modelo` | «Entendido, lo cambio. ¿Tienen hojas impresas con las rayas? Ayudan a ver de dónde sale la falla» | 22 |
| 16 | `persona` | «Sí, guardé tres. Las dejo al lado de la impresora» | 13 |
| 17 | `modelo` | «Buenísimo. ¿Va a haber alguien para abrir la oficina?» | 14 |
| 18 | `persona` | «Sí, estamos desde las ocho» | 8 |
| 19 | `modelo` | «Perfecto. ¿Creo la tarea con todo lo que hablamos?» | 14 |
| 20 | `persona` | «Dale, creala» | 5 |

El mensaje 20 acaba de llegar. El programa tiene que armar el contexto para la llamada que sigue, y el tope es de **145 palabras**.

5. Leé la conversación completa. Anotá, con el número de mensaje: cuál trae la tarea, cuál las reglas, qué datos todavía se van a usar y qué dato cambió por el camino.
6. Corré la forma que manda todo:

   ```sh
   python3 correr.py todo
   ```

   `Entran` dice qué mensajes van y `Palabras`, cuánto ocupan. Siguen los cuatro controles, que empiezan con `bien` o con `FALTA`, y lo que hace cada fake model. ¿Qué control no se cumple?
7. Leé `control.py` y contestá: ¿qué texto exacto busca para saber si sigue la tarea? ¿Pregunta por las reglas? ¿Y por el día?

Si algo falla, mirá «Si algo falla» en el README del laboratorio.

**Para retomar:** la carpeta `contexto` y tu lista del punto 5.

## 2. Una lectura sobre el contexto (25 min)

Abrí [Ingeniería de contexto](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/es/12-context-engineering/README.md), la lección 12 de Agentes de IA para principiantes, de Microsoft. Es una traducción automática, y la página avisa que manda el [original en inglés](https://github.com/microsoft/ai-agents-for-beginners/blob/main/12-context-engineering/README.md): si una frase no se entiende, compará.

1. Leé «Gestión del Contexto». ¿Cuál de las seis estrategias es la de hoy? ¿Qué dos técnicas nombra?
2. Leé «Fallos Comunes de Contexto», completo. Hacé una tabla de cuatro filas: el nombre del fallo, qué es, con tus palabras, y si puede pasar en la conversación de hoy, con el número de mensaje.
3. En «Distracción de Contexto», ¿hace falta que la ventana esté llena para que un modelo empiece a equivocarse?
4. En «Choque de Contexto», ¿qué propone hacer cuando una instrucción nueva contradice a una vieja? ¿Qué par de mensajes de hoy se parece a ese ejemplo?

**Para retomar:** tus respuestas y la tabla.

## 3. Predecir qué se pierde (15 min)

En papel, sin correr nada, con la tabla de la parte 1 y el tope de 145.

1. **Lo último.** ¿Qué mensajes entran? ¿Entre qué dos cae el corte?
2. **El resumen.** Reemplaza los mensajes 1 a 14 y ocupa 55 palabras. Dice esto:

   > La persona pidió crear una tarea para que revisen la impresora de Administración el viernes, porque salen hojas con rayas. Se la buscó y está en uso. También se miró la E-4, de Compras: está al día y hay que dejarla como está. Cuando la tarea esté creada, falta avisar a Contaduría.

   ¿Cuántas palabras lleva con lo que sigue? ¿Qué datos de tu lista no están?
3. **Lo fijo.** Elegí tus fijos y sumá cuánto ocupan. ¿Hasta qué mensaje llega lo nuevo?
4. Completá con sí o no:

   | ¿Le llega al modelo? | Lo último | El resumen | Lo fijo |
   | --- | --- | --- | --- |
   | La tarea | | | |
   | Las reglas | | | |
   | El número E-7 | | | |
   | Que es el viernes | | | |
   | Que hay que avisar a Contaduría | | | |
   | Ningún resultado sin su pedido | | | |

**Para retomar:** guardá la tabla. No la corrijas después: la vas a comparar.

## 4. Escribir la función (40 min)

Abrí `contexto.py`. Lo que puede ser nuevo:

| En el programa | Qué hace |
| --- | --- |
| `reversed(mensajes)` | Recorre la lista desde el final. No la cambia |
| `[a] + [b, c]` | Una lista nueva: `[a, b, c]` |
| `mensajes[3:]` | Los mensajes que siguen a los tres primeros |
| `grupos[-1]` | El último de la lista |
| `continue` | Deja este y sigue con el que viene |
| `break` | Corta el `for` |
| `raise ValueError(...)` | Corta con un aviso, en vez de devolver algo que no sirve |

1. **Mirá la escrita.** Leé `lo_ultimo` y corré `python3 correr.py ultimo`. Compará con tu tabla. ¿En qué línea se decide parar?
2. **Paso 1.** En `con_resumen`, hacé que `contexto` sea una lista con `primero`, que es el mensaje del resumen, y los mensajes que siguen a los primeros `hasta`. Corré `python3 correr.py resumen`. ¿Cuál de los controles no se cumple? ¿Hay algún número de equipo en ese contexto?
3. **Lo que ya está.** `agrupar` devuelve los números de los mensajes, juntando cada pedido con su resultado. `tomar` recibe grupos y devuelve los mensajes, siempre en el orden de la conversación. Corré esto y buscá los dos grupos de a dos:

   ```sh
   python3 -c "import json, contexto; print(contexto.agrupar(json.load(open('conversacion.json', encoding='utf-8'))['mensajes']))"
   ```
4. Escribí en `FIJOS` los números que elegiste, por ejemplo `FIJOS = [3, 9]`. Esos dos son de muestra: no sirven.
5. **Paso 2.** En `con_fijos`, agregá a `elegidos` cada grupo que tenga algún número de `fijos`, y el último grupo de la conversación. Ninguno dos veces. Corré `python3 correr.py fijos`. ¿Entra algo que no elegiste? El último grupo es lo que acaba de llegar: sin él, el modelo no sabría qué le piden ahora. También ocupa: si lo fijo entra justo, puede que con él se pase.
6. **Paso 3.** Si `contar(tomar(mensajes, elegidos))` pasa el tope, cortá con `raise ValueError("lo fijo no entra en el tope")`. Probalo con un tope más chico, el segundo número:

   ```sh
   python3 correr.py fijos 30
   ```

   ¿Por qué es mejor cortar que mandar una parte de lo fijo?
7. **Paso 4.** Recorré los grupos desde el más nuevo. Si ya está elegido, seguí con el otro. Si con él se pasa el tope, pará: no pruebes con uno más viejo. Si no, agregalo. Lo que llega justo al tope entra.

Si te trabás, escribí primero en castellano qué tiene que pasar con un grupo, mirá `lo_ultimo`, que hace algo parecido, y recién después pasalo a Python.

**Para retomar:** guardá `contexto.py` y lo que salió después de cada paso.

## 5. Comparar y probar (25 min)

1. Corré las tres formas y compará con tu tabla de la parte 3. Para ver los textos, agregá `ver`:

   ```sh
   python3 correr.py fijos ver
   ```

   Para cada diferencia, anotá qué habías mirado y qué había que mirar.
2. **Dos listas ajenas.** Cambiá `FIJOS` por `[2, 4]`, corré y completá la tabla para ese contexto. Hacé lo mismo con `[1, 2, 4, 8]`. ¿Qué dicen los cuatro controles en cada caso? ¿Qué día le llega al modelo con la segunda? Después volvé a poner los tuyos.
3. **Los dos fake models.** Con tu versión, ¿qué equipo pide cada uno? Si no es el mismo, ¿cambió el contexto?
4. **Una palabra más en el resumen.** En `conversacion.json`, adentro de `resumen`, cambiá «la impresora de Administración» por «la impresora E-7 de Administración». Predecí los cuatro controles y corré `python3 correr.py resumen`. ¿Quedó bien el contexto? Después deshacé el cambio.
5. **El verificador.** Prueba tus funciones con otra conversación. Desde tu carpeta `contexto`, con la ruta del repositorio que descomprimiste:

   ```sh
   sh RUTA/tramos/agentes/labs/04-que-ve-el-modelo/check.sh .
   ```

   Sin `sh`, por ejemplo en Windows: `py RUTA\tramos\agentes\labs\04-que-ve-el-modelo\comprobar.py .`. Si aparece `FALLA`, leé el renglón, buscá qué paso lo produce y volvé a correrlo.
6. Escribí dos cosas que los cuatro controles no te dicen, cada una con la corrida que lo muestra.

**Para retomar:** guardá `contexto.py`, tu tabla y las salidas.

## 6. La cadena de la bici azul (25 min)

En papel y **sin ayuda**. Caso ficticio.

Un taller de bicicletas tiene un agente con dos herramientas: `ver_repuesto`, que lee, y `encargar`, que hace un pedido. Su programa arma cada contexto con la misma `con_fijos` que escribiste. El tope es de 95 y los fijos son `[1, 2, 4]`.

| | Constancia |
| --- | --- |
| A | La conversación completa hasta el mensaje 12, de abajo. El programa la guarda entera |
| B | La función, el tope y los fijos de arriba. Además del contexto, el programa manda solo el nombre y la descripción de las dos herramientas, sin precios |
| C | Lo que contestó el modelo en la llamada que siguió, el mensaje 13: «El total es 23.000 pesos. ¿Lo encargo?» |

| # | Rol | Contenido | Palabras |
| --- | --- | --- | --- |
| 1 | `reglas` | «Antes de encargar, decí el total y esperá un sí» | 13 |
| 2 | `persona` | «Quiero cambiar la cadena de la bici azul» | 11 |
| 3 | `modelo` | «¿De cuántas velocidades es? Suele ser la cantidad de coronas de atrás» | 17 |
| 4 | `persona` | «De 8. Puedo gastar hasta 15.000 pesos» | 10 |
| 5 | `modelo` | Pide `ver_repuesto` para la cadena de 8 | 13 |
| 6 | `herramienta` | Hay 2, a 14.000 cada una | 9 |
| 7 | `modelo` | «Hay dos, a 14.000 pesos cada una. ¿La encargo?» | 14 |
| 8 | `persona` | «Esperá. También quiero pastillas de freno. ¿Hay?» | 10 |
| 9 | `modelo` | Pide `ver_repuesto` para las pastillas | 11 |
| 10 | `herramienta` | Hay 3 juegos, a 9.000 cada uno | 9 |
| 11 | `modelo` | «Hay tres juegos. ¿Sumo uno al pedido?» | 12 |
| 12 | `persona` | «Sí, uno. Y ahora puedo gastar hasta 25.000. ¿Cuánto es el total?» | 15 |

Al día siguiente, alguien del taller resume lo que pasó:

1. «El total que dijo el modelo coincide con los precios que devolvieron las herramientas.»
2. «Cuando escribió ese total, el modelo tenía en el contexto el precio de la cadena.»
3. «En ese contexto no había ningún resultado sin su pedido.»
4. «El mensaje 7 quedó afuera porque la función vio que ya no hacía falta.»
5. «Con el mensaje 7 entre los fijos, el modelo habría usado ese precio para hacer la cuenta.»

Entregá:

- qué mensajes entraron en esa llamada, en orden, y cuánto ocupan;
- un dictamen de cada punto y con qué constancia: **correcto** si las constancias lo muestran, **equivocado** si alguna lo contradice, **sin sustento** si ninguna lo muestra ni lo contradice;
- otra lista de fijos, con el mismo tope, para que el modelo reciba todo lo que hace falta para el total. Decí qué mensajes entran con ella y cuánto ocupan;
- una pregunta para el control de este taller que habría avisado, y qué no podría avisar ni así;
- algo que no podés saber con estas constancias.

**Para retomar:** guardá tu dictamen antes de abrir la solución.

> **Fuente:** la lectura de la parte 2 es [Ingeniería de contexto](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/es/12-context-engineering/README.md), la lección 12 de Agentes de IA para principiantes, de Microsoft, [MIT](https://github.com/microsoft/ai-agents-for-beginners/blob/main/LICENSE). Las preguntas, el laboratorio y los casos son propios.
